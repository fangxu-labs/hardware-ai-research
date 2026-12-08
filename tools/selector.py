"""Workload-anchored GPU selector (MUSE-002 independent innovation).

The problem with real GPU selection is not a lack of numbers -- it is
that the numbers people compare answer the wrong question. Peak FLOPS
answers "how fast in theory at infinite arithmetic intensity";
weight-fit answers "does the file fit". Neither answers the question
a buyer actually asks: "for *my* workload, at *my* latency target,
which card is even possible, and what does each surviving option cost
per token?"

This selector is deliberately *elimination-first*: it never crowns a
winner. It uses the MUSE-001 calculators plus a Roofline upper bound
to rule out GPUs that cannot meet the workload, ranks the survivors
by cost at the bound, and marks every survivor as still needing
measurement. A GPU that passes here has only survived falsification;
it has not been proven fast.

Inputs (all explicit, no hidden defaults that decide for you)
-----------------------------------------------------------
* Workload: model (WeightSpec), attention (KVSpec), batch, retained
  seq_len, per-token latency SLO (TPOT, ms/token), daily token volume.
* GPU candidate: peak FLOPS at the workload dtype, memory bandwidth,
  *usable* VRAM bytes, price (USD/hour). ``achievable_fraction`` is
  the fraction of peak bandwidth the buyer is willing to assume is
  reachable (default 0.7); the selector reports the bound at both
  peak and achievable bandwidth, so the assumption is visible.

Verdicts
---------
* INFEASIBLE -- capacity: weights + KV + reserve do not fit VRAM.
* INFEASIBLE -- bound: even the Roofline upper bound misses the SLO.
  Conditional on the simplified model; verify assumptions first.
* UNDECIDABLE -- passes at peak bandwidth, fails at the achievable
  fraction: the answer depends on a measurement you do not have.
* SURVIVOR -- passes both bounds, ranked by cost per 1M tokens at
  the achievable bound. Still requires a measured TPOT before any
  purchase; the selector says so in the output.

Cost is a scenario estimate at assumed bandwidth, not an unconditional lower bound. Performance scope: dense synchronous decode, one full weight read per step. All verdicts are conditional on these assumptions.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from capacity import (KVSpec, WeightSpec, kv_bytes, max_batch_for_kv,
                      total_footprint, weight_bytes)


@dataclass(frozen=True)
class GPUCandidate:
    """One GPU as the buyer can actually observe it."""

    name: str
    # Peak FLOPS at the workload's dtype (e.g. BF16 dense, no sparsity).
    peak_tflops: float
    # Peak HBM bandwidth in TB/s (10**12 bytes/s, decimal, as vendors quote).
    bandwidth_tbps: float
    # Usable VRAM in bytes (nvidia-smi visible value, not the box label).
    vram_bytes: int
    # USD per GPU-hour (rental or amortised purchase; state which).
    price_per_hour_usd: float
    # Fraction of peak bandwidth assumed reachable. A claim, not a fact:
    # reported alongside every result that uses it.
    achievable_fraction: float = 0.7

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("name must be non-empty")
        if self.peak_tflops <= 0 or self.bandwidth_tbps <= 0:
            raise ValueError("peak_tflops and bandwidth_tbps must be positive")
        if self.vram_bytes <= 0:
            raise ValueError("vram_bytes must be positive")
        if self.price_per_hour_usd < 0:
            raise ValueError("price_per_hour_usd must be >= 0")
        if not 0.0 < self.achievable_fraction <= 1.0:
            raise ValueError("achievable_fraction must be in (0, 1]")


@dataclass(frozen=True)
class Workload:
    """The workload the selection is anchored to."""

    weight: WeightSpec
    kv: KVSpec
    batch: int
    seq_len: int
    # Latency SLO: milliseconds per generated token (TPOT).
    slo_tpot_ms: float
    # Optional: tokens/day, only used for the monthly-cost estimate.
    daily_tokens: int = 0
    # Activations + runtime reserve in bytes (conservative estimate).
    activations_bytes: int = 0
    runtime_reserved_bytes: int = 0
    model_family: str = "dense"

    def __post_init__(self) -> None:
        if self.model_family != "dense":
            raise ValueError("selector supports dense synchronous decode only; MoE requires a separate active-parameter and traffic model")
        if self.batch <= 0 or self.seq_len <= 0:
            raise ValueError("batch and seq_len must be positive")
        if self.slo_tpot_ms <= 0:
            raise ValueError("slo_tpot_ms must be positive")
        if self.daily_tokens < 0:
            raise ValueError("daily_tokens must be >= 0")


def _decode_flops_per_token(weight: WeightSpec, batch: int) -> float:
    """Decode FLOPs per token (upper-bound model, MUSE-001 §2).

    ~2 FLOPs per stored parameter per token (matrix-vector), shared
    across the batch by weight reuse: per-token FLOPs do not grow
    with batch, which is why batching raises throughput, not
    per-token compute. Attention FLOPs are ignored here (small at
    batch=1, growing with seq_len); the doc states this, and the
    selector is therefore optimistic -- another reason its verdicts
    are elimination-only.
    """
    return 2.0 * weight.params


def evaluate(candidate: GPUCandidate, workload: Workload) -> dict:
    """Evaluate one GPU against the workload. Never raises for a
    bad fit -- a bad fit is a verdict, not an exception."""
    w = weight_bytes(workload.weight)
    k = kv_bytes(workload.kv, batch=workload.batch,
                 seq_len=workload.seq_len)
    foot = total_footprint(w, k,
                           activations_bytes=workload.activations_bytes,
                           runtime_reserved_bytes=workload.runtime_reserved_bytes)
    total = foot["total"]["bytes"]
    fits = total <= candidate.vram_bytes

    # Roofline decode bound. Per step the GPU reads the weights once
    # (W bytes) and generates one token per sequence: per-token
    # traffic is W / batch (weight reuse grows with batch) and
    # per-token compute is 2P FLOPs. So the bound in tokens/s is
    # min(P_peak / 2P, B * batch / W). KV traffic is not added, so
    # the bound is optimistic. Stated, not hidden.
    flops_per_token = _decode_flops_per_token(workload.weight, workload.batch)
    traffic_per_token = w["bytes"] / max(workload.batch, 1)
    intensity = flops_per_token / traffic_per_token if traffic_per_token else 0.0
    peak_tflops = candidate.peak_tflops
    # Roofline: R = min(P, B * I), in TFLOP/s.
    bound_tflops = min(peak_tflops, candidate.bandwidth_tbps * intensity)
    bound_tok_s = bound_tflops * 1e12 / flops_per_token if flops_per_token else 0.0
    ach_tflops = min(peak_tflops,
                     candidate.bandwidth_tbps * candidate.achievable_fraction
                     * intensity)
    ach_tok_s = ach_tflops * 1e12 / flops_per_token if flops_per_token else 0.0
    tpot_peak_ms = 1000.0 * workload.batch / bound_tok_s if bound_tok_s else float("inf")
    tpot_ach_ms = 1000.0 * workload.batch / ach_tok_s if ach_tok_s else float("inf")
    bottleneck = ("bandwidth" if candidate.bandwidth_tbps * intensity < peak_tflops
                  else "compute")
    # Scenario cost per 1M tokens at assumed bandwidth.
    cost_per_million = (candidate.price_per_hour_usd / (ach_tok_s * 3600)
                        * 1_000_000) if ach_tok_s else float("inf")
    max_batch = max_batch_for_kv(workload.kv, seq_len=workload.seq_len,
                                 kv_budget_bytes=max(
                                     candidate.vram_bytes - w["bytes"]
                                     - workload.activations_bytes
                                     - workload.runtime_reserved_bytes, 0))

    if not fits:
        verdict = "INFEASIBLE -- capacity"
        reason = (f"weights+KV+reserve {total} B > usable VRAM "
                  f"{candidate.vram_bytes} B")
    elif tpot_peak_ms > workload.slo_tpot_ms:
        verdict = "INFEASIBLE -- bound"
        reason = (f"even the Roofline upper bound ({tpot_peak_ms:.2f} ms/token) "
                  f"misses the SLO ({workload.slo_tpot_ms} ms/token); "
                  f"under the simplified dense full-weight-read assumptions; verify before excluding hardware")
    elif tpot_ach_ms > workload.slo_tpot_ms:
        verdict = "UNDECIDABLE"
        reason = (f"passes at peak bandwidth ({tpot_peak_ms:.2f} ms/token) "
                  f"but fails at achievable fraction "
                  f"{candidate.achievable_fraction} ({tpot_ach_ms:.2f} "
                  f"ms/token); measure real TPOT before deciding")
    else:
        verdict = "SURVIVOR"
        reason = (f"passes both bounds ({tpot_peak_ms:.2f} / "
                  f"{tpot_ach_ms:.2f} ms/token vs SLO "
                  f"{workload.slo_tpot_ms}); still needs a measured "
                  f"TPOT before purchase")
    return {
        "gpu": candidate.name,
        "verdict": verdict,
        "reason": reason,
        "bottleneck": bottleneck,
        "arithmetic_intensity_flop_per_byte": round(intensity, 4),
        "weights_bytes": w["bytes"],
        "kv_bytes": k["bytes"],
        "total_footprint_bytes": total,
        "fits_vram": fits,
        "max_batch_at_this_vram": max_batch,
        "roofline_bound_tok_per_s_peak": round(bound_tok_s, 2),
        "roofline_bound_tok_per_s_achievable": round(ach_tok_s, 2),
        "tpot_bound_ms_peak": round(tpot_peak_ms, 2),
        "tpot_bound_ms_achievable": round(tpot_ach_ms, 2),
        "achievable_fraction_assumed": candidate.achievable_fraction,
        "cost_per_million_tokens_usd_scenario": round(cost_per_million, 4),
        "cost_note": ("Scenario estimate at assumed bandwidth, not an unconditional cost lower bound; measure throughput and utilization."),
    }


def select(candidates: list, workload: Workload) -> dict:
    """Rank candidates for the workload.

    Returns all evaluations plus the survivor ranking (cheapest
    cost-per-1M-tokens at the achievable bound first) and the
    elimination summary. An empty survivor list is a result, not
    an error: measure undecidable candidates and verify assumptions.
    """
    rows = [evaluate(c, workload) for c in candidates]
    survivors = [r for r in rows if r["verdict"] == "SURVIVOR"]
    survivors.sort(key=lambda r: r["cost_per_million_tokens_usd_scenario"])
    undecidable = [r for r in rows if r["verdict"] == "UNDECIDABLE"]
    infeasible = [r for r in rows if r["verdict"].startswith("INFEASIBLE")]
    return {
        "workload": {
            "batch": workload.batch, "seq_len": workload.seq_len,
            "slo_tpot_ms": workload.slo_tpot_ms,
            "daily_tokens": workload.daily_tokens,
        },
        "evaluations": rows,
        "survivors_ranked": [r["gpu"] for r in survivors],
        "undecidable": [r["gpu"] for r in undecidable],
        "infeasible": [r["gpu"] for r in infeasible],
        "recommendation": (
            ("Measure TPOT on the cheapest survivor before buying: "
             + survivors[0]["gpu"]) if survivors else
            ("Measure TPOT on undecidable candidates before changing requirements: " + ", ".join(r["gpu"] for r in undecidable) if undecidable else "No candidate passes the simplified model; verify assumptions before changing requirements.")),
    }
