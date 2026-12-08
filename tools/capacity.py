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
"""

from __future__ import annotations

import argparse
import json
import math
from dataclasses import dataclass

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


def format_sizes(n_bytes: float) -> dict:
    """Return a size in bytes, decimal GB and binary GiB."""
    return {
        "bytes": int(round(n_bytes)),
        "GB": round(n_bytes / GB, 4),
        "GiB": round(n_bytes / GIB, 4),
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
    # min(seq_len, window). 0 / None means no window.
    sliding_window: int = 0

    def bytes_per_element(self) -> float:
        try:
            return BYTES_PER_PARAM[self.dtype.lower()]
        except KeyError as exc:
            raise ValueError(f"unknown dtype {self.dtype!r}") from exc

    def elements_per_token_per_layer(self) -> int:
        fam = self.family.lower()
        if fam == "mla":
            if self.latent_dim <= 0:
                raise ValueError("MLA requires latent_dim > 0")
            return self.latent_dim
        if fam in ("mha", "gqa", "mqa"):
            if self.kv_heads <= 0 or self.head_dim <= 0:
                raise ValueError(f"{fam} requires kv_heads>0, head_dim>0")
            if fam == "mha" and self.q_heads and self.kv_heads != self.q_heads:
                raise ValueError("MHA requires kv_heads == q_heads")
            if fam == "mqa" and self.kv_heads != 1:
                raise ValueError("MQA requires kv_heads == 1")
            # Two tensors (K and V) per token per layer.
            return 2 * self.kv_heads * self.head_dim
        raise ValueError(f"unknown family {self.family!r}")


def kv_bytes_per_token(spec: KVSpec) -> float:
    """KV Cache bytes for one token, across all layers."""
    return spec.layers * spec.elements_per_token_per_layer() * spec.bytes_per_element()


def kv_bytes(spec: KVSpec, batch: int, seq_len: int,
             paging_block_tokens: int = 0,
             paging_overhead_fraction: float = 0.0) -> dict:
    """Total KV Cache for ``batch`` sequences of ``seq_len`` tokens.

    KV = batch * seq_eff * layers * elements_per_token_per_layer * b,
    where seq_eff = min(seq_len, sliding_window) when a window applies.

    PagedAttention: with ``paging_block_tokens`` > 0 (typically 16),
    each sequence wastes on average half a block and at most one full
    block minus one token; the bound reported here is the worst case
    (every sequence wastes block-1 tokens). ``paging_overhead_fraction``
    is an additional allocator / fragmentation allowance, applied on
    top and reported separately so it is not hidden inside the total.
    """
    if batch <= 0 or seq_len <= 0:
        raise ValueError("batch and seq_len must be positive")
    if spec.layers <= 0:
        raise ValueError("layers must be positive")
    seq_eff = seq_len
    if spec.sliding_window:
        seq_eff = min(seq_len, spec.sliding_window)
    per_token = kv_bytes_per_token(spec)
    base = batch * seq_eff * per_token
    waste_tokens = 0
    if paging_block_tokens > 0:
        waste_per_seq = paging_block_tokens - 1
        waste_tokens = batch * waste_per_seq
        base += waste_tokens * per_token
    overhead = base * paging_overhead_fraction
    total = base + overhead
    out = format_sizes(total)
    out.update({
        "family": spec.family,
        "batch": batch,
        "seq_len": seq_len,
        "seq_effective": seq_eff,
        "per_token_bytes": int(round(per_token)),
        "per_token_per_layer_bytes": int(round(
            spec.elements_per_token_per_layer() * spec.bytes_per_element())),
        "paging_waste_tokens_max": waste_tokens,
        "paging_overhead_bytes": int(round(overhead)),
        "paging_overhead_fraction": paging_overhead_fraction,
    })
    return out


def total_footprint(weight: dict, kv: dict, activations_bytes: int = 0,
                    runtime_reserved_bytes: int = 0) -> dict:
    """Combined footprint: weights + KV + activations + runtime reserve.

    This is the number a deployment decision must use. Every term is
    shown separately so a wrong term can be spotted and replaced.
    """
    total = (weight["bytes"] + kv["bytes"] + activations_bytes
             + runtime_reserved_bytes)
    return {
        "total": format_sizes(total),
        "weights": format_sizes(weight["bytes"]),
        "kv_cache": format_sizes(kv["bytes"]),
        "activations": format_sizes(activations_bytes),
        "runtime_reserved": format_sizes(runtime_reserved_bytes),
    }


def max_batch_for_kv(spec: KVSpec, seq_len: int, kv_budget_bytes: int) -> int:
    """Largest batch that fits ``kv_budget_bytes`` at ``seq_len``.

    Returns 0 when even one sequence does not fit. Uses the exact
    per-sequence cost, not a rounded per-token figure.
    """
    per_seq = seq_len * kv_bytes_per_token(spec)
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
    a = p.parse_args()
    if a.cmd == "weights":
        print(json.dumps(weight_bytes(WeightSpec(
            params=a.params, dtype=a.dtype,
            metadata_fraction=a.metadata_fraction)), indent=2, ensure_ascii=False))
    else:
        spec = KVSpec(layers=a.layers, family=a.family, q_heads=a.q_heads,
                      kv_heads=a.kv_heads, head_dim=a.head_dim,
                      latent_dim=a.latent_dim, dtype=a.dtype,
                      sliding_window=a.sliding_window)
        print(json.dumps(kv_bytes(spec, batch=a.batch, seq_len=a.seq_len,
                                  paging_block_tokens=a.paging_block_tokens,
                                  paging_overhead_fraction=a.paging_overhead_fraction),
                         indent=2, ensure_ascii=False))


if __name__ == "__main__":
    _cli()
