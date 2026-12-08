/* Node consistency check: docs/tools/browser/capacity.js vs Python.
 *
 * Usage: node tools/browser/test_consistency.js
 * Reads tools/browser/consistency.json (generated from Python by
 * tools/browser/generate_consistency.py) and runs every case through
 * the browser implementation. Bytes must match exactly; GB/GiB must
 * match within 1e-4 (both sides use round-half-up to 4 decimals:
 * Python Decimal ROUND_HALF_UP, JS Math.round; the tolerance is
 * only a float-representation guard, not a licence to differ).
 * Error cases must throw. Exit 0 = consistent, 1 = mismatch.
 */
"use strict";
const fs = require("fs");
const path = require("path");
const C = require("../../docs/tools/browser/capacity.js");

const data = JSON.parse(fs.readFileSync(
  path.join(__dirname, "consistency.json"), "utf-8"));

let failures = 0;
function check(label, ok, detail) {
  if (ok) { console.log("ok   " + label); }
  else { failures++; console.log("FAIL " + label + " :: " + detail); }
}
function close(a, b, tol) { return Math.abs(a - b) <= tol; }

for (const c of data.weights) {
  const i = c.input;
  const r = C.weightBytes({ params: i.params, dtype: i.dtype || "bf16",
    metadataFraction: i.metadata_fraction || 0,
    tiedEmbeddingParams: i.tied_embedding_params || 0 });
  check("weights " + JSON.stringify(i),
    r.bytes === c.expected.bytes &&
    close(r.GB, c.expected.GB, 1e-4) && close(r.GiB, c.expected.GiB, 1e-4),
    "got bytes=" + r.bytes + " GB=" + r.GB + " GiB=" + r.GiB +
    " want " + JSON.stringify(c.expected));
}
for (const c of data.kv) {
  const i = c.input;
  const spec = { layers: i.layers, family: i.family,
    qHeads: i.q_heads || 0, kvHeads: i.kv_heads || 0,
    headDim: i.head_dim || 0, latentDim: i.latent_dim || 0,
    dtype: i.dtype || "bf16", slidingWindow: i.sliding_window || 0 };
  const r = C.kvBytes(spec, i.batch, i.seq_len,
    { pagingBlockTokens: i.paging_block_tokens || 0,
      pagingOverheadFraction: i.paging_overhead_fraction || 0 });
  check("kv " + i.family + " batch=" + i.batch + " seq=" + i.seq_len,
    r.bytes === c.expected.bytes &&
    close(r.GB, c.expected.GB, 1e-4) && close(r.GiB, c.expected.GiB, 1e-4) &&
    r.per_token_bytes === c.expected.per_token_bytes &&
    r.seq_effective === c.expected.seq_effective,
    "got bytes=" + r.bytes + " per_token=" + r.per_token_bytes +
    " seq_eff=" + r.seq_effective + " want " + JSON.stringify(c.expected));
}
for (const c of data.maxbatch) {
  const i = c.input;
  const spec = { layers: i.layers, family: i.family,
    qHeads: i.q_heads || 0, kvHeads: i.kv_heads || 0,
    headDim: i.head_dim || 0, latentDim: i.latent_dim || 0,
    dtype: i.dtype || "bf16", slidingWindow: i.sliding_window || 0 };
  const n = C.maxBatchForKv(spec, i.seq_len, i.kv_budget_bytes,
    { pagingBlockTokens: i.paging_block_tokens || 0,
      pagingOverheadFraction: i.paging_overhead_fraction || 0 });
  check("maxbatch seq=" + i.seq_len + " budget=" + i.kv_budget_bytes,
    n === c.expected.max_batch,
    "got " + n + " want " + c.expected.max_batch);
}
for (const c of data.errors) {
  let threw = false;
  try {
    if (c.kind === "weights") {
      C.weightBytes({ params: c.input.params,
        tiedEmbeddingParams: c.input.tied_embedding_params || 0 });
    } else {
      const i = c.input;
      C.kvBytesPerToken({ layers: i.layers, family: i.family,
        qHeads: i.q_heads || 0, kvHeads: i.kv_heads || 0,
        headDim: i.head_dim || 0, latentDim: i.latent_dim || 0,
        dtype: i.dtype || "bf16", slidingWindow: i.sliding_window || 0 });
    }
  } catch (e) { threw = true; }
  check("error " + JSON.stringify(c.input), threw, "did not throw");
}

console.log(failures === 0
  ? "PASS: JS matches Python on all shared cases"
  : "FAIL: " + failures + " mismatch(es)");
process.exit(failures === 0 ? 0 : 1);
