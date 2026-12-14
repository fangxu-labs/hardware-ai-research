/* Node tests for docs/tools/browser/compare.js (MUSE-006-T3).
 *
 * Usage: node tools/browser/test_compare.js
 * Covers: hardware comparison (normal, best-marking, missing data),
 * model/hardware fit (FITS / DOES_NOT_FIT / UNKNOWN, shared memory,
 * KV basis, TPOT bound), abnormal inputs (unknown ids, duplicates,
 * too few/too many, negative/zero/non-integer/huge values), and
 * snapshot freshness of docs/tools/browser/compare-data.js against
 * the canonical data/*.json files. Exit 0 = pass, 1 = failure.
 */
"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const ROOT = path.join(__dirname, "..", "..");
const compare = require("../../docs/tools/browser/compare.js");
const C = require("../../docs/tools/browser/capacity.js");

const data = require("../../docs/tools/browser/compare-data.js");

let passed = 0;
function ok(label, fn) { fn(); passed++; console.log("ok   " + label); }
function near(a, b, tol) { assert.ok(Math.abs(a - b) <= tol, a + " vs " + b); }

/* ---------- hardware comparison ---------- */

ok("compare: A100/L40S/4090 bandwidth best is A100; design power is not ranked", () => {
  const r = compare.compareHardware(data, ["HW-0001", "HW-0002", "HW-0003"]);
  assert.equal(r.columns.length, 3);
  const row = (k) => r.rows.find((x) => x.key === k);
  assert.equal(row("bandwidth_gb_s").best, 0); // 2039 > 1008 > 864
  assert.deepEqual(row("bandwidth_gb_s").values, [2039, 864, 1008]);
  assert.equal(row("tdp_w").best, null); // different power definitions
  assert.equal(row("bf16_tflops").best, 1); // 362 > 330 > 312
  assert.equal(row("fp8_tflops").best, 1); // 733 > 661, A100 null excluded
  assert.deepEqual(row("fp8_tflops").values, [null, 733, 661]);
});

ok("compare: derived rows are recomputable (bandwidth/TDP, BF16/TDP)", () => {
  const r = compare.compareHardware(data, ["HW-0001", "HW-0002"]);
  const row = (k) => r.rows.find((x) => x.key === k);
  near(row("bandwidth_per_watt").values[0], 2039 / 400, 1e-9);
  near(row("bandwidth_per_watt").values[1], 864 / 350, 1e-9);
  assert.equal(row("bandwidth_per_watt").derived, "bandwidth_gb_s / tdp_w");
  near(row("bf16_per_watt").values[0], 312 / 400, 1e-9);
  assert.equal(row("bandwidth_per_watt").best, null);
});

ok("compare: all-null record (Ascend 910B) never wins, values stay null", () => {
  const r = compare.compareHardware(data, ["HW-0001", "HW-0017"]);
  for (const row of r.rows) {
    if (row.key === "memory_gb" || row.key === "bandwidth_gb_s"
        || row.key === "bf16_tflops") {
      assert.equal(row.values[1], null);
      assert.equal(row.best, 0);
    }
  }
});

ok("compare: exactly 2 and exactly 4 selections are accepted", () => {
  compare.compareHardware(data, ["HW-0001", "HW-0002"]);
  compare.compareHardware(data, ["HW-0001", "HW-0002", "HW-0003", "HW-0004"]);
});

ok("compare: rejects 1, 5, duplicate, unknown ids", () => {
  assert.throws(() => compare.compareHardware(data, ["HW-0001"]), /至少选择 2/);
  assert.throws(() => compare.compareHardware(data,
    ["HW-0001", "HW-0002", "HW-0003", "HW-0004", "HW-0005"]), /最多选择 4/);
  assert.throws(() => compare.compareHardware(data, ["HW-0001", "HW-0001"]), /重复/);
  assert.throws(() => compare.compareHardware(data, ["HW-0001", "HW-NOPE"]), /未知/);
  assert.throws(() => compare.compareHardware(data, "HW-0001"), /数组/);
});

/* ---------- model / hardware fit ---------- */

ok("fit: Qwen2.5-7B BF16 batch16 seq4096 fits A100 80GB (hand-checked)", () => {
  const r = compare.fitModel(data, "MDL-0001", "HW-0001",
    { dtype: "bf16", kvDtype: "bf16", batch: 16, seqLen: 4096,
      runtimeReservedBytes: 2000000000 });
  assert.equal(r.weights.bytes, 15240000000); // 7.62e9 x 2
  assert.equal(r.kv_cache.bytes, 3758096384); // 16 x 4096 x 57344
  assert.equal(r.total.bytes, 20998096384);
  assert.equal(r.headroom_bytes, 80000000000 - 20998096384);
  assert.equal(r.verdict, "FITS");
  assert.equal(r.max_batch_at_this_memory, 267);
  assert.equal(r.kv_basis, "recorded kv_bytes_per_token_bf16 scaled by KV dtype");
});

ok("fit: FP8 KV halves the per-token cost (same model, same batch)", () => {
  const r = compare.fitModel(data, "MDL-0001", "HW-0001",
    { dtype: "bf16", kvDtype: "fp8", batch: 16, seqLen: 4096,
      runtimeReservedBytes: 2000000000 });
  assert.equal(r.kv_per_token_bytes, 28672);
  assert.equal(r.kv_cache.bytes, 1879048192);
  assert.equal(r.verdict, "FITS");
});

ok("fit: sliding window caps the effective sequence length", () => {
  const r = compare.fitModel(data, "MDL-0001", "HW-0001",
    { dtype: "bf16", kvDtype: "bf16", batch: 1, seqLen: 32768,
      slidingWindow: 4096, runtimeReservedBytes: 0 });
  assert.equal(r.inputs.seq_effective, 4096);
  assert.equal(r.kv_cache.bytes, 4096 * 57344);
});

ok("fit: DeepSeek-V3 BF16 does not fit a 16GB T4", () => {
  const r = compare.fitModel(data, "MDL-0007", "HW-0004",
    { dtype: "bf16", kvDtype: "bf16", batch: 1, seqLen: 4096,
      runtimeReservedBytes: 0 });
  assert.equal(r.weights.bytes, 1368980000000); // 684.49e9 x 2
  assert.equal(r.verdict, "DOES_NOT_FIT");
  assert.ok(r.headroom_bytes < 0);
  assert.equal(r.max_batch_at_this_memory, 0);
});

ok("fit: Llama-4-Scout has no KV data -> UNKNOWN, weights still shown", () => {
  const r = compare.fitModel(data, "MDL-0021", "HW-0001",
    { dtype: "bf16", batch: 1, seqLen: 4096, runtimeReservedBytes: 0 });
  assert.equal(r.weights.bytes, 217280000000); // 108.64e9 x 2
  assert.equal(r.kv_cache, null);
  assert.equal(r.total, null);
  assert.equal(r.verdict, "UNKNOWN");
  assert.ok(r.warnings.some((w) => w.includes("KV Cache")));
});

ok("fit: shared-memory hardware (DGX Spark) is UNKNOWN, not a fit", () => {
  const r = compare.fitModel(data, "MDL-0001", "HW-NVIDIA-DGX-SPARK",
    { dtype: "bf16", batch: 1, seqLen: 4096, runtimeReservedBytes: 0 });
  assert.equal(r.verdict, "UNKNOWN");
  assert.ok(r.total !== null); // upper-bound reference still computed
  assert.ok(r.warnings.some((w) => w.includes("共享内存")));
});

ok("fit: TPOT Roofline bound matches the selector formula (A100, 7B, b16)", () => {
  const r = compare.fitModel(data, "MDL-0001", "HW-0001",
    { dtype: "bf16", batch: 16, seqLen: 4096, runtimeReservedBytes: 0 });
  const t = r.tpot_bound;
  assert.ok(t !== null);
  assert.equal(t.peak_tflops_used, 312);
  near(t.arithmetic_intensity_flop_per_byte, 16.0, 1e-9);
  near(t.bound_tok_per_s_peak, 2140.68, 0.05);
  near(t.tpot_bound_ms_peak, 7.47, 0.05);
  near(t.tpot_bound_ms_achievable, 10.68, 0.05);
  assert.ok(t.note.includes("不是实测"));
});

ok("fit: no TPOT bound when the hardware has no peak for the dtype", () => {
  const r = compare.fitModel(data, "MDL-0001", "HW-NVIDIA-DGX-SPARK",
    { dtype: "bf16", batch: 1, seqLen: 4096, runtimeReservedBytes: 0 });
  assert.equal(r.tpot_bound, null);
  assert.ok(r.warnings.some((w) => w.includes("TPOT")));
});

ok("fit: rejects bad inputs", () => {
  const base = { dtype: "bf16", batch: 1, seqLen: 4096 };
  assert.throws(() => compare.fitModel(data, "MDL-0001", "HW-0001", { ...base, batch: 0 }), /batch/);
  assert.throws(() => compare.fitModel(data, "MDL-0001", "HW-0001", { ...base, batch: 1.5 }), /batch/);
  assert.throws(() => compare.fitModel(data, "MDL-0001", "HW-0001", { ...base, seqLen: -1 }), /seq_len/);
  assert.throws(() => compare.fitModel(data, "MDL-0001", "HW-0001", { ...base, batch: 1e16 }), /安全整数/);
  assert.throws(() => compare.fitModel(data, "MDL-0001", "HW-0001", { ...base, slidingWindow: -4 }), /sliding_window/);
  assert.throws(() => compare.fitModel(data, "MDL-0001", "HW-0001", { ...base, activationsBytes: -1 }), /activations/);
  assert.throws(() => compare.fitModel(data, "MDL-0001", "HW-0001", { ...base, achievableFraction: 0 }), /achievable/);
  assert.throws(() => compare.fitModel(data, "MDL-0001", "HW-0001", { ...base, achievableFraction: 1.5 }), /achievable/);
  assert.throws(() => compare.fitModel(data, "MDL-0001", "HW-0001", { ...base, kvDtype: "int4" }), /KV 精度/);
  assert.throws(() => compare.fitModel(data, "MDL-NOPE", "HW-0001", base), /未知的模型/);
  assert.throws(() => compare.fitModel(data, "MDL-0001", "HW-NOPE", base), /未知的硬件/);
  assert.throws(() => compare.fitModel(data, "MDL-0001", "HW-0017", base), /无 memory_gb/);
});

/* ---------- KV cross-check vs capacity.js ---------- */

ok("kv: recorded per-token BF16 cost matches capacity.kvBytesPerToken (non-MLA)", () => {
  let checked = 0;
  for (const m of data.models) {
    if (m.attention === "mla") continue; // latent_dim is not in the data
    if (!m.layers || !m.num_kv_heads || !m.head_dim || !m.kv_bytes_per_token_bf16) continue;
    const spec = { layers: m.layers, family: m.attention,
      qHeads: m.num_attention_heads || 0, kvHeads: m.num_kv_heads,
      headDim: m.head_dim, latentDim: 0, dtype: "bf16", slidingWindow: 0 };
    assert.equal(C.kvBytesPerToken(spec), m.kv_bytes_per_token_bf16, m.id);
    checked++;
  }
  assert.ok(checked >= 20, "expected >=20 cross-checked models, got " + checked);
  console.log("      cross-checked " + checked + " models");
});

/* ---------- snapshot freshness vs canonical data ---------- */

ok("snapshot: compare-data.js matches data/hardware.json + catalog + models.json", () => {
  const hwJson = JSON.parse(fs.readFileSync(path.join(ROOT, "data", "hardware.json"), "utf-8"));
  const hwCat = JSON.parse(fs.readFileSync(path.join(ROOT, "data", "hardware", "catalog.json"), "utf-8"));
  const mdJson = JSON.parse(fs.readFileSync(path.join(ROOT, "data", "models.json"), "utf-8"));
  assert.equal(data.hardware.length, hwJson.length + hwCat.length);
  assert.equal(data.models.length, mdJson.length);
  const byId = new Map(data.hardware.map((h) => [h.id, h]));
  for (const r of hwJson) {
    const s = byId.get(r.id);
    assert.ok(s, r.id);
    assert.equal(s.memory_gb, (r.memory || {}).size_gb ?? null);
    assert.equal(s.bandwidth_gb_s, (r.memory || {}).bandwidth_gb_s ?? null);
    assert.equal(s.bf16_tflops, (r.compute || {}).bf16_tflops ?? null);
    assert.equal(s.tdp_w, r.tdp_w ?? null);
  }
  for (const r of hwCat) {
    const s = byId.get(r.id);
    assert.ok(s, r.id);
    assert.equal(s.memory_gb, r.memory_gb);
    assert.equal(s.bandwidth_gb_s, r.bandwidth_gb_s);
    assert.equal(s.memory_scope, r.memory_scope);
  }
  const mById = new Map(data.models.map((m) => [m.id, m]));
  for (const r of mdJson) {
    const s = mById.get(r.id);
    assert.ok(s, r.id);
    assert.equal(s.params_total_b, r.params_total_b ?? null);
    assert.equal(s.kv_bytes_per_token_bf16, r.kv_bytes_per_token_bf16 ?? null);
    assert.equal(s.attention, r.attention ?? null);
  }
  const hwIds = data.hardware.map((h) => h.id);
  assert.equal(new Set(hwIds).size, hwIds.length);
  const mdIds = data.models.map((m) => m.id);
  assert.equal(new Set(mdIds).size, mdIds.length);
});

ok("lists: listHardware/listModels expose every snapshot entry", () => {
  assert.equal(compare.listHardware(data).length, data.hardware.length);
  assert.equal(compare.listModels(data).length, data.models.length);
  assert.equal(compare.listModels(data).find((m) => m.id === "MDL-0021").kv_known, false);
  assert.equal(compare.listModels(data).find((m) => m.id === "MDL-0001").kv_known, true);
});

ok("fit: do not claim fit from unverified sliding window or Dense bound for MoE", () => {
  const slide=compare.fitModel(data,"MDL-0001","HW-0001",{seqLen:32768,slidingWindow:4096});
  assert.equal(slide.verdict,"UNKNOWN");
  const moe=compare.fitModel(data,"MDL-0007","HW-0001",{dtype:"bf16"});
  assert.equal(moe.tpot_bound,null);
});
ok("compare: mixed memory scopes not ranked", () => {
  const r=compare.compareHardware(data,["HW-0001","HW-NVIDIA-DGX-SPARK"]);
  assert.equal(r.rows.find(x=>x.key==="memory_gb").best,null);
  assert.equal(r.rows.find(x=>x.key==="bandwidth_gb_s").best,null);
});
ok("fit: precision-specific peak cannot use a different dtype", () => {
  const d=JSON.parse(JSON.stringify(data));
  const h=d.hardware.find(x=>x.id==="HW-0001");h.bf16_tflops=null;
  assert.equal(compare.fitModel(d,"MDL-0001","HW-0001",{dtype:"bf16"}).tpot_bound,null);
});
ok("compare: AMD TBP and NVIDIA maximum power visible but unranked", () => {
  const r=compare.compareHardware(data,["HW-0048","HW-0050"]);
  assert.deepEqual(r.rows.find(x=>x.key==="tdp_w").values,[1000,600]);
  for(const key of ["tdp_w","bandwidth_per_watt","bf16_per_watt"])assert.equal(r.rows.find(x=>x.key===key).best,null);
});
console.log("PASS: compare tests (" + passed + " cases)");
