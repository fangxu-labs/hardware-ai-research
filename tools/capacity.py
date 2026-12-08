"""Model weight capacity and KV Cache calculators.

Independent design for FANGXU-HAR / MUSE-001. Standard library only, no
network access, no model weights are read. All sizes are reported in both
decimal gigabytes (GB = 10**9 bytes) and binary gibibytes (GiB = 2**30
bytes); the two are never conflated. See docs/tools/calculators.md for the
formulas, applicability, error analysis and worked test cases.

Conventions
------------
* ``params`` is the parameter count the weight file actually stores.
  For MoE models that is the *total* parameter count, not the active
  per-token count; use ``active_params`` separately when reasoning about
  per-token compute.
* ``bytes_per_param`` is the stored width: FP32 4, BF16/FP16 2, FP8/INT8 1,
  INT4 0.5, NF4 0.5. Quantisation metadata (scales, zero-points, group
  tables) is *not* in this number; pass ``metadata_fraction`` for it.
* KV Cache is computed per architecture family, because MHA / GQA / MQA /
  MLA store different things per token. There is no single "KV per token"
  constant that is correct for all models.
* Sequence length S means *retained* context tokens: prompt tokens
  actually processed and kept in cache plus generated tokens retained
  in cache. It is NOT "generated length only", and evicted / sliding
  -window-dropped tokens do not count (see ``sliding_window``).
* MLA, sliding-window and KV quantisation behaviour is framework- and
  model-specific: the formulas here are the canonical per-architecture
  form; a concrete deployment must confirm them against the model's
  ``config.json`` and the inference engine's cache implementation.

MUSE-002 changes (ChatGPT close-out of MUSE-001, Issue #1
comment 7508291681): all inputs are now range-checked
(``tied_embedding_params``, ``sliding_window``, GQA head counts,
paging parameters); ``max_batch_for_kv`` now uses exactly the same
per-sequence cost as :func:`kv_bytes`, including sliding window and
paged waste, so the two functions cannot disagree.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP

GB = 10 ** 9
GIB = 2 ** 30

# Stored width in bytes per parameter for common dtypes.
BYTES_PER_PARAM = {
    "fp32": 4.0,
    "tf32": 4.0,
    "bf16": 2.0,
    "fp16": 2.0,
    "fp8": 1.0,
    "int8": 1.0,
    "int4": 0.5,
    "nf4": 0.5,
}


def _round4(x: float) -> float:
    """Round to 4 decimals, half-up (MUSE-002).

    Python's built-in round() is banker's rounding, JavaScript's
    Math.round() is half-up; the two disagree exactly on .00005
    boundaries (e.g. MLA GiB 17.15625 -> 17.1562 vs 17.1563). The
    displayed GB/GiB values are presentation only -- ``bytes`` is
    the exact figure -- but the browser tool must print the same
    digits as the Python tool, so both sides use half-up.
    """
    return float(Decimal(str(x)).quantize(Decimal("0.0001"),
                                           rounding=ROUND_HALF_UP))


def format_sizes(n_bytes: float) -> dict:
    """Return a size in bytes, decimal GB and binary GiB."""
    return {
        "bytes": int(round(n_bytes)),
        "GB": _round4(n_bytes / GB),
        "GiB": _round4(n_bytes / GIB),
    }


# ---------------------------------------------------------------- weights

@dataclass(frozen=True)
class WeightSpec:
    """What a weight file stores. ``params`` is the stored count."""

    params: int
    dtype: str = "bf16"
    # Fraction of the raw weight bytes taken by quantisation metadata,
    # e.g. 0.02 for ~2% of scales / zero-points / group tables. 0 for
    # unquantised dtypes. This is an estimate, never an exact value.
    metadata_fraction: float = 0.0
    # Parameters counted twice if embedding is tied and the config
    # reports it once, or vice versa. Kept explicit so the caller
    # cannot silently double-count tied embeddings.
    tied_embedding_params: int = 0

    def bytes_per_param(self) -> float:
        try:
            return BYTES_PER_PARAM[self.dtype.lower()]
        except KeyError as exc:
            raise ValueError(f"unknown dtype {self.dtype!r}; known: "
                             f"{sorted(BYTES_PER_PARAM)}") from exc


def weight_bytes(spec: WeightSpec) -> dict:
    """Theoretical weight size.

    W = P * b * (1 + metadata_fraction), with P the stored parameter
    count and b the stored bytes per parameter. Tied-embedding
    parameters are subtracted once if the caller supplies them, and
    the subtraction is reported so it is auditable.
    """
    if spec.params <= 0:
        raise ValueError("params must be positive")
    if not 0.0 <= spec.metadata_fraction < 1.0:
        raise ValueError("metadata_fraction must be in [0, 1)")
    if spec.tied_embedding_params < 0:
        raise ValueError("tied_embedding_params must be >= 0 "
                         "(a negative subtraction would invent parameters)")
    if spec.tied_embedding_params > spec.params:
        raise ValueError(
            f"tied_embedding_params ({spec.tied_embedding_params}) cannot "
            f"exceed params ({spec.params})")
    raw = spec.params * spec.bytes_per_param()
    tied = spec.tied_embedding_params * spec.bytes_per_param()
    total = (raw - tied) * (1.0 + spec.metadata_fraction)
    out = format_sizes(total)
    out.update({
        "params": spec.params,
        "dtype": spec.dtype,
        "bytes_per_param": spec.bytes_per_param(),
        "raw_bytes": int(round(raw)),
        "tied_embedding_bytes_subtracted": int(round(tied)),
        "metadata_fraction": spec.metadata_fraction,
    })
    return out


def deployment_verdict(weight: dict, vram_bytes: int,
                       reserved_bytes: int = 0) -> dict:
    """A *weights-only* feasibility verdict -- and its explicit limit.

    Returns whether the weights alone fit in ``vram_bytes`` after
    reserving ``reserved_bytes`` (CUDA context, framework, fragmentation
    allowance). This verdict says nothing about KV Cache, activations
    or runtime overhead: a "fits" here must never be read as
    "deployable". Use :func:`total_footprint` for the combined check.
    """
    usable = vram_bytes - reserved_bytes
    if vram_bytes <= 0:
        raise ValueError("vram_bytes must be positive")
    if reserved_bytes < 0:
        raise ValueError("reserved_bytes must be >= 0")
    fits = weight["bytes"] <= usable
    return {
        "weights_fit_alone": fits,
        "usable_bytes": usable,
        "headroom_bytes": usable - weight["bytes"],
        "headroom": format_sizes(abs(usable - weight["bytes"])),
        "warning": ("Weights-only verdict. KV Cache, activations and "
                    "runtime overhead are NOT included; see "
                    "total_footprint()."),
    }


# ---------------------------------------------------------------- KV Cache

@dataclass(frozen=True)
class KVSpec:
    """One attention architecture. Exactly one family must apply.

    * MHA:  kv_heads == q_heads, per-token latent = d_model.
    * GQA:  kv_heads < q_heads, per-token latent = kv_heads*head_dim.
    * MQA:  kv_heads == 1 (a special case of GQA).
    * MLA:  kv_heads/head_dim are unused; the cache stores one
      compressed latent vector of ``latent_dim`` elements per token
      per layer (DeepSeek MLA: latent 512 + RoPE key 64 = 576).
      The factor 2 (K and V) does NOT apply to MLA.
    """

    layers: int
    dtype: str = "bf16"
    family: str = "mha"  # mha | gqa | mqa | mla
    q_heads: int = 0
    kv_heads: int = 0
    head_dim: int = 0
    # MLA only: compressed latent elements stored per token per layer.
    latent_dim: int = 0
    # Sliding-window attention: effective context per token is
    # min(seq_len, window). 0 means no window. Negative is rejected:
    # a negative window previously produced a negative KV size.
    sliding_window: int = 0

    def __post_init__(self) -> None:
        """Reject every out-of-range input at construction (MUSE-002).

        Previously several of these were only caught, if at all, deep
        inside a calculation -- or not at all (negative
        ``sliding_window`` silently produced a negative KV total).
        """
        if self.layers <= 0:
            raise ValueError("layers must be positive")
        if self.sliding_window < 0:
            raise ValueError("sliding_window must be >= 0 (0 = no window)")
        fam = self.family.lower()
        if fam not in ("mha", "gqa", "mqa", "mla"):
            raise ValueError(f"unknown family {self.family!r}")
        # Validate the dtype eagerly so a typo fails here, not later.
        self.bytes_per_element()
        if fam == "mla":
            if self.latent_dim <= 0:
                raise ValueError("MLA requires latent_dim > 0")
            return
        # MHA / GQA / MQA: q_heads is required, because the GQA
        # grouping constraint cannot be checked without it.
        if self.q_heads <= 0:
            raise ValueError(f"{fam} requires q_heads > 0")
        if self.kv_heads <= 0 or self.head_dim <= 0:
            raise ValueError(f"{fam} requires kv_heads > 0, head_dim > 0")
        if fam == "mha" and self.kv_heads != self.q_heads:
            raise ValueError("MHA requires kv_heads == q_heads")
        if fam == "gqa":
            if self.kv_heads > self.q_heads:
                raise ValueError(
                    f"GQA requires kv_heads <= q_heads "
                    f"(got kv_heads={self.kv_heads}, "
                    f"q_heads={self.q_heads})")
            if self.q_heads % self.kv_heads != 0:
                raise ValueError(
                    f"GQA requires q_heads divisible by kv_heads "
                    f"(got q_heads={self.q_heads}, "
                    f"kv_heads={self.kv_heads}); each KV head must "
                    f"serve an equal number of query heads")
        if fam == "mqa" and self.kv_heads != 1:
            raise ValueError("MQA requires kv_heads == 1")

    def bytes_per_element(self) -> float:
        try:
            return BYTES_PER_PARAM[self.dtype.lower()]
        except KeyError as exc:
            raise ValueError(f"unknown dtype {self.dtype!r}") from exc

    def elements_per_token_per_layer(self) -> int:
        # All range checks live in __post_init__; this only computes.
        fam = self.family.lower()
        if fam == "mla":
            return self.latent_dim
        # Two tensors (K and V) per token per layer.
        return 2 * self.kv_heads * self.head_dim


def kv_bytes_per_token(spec: KVSpec) -> float:
    """KV Cache bytes for one token, across all layers."""
    return spec.layers * spec.elements_per_token_per_layer() * spec.bytes_per_element()


def _effective_seq_len(spec: KVSpec, seq_len: int) -> int:
    """Retained context length after the sliding window (MUSE-002)."""
    if spec.sliding_window:
        return min(seq_len, spec.sliding_window)
    return seq_len


def _per_sequence_kv_bytes(spec: KVSpec, seq_len: int,
                           paging_block_tokens: int = 0,
                           paging_overhead_fraction: float = 0.0) -> float:
    """Exact KV bytes for ONE sequence (MUSE-002).

    This is the single definition of per-sequence cost, shared by
    :func:`kv_bytes` and :func:`max_batch_for_kv`. Previously
    ``max_batch_for_kv`` used ``seq_len * per_token`` and ignored the
    sliding window and paged waste, so the two functions disagreed
    whenever a window or paging applied. The waste term uses the
    *effective* (post-window) length's block layout: a sequence that
    retains ``seq_eff`` tokens occupies ``ceil(seq_eff / block)``
    blocks, so its worst-case waste is ``block - 1`` tokens.
    """
    if paging_block_tokens < 0:
        raise ValueError("paging_block_tokens must be >= 0")
    if paging_overhead_fraction < 0:
        raise ValueError("paging_overhead_fraction must be >= 0")
    seq_eff = _effective_seq_len(spec, seq_len)
    per_token = kv_bytes_per_token(spec)
    waste_tokens = 0
    if paging_block_tokens > 0:
        waste_tokens = paging_block_tokens - 1
    base = (seq_eff + waste_tokens) * per_token
    return base * (1.0 + paging_overhead_fraction)


def kv_bytes(spec: KVSpec, batch: int, seq_len: int,
             paging_block_tokens: int = 0,
             paging_overhead_fraction: float = 0.0) -> dict:
    """Total KV Cache for ``batch`` sequences of ``seq_len`` tokens.

    KV = batch * per_sequence_cost, where the per-sequence cost is
    :func:`_per_sequence_kv_bytes` (effective length after the sliding
    window, worst-case paged waste of block-1 tokens per sequence,
    plus the allocator / fragmentation allowance). ``seq_len`` is the
    retained context length (prompt tokens processed and kept plus
    generated tokens retained), not generated length alone.
    """
    if batch <= 0 or seq_len <= 0:
        raise ValueError("batch and seq_len must be positive")
    per_seq = _per_sequence_kv_bytes(spec, seq_len, paging_block_tokens,
                                     paging_overhead_fraction)
    total = batch * per_seq
    seq_eff = _effective_seq_len(spec, seq_len)
    waste_tokens = batch * (paging_block_tokens - 1) if paging_block_tokens > 0 else 0
    out = format_sizes(total)
    out.update({
        "family": spec.family,
        "batch": batch,
        "seq_len": seq_len,
        "seq_effective": seq_eff,
        "per_token_bytes": int(round(kv_bytes_per_token(spec))),
        "per_token_per_layer_bytes": int(round(
            spec.elements_per_token_per_layer() * spec.bytes_per_element())),
        "paging_waste_tokens_max": waste_tokens,
        "paging_overhead_bytes": int(round(
            total - batch * (seq_eff + (paging_block_tokens - 1 if paging_block_tokens > 0 else 0))
            * kv_bytes_per_token(spec))),
        "paging_overhead_fraction": paging_overhead_fraction,
    })
    return out


def total_footprint(weight: dict, kv: dict, activations_bytes: int = 0,
                    runtime_reserved_bytes: int = 0) -> dict:
    """Combined footprint: weights + KV + activations + runtime reserve.

    This is the number a deployment decision must use. Every term is
    shown separately so a wrong term can be spotted and replaced.
    """
    if activations_bytes < 0 or runtime_reserved_bytes < 0:
        raise ValueError("activations_bytes and runtime_reserved_bytes "
                         "must be >= 0")
    total = (weight["bytes"] + kv["bytes"] + activations_bytes
             + runtime_reserved_bytes)
    return {
        "total": format_sizes(total),
        "weights": format_sizes(weight["bytes"]),
        "kv_cache": format_sizes(kv["bytes"]),
        "activations": format_sizes(activations_bytes),
        "runtime_reserved": format_sizes(runtime_reserved_bytes),
    }


def max_batch_for_kv(spec: KVSpec, seq_len: int, kv_budget_bytes: int,
                     paging_block_tokens: int = 0,
                     paging_overhead_fraction: float = 0.0) -> int:
    """Largest batch that fits ``kv_budget_bytes`` at ``seq_len``.

    Returns 0 when even one sequence does not fit. Uses exactly the
    same per-sequence cost as :func:`kv_bytes` -- sliding window,
    paged waste and overhead fraction included (MUSE-002 fix: the
    previous version used raw ``seq_len`` and ignored both, so it
    over-counted the feasible batch whenever a window or paging
    applied). Consistency invariant, tested in
    ``tools/test_capacity_boundaries.py``:
    ``kv_bytes(spec, max_batch, ...) <= budget`` and
    ``kv_bytes(spec, max_batch + 1, ...) > budget`` (up to the 1-byte
    rounding of the reported ``bytes`` field).
    """
    if seq_len <= 0:
        raise ValueError("seq_len must be positive")
    if kv_budget_bytes < 0:
        raise ValueError("kv_budget_bytes must be >= 0")
    per_seq = _per_sequence_kv_bytes(spec, seq_len, paging_block_tokens,
                                     paging_overhead_fraction)
    if per_seq <= 0:
        raise ValueError("per-sequence KV cost must be positive")
    return int(kv_budget_bytes // per_seq)


# ---------------------------------------------------------------- CLI

def _cli() -> None:
    p = argparse.ArgumentParser(description="FANGXU-HAR capacity calculators")
    sub = p.add_subparsers(dest="cmd", required=True)
    w = sub.add_parser("weights", help="weight size from parameter count")
    w.add_argument("--params", type=int, required=True)
    w.add_argument("--dtype", default="bf16")
    w.add_argument("--metadata-fraction", type=float, default=0.0)
    w.add_argument("--tied-embedding-params", type=int, default=0)
    k = sub.add_parser("kv", help="KV Cache size")
    k.add_argument("--layers", type=int, required=True)
    k.add_argument("--family", default="gqa", choices=["mha", "gqa", "mqa", "mla"])
    k.add_argument("--kv-heads", type=int, default=0)
    k.add_argument("--q-heads", type=int, default=0)
    k.add_argument("--head-dim", type=int, default=0)
    k.add_argument("--latent-dim", type=int, default=0)
    k.add_argument("--dtype", default="bf16")
    k.add_argument("--batch", type=int, required=True)
    k.add_argument("--seq-len", type=int, required=True)
    k.add_argument("--sliding-window", type=int, default=0)
    k.add_argument("--paging-block-tokens", type=int, default=0)
    k.add_argument("--paging-overhead-fraction", type=float, default=0.0)
    m = sub.add_parser("maxbatch", help="largest batch fitting a KV budget")
    m.add_argument("--layers", type=int, required=True)
    m.add_argument("--family", default="gqa", choices=["mha", "gqa", "mqa", "mla"])
    m.add_argument("--kv-heads", type=int, default=0)
    m.add_argument("--q-heads", type=int, default=0)
    m.add_argument("--head-dim", type=int, default=0)
    m.add_argument("--latent-dim", type=int, default=0)
    m.add_argument("--dtype", default="bf16")
    m.add_argument("--seq-len", type=int, required=True)
    m.add_argument("--sliding-window", type=int, default=0)
    m.add_argument("--paging-block-tokens", type=int, default=0)
    m.add_argument("--paging-overhead-fraction", type=float, default=0.0)
    m.add_argument("--kv-budget-bytes", type=int, required=True)
    a = p.parse_args()
    try:
        result = _run_cli(a)
    except ValueError as exc:
        # Input validation errors are usage errors, not tracebacks:
        # exit 2 with a one-line message (MUSE-002).
        p.error(str(exc))
    print(json.dumps(result, indent=2, ensure_ascii=False))


def _run_cli(a: argparse.Namespace) -> dict:
    if a.cmd == "weights":
        return weight_bytes(WeightSpec(
            params=a.params, dtype=a.dtype,
            metadata_fraction=a.metadata_fraction,
            tied_embedding_params=a.tied_embedding_params))
    spec = KVSpec(layers=a.layers, family=a.family, q_heads=a.q_heads,
                  kv_heads=a.kv_heads, head_dim=a.head_dim,
                  latent_dim=a.latent_dim, dtype=a.dtype,
                  sliding_window=a.sliding_window)
    if a.cmd == "kv":
        return kv_bytes(spec, batch=a.batch, seq_len=a.seq_len,
                        paging_block_tokens=a.paging_block_tokens,
                        paging_overhead_fraction=a.paging_overhead_fraction)
    return {"max_batch": max_batch_for_kv(
        spec, seq_len=a.seq_len, kv_budget_bytes=a.kv_budget_bytes,
        paging_block_tokens=a.paging_block_tokens,
        paging_overhead_fraction=a.paging_overhead_fraction),
        "kv_budget_bytes": a.kv_budget_bytes,
        "seq_len": a.seq_len,
        "seq_effective": _effective_seq_len(spec, a.seq_len)}


if __name__ == "__main__":
    _cli()
