"""Generate docs/tools/browser/compare-data.js from the canonical catalogs.

The snapshot is the numeric data behind the browser hardware-comparison
and model/hardware-fit tools (docs/tools/browser/compare.html,
fit.html). It is generated, not hand-written: re-run after any change
to data/hardware.json, data/hardware/catalog.json or data/models.json
and commit the result together with the generator.

    python tools/browser/generate_compare_data.py

Normalisation rules (all nulls preserved, never invented):
* hardware.json (46 records): memory/bandwidth/compute/tdp taken as
  recorded. ``memory_scope`` is NOT in that file, so it is inferred
  from category only -- gpu/accelerator -> dedicated-per-accelerator,
  soc/cpu -> shared-system, anything else -> null -- and the file
  header says so. A shared-system scope means the fit tool must NOT
  treat the full memory size as usable GPU memory.
* hardware/catalog.json (7 records): memory_scope is recorded
  explicitly and used as-is; compute (TFLOPS/TOPS) is absent there,
  so those fields are null. ``kind`` is kept verbatim as ``category``.
* models.json (30 records): params_total_b is the stored parameter
  count in billions, rounded to 2 decimals in the source; the fit
  tool uses params_total_b * 1e9 and says so in its output.
  kv_bytes_per_token_bf16 is the recorded BF16 per-token KV cost
  (layers included); it is the authority for MLA models, whose
  latent_dim is not in the data. Models with null architecture fields
  (Llama-4 Scout/Maverick, Mistral-Large-2407) have null KV cost and
  the fit tool reports KV as unknown instead of guessing.
* Duplicate models in data/models/catalog.json (Qwen2.5-7B/72B,
  DeepSeek-V2) are NOT merged in: models.json is the single source
  of truth for the fit tool, because catalog.json has null
  total_parameters_b.
"""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def _urls(sources) -> list:
    seen = []
    for s in sources or []:
        url = s.get("url") if isinstance(s, dict) else None
        if url and url not in seen:
            seen.append(url)
    return seen


def _hardware_from_json() -> list:
    out = []
    for r in json.loads((ROOT / "data" / "hardware.json").read_text(encoding="utf-8")):
        mem = r.get("memory") or {}
        comp = r.get("compute") or {}
        cat = r.get("category")
        if cat in ("gpu", "accelerator"):
            scope = "dedicated-per-accelerator"
        elif cat in ("soc", "cpu"):
            scope = "shared-system"
        else:
            scope = None
        out.append({
            "id": r["id"],
            "vendor": r.get("vendor"),
            "product": r.get("product"),
            "category": cat,
            "architecture": r.get("architecture"),
            "process_nm": r.get("process_nm"),
            "memory_type": mem.get("type"),
            "memory_gb": mem.get("size_gb"),
            "bandwidth_gb_s": mem.get("bandwidth_gb_s"),
            "memory_scope": scope,
            "fp16_tflops": comp.get("fp16_tflops"),
            "bf16_tflops": comp.get("bf16_tflops"),
            "fp8_tflops": comp.get("fp8_tflops"),
            "int8_tops": comp.get("int8_tops"),
            "tdp_w": r.get("tdp_w"),
            "launch": r.get("launch"),
            "sources": _urls(r.get("sources")),
        })
    return out


def _hardware_from_catalog() -> list:
    out = []
    for r in json.loads((ROOT / "data" / "hardware" / "catalog.json").read_text(encoding="utf-8")):
        out.append({
            "id": r["id"],
            "vendor": r.get("vendor"),
            "product": r.get("name"),
            "category": r.get("kind"),
            "architecture": r.get("architecture"),
            "process_nm": None,
            "memory_type": r.get("memory_type"),
            "memory_gb": r.get("memory_gb"),
            "bandwidth_gb_s": r.get("bandwidth_gb_s"),
            "memory_scope": r.get("memory_scope"),
            "fp16_tflops": None,
            "bf16_tflops": None,
            "fp8_tflops": None,
            "int8_tops": None,
            "tdp_w": None,
            "launch": None,
            "sources": [r["source_id"]] if r.get("source_id") else [],
        })
    return out


def _models() -> list:
    out = []
    for r in json.loads((ROOT / "data" / "models.json").read_text(encoding="utf-8")):
        out.append({
            "id": r["id"],
            "name": r.get("name"),
            "organization": r.get("organization"),
            "family": r.get("family"),
            "architecture": r.get("architecture"),
            "params_total_b": r.get("params_total_b"),
            "params_active_b": r.get("params_active_b"),
            "layers": r.get("layers"),
            "num_attention_heads": r.get("num_attention_heads"),
            "num_kv_heads": r.get("num_kv_heads"),
            "head_dim": r.get("head_dim"),
            "attention": r.get("attention"),
            "context_tokens": r.get("context_tokens"),
            "dtype": r.get("dtype"),
            "kv_bytes_per_token_bf16": r.get("kv_bytes_per_token_bf16"),
            "config_url": r.get("config_url"),
            "sources": _urls(r.get("sources")),
        })
    return out


def build() -> dict:
    hw = _hardware_from_json() + _hardware_from_catalog()
    hw.sort(key=lambda x: ((x["vendor"] or ""), (x["product"] or "")))
    models = _models()
    models.sort(key=lambda x: (x["name"] or ""))
    return {
        "meta": {
            "generated_on": date.today().isoformat(),
            "generated_from": [
                "data/hardware.json",
                "data/hardware/catalog.json",
                "data/models.json",
            ],
            "hardware_count": len(hw),
            "model_count": len(models),
            "notes": [
                "memory_scope for data/hardware.json records is inferred from category (gpu/accelerator = dedicated-per-accelerator, soc/cpu = shared-system); see generator docstring.",
                "Null means the canonical data has no value; the tools show it as missing, never as zero.",
                "params_total_b is rounded to 2 decimals in data/models.json; weight bytes derived from it are approximate.",
            ],
        },
        "hardware": hw,
        "models": models,
    }


def main() -> None:
    data = build()
    out = ROOT / "docs" / "tools" / "browser" / "compare-data.js"
    header = (
        "/* Generated snapshot for the hardware-comparison and "
        "model/hardware-fit tools. Do not hand-edit: regenerate with\n"
        " *   python tools/browser/generate_compare_data.py\n"
        " * Null = no value in the canonical data, shown as missing, "
        "never as zero. */\n"
    )
    body = json.dumps(data, ensure_ascii=False, indent=2)
    out.write_text(
        header
        + "(function (root) {\n  \"use strict\";\n  var data = "
        + body
        + ";\n  if (typeof module !== \"undefined\" && module.exports) "
        + "module.exports = data;\n  else root.HarCompareData = data;\n"
        + "})(typeof self !== \"undefined\" ? self : this);\n",
        encoding="utf-8")
    print(f"wrote {out} "
          f"({data['meta']['hardware_count']} hardware, "
          f"{data['meta']['model_count']} models)")


if __name__ == "__main__":
    main()
