/* FANGXU-HAR capacity calculators — browser version (MUSE-002).
 *
 * Pure functions, no DOM, no network, no backend. This file mirrors
 * tools/capacity.py exactly: same formulas, same validation rules,
 * same GB (10**9) vs GiB (2**30) distinction. Any change here must
 * also change capacity.py, and tools/browser/test_consistency.js
 * (run from tools/test_browser_consistency.py) fails the build if
 * the two implementations disagree on the shared cases in
 * tools/browser/consistency.json.
 *
 * Works in Node (module.exports) and in the browser (window.HarCapacity).
 */
(function (root) {
  "use strict";
  var GB = 1e9;
  var GIB = Math.pow(2, 30);
  var BYTES_PER_PARAM = {
    fp32: 4.0, tf32: 4.0, bf16: 2.0, fp16: 2.0,
    fp8: 1.0, int8: 1.0, int4: 0.5, nf4: 0.5
  };

  function round4(x) { return Math.round(x * 10000) / 10000; }

  function formatSizes(nBytes) {
    return { bytes: Math.round(nBytes), GB: round4(nBytes / GB), GiB: round4(nBytes / GIB) };
  }

  function bytesPerParam(dtype) {
    var b = BYTES_PER_PARAM[String(dtype).toLowerCase()];
    if (b === undefined) throw new Error("unknown dtype '" + dtype + "'");
    return b;
  }

  /* ---------------- weights ---------------- */
  function weightBytes(spec) {
    var params = spec.params, dtype = spec.dtype || "bf16";
    var metadataFraction = spec.metadataFraction || 0;
    var tied = spec.tiedEmbeddingParams || 0;
    if (!(params > 0)) throw new Error("params must be positive");
    if (!(metadataFraction >= 0 && metadataFraction < 1))
      throw new Error("metadata_fraction must be in [0, 1)");
    if (tied < 0)
      throw new Error("tied_embedding_params must be >= 0 (a negative subtraction would invent parameters)");
    if (tied > params)
      throw new Error("tied_embedding_params (" + tied + ") cannot exceed params (" + params + ")");
    var bpp = bytesPerParam(dtype);
    var raw = params * bpp;
    var total = (raw - tied * bpp) * (1 + metadataFraction);
    var out = formatSizes(total);
    out.params = params; out.dtype = dtype; out.bytes_per_param = bpp;
    out.raw_bytes = Math.round(raw);
    out.tied_embedding_bytes_subtracted = Math.round(tied * bpp);
    out.metadata_fraction = metadataFraction;
    return out;
  }

  /* ---------------- KV cache ---------------- */
  function validateKVSpec(spec) {
    if (!(spec.layers > 0)) throw new Error("layers must be positive");
    if (spec.slidingWindow !== undefined && spec.slidingWindow < 0)
      throw new Error("sliding_window must be >= 0 (0 = no window)");
    var fam = String(spec.family || "gqa").toLowerCase();
    if (["mha", "gqa", "mqa", "mla"].indexOf(fam) < 0)
      throw new Error("unknown family '" + spec.family + "'");
    bytesPerParam(spec.dtype || "bf16");
    if (fam === "mla") {
      if (!(spec.latentDim > 0)) throw new Error("MLA requires latent_dim > 0");
      return fam;
    }
    if (!(spec.qHeads > 0)) throw new Error(fam + " requires q_heads > 0");
    if (!(spec.kvHeads > 0) || !(spec.headDim > 0))
      throw new Error(fam + " requires kv_heads > 0, head_dim > 0");
    if (fam === "mha" && spec.kvHeads !== spec.qHeads)
      throw new Error("MHA requires kv_heads == q_heads");
    if (fam === "gqa") {
      if (spec.kvHeads > spec.qHeads)
        throw new Error("GQA requires kv_heads <= q_heads (got kv_heads=" + spec.kvHeads + ", q_heads=" + spec.qHeads + ")");
      if (spec.qHeads % spec.kvHeads !== 0)
        throw new Error("GQA requires q_heads divisible by kv_heads (got q_heads=" + spec.qHeads + ", kv_heads=" + spec.kvHeads + ")");
    }
    if (fam === "mqa" && spec.kvHeads !== 1)
      throw new Error("MQA requires kv_heads == 1");
    return fam;
  }

  function elementsPerTokenPerLayer(spec) {
    var fam = validateKVSpec(spec);
    if (fam === "mla") return spec.latentDim;
    return 2 * spec.kvHeads * spec.headDim;
  }

  function kvBytesPerToken(spec) {
    return spec.layers * elementsPerTokenPerLayer(spec) * bytesPerParam(spec.dtype || "bf16");
  }

  function effectiveSeqLen(spec, seqLen) {
    return spec.slidingWindow ? Math.min(seqLen, spec.slidingWindow) : seqLen;
  }

  function perSequenceKvBytes(spec, seqLen, pagingBlockTokens, pagingOverheadFraction) {
    pagingBlockTokens = pagingBlockTokens || 0;
    pagingOverheadFraction = pagingOverheadFraction || 0;
    if (pagingBlockTokens < 0) throw new Error("paging_block_tokens must be >= 0");
    if (pagingOverheadFraction < 0) throw new Error("paging_overhead_fraction must be >= 0");
    var waste = pagingBlockTokens > 0 ? pagingBlockTokens - 1 : 0;
    var base = (effectiveSeqLen(spec, seqLen) + waste) * kvBytesPerToken(spec);
    return base * (1 + pagingOverheadFraction);
  }

  function kvBytes(spec, batch, seqLen, opts) {
    opts = opts || {};
    if (!(batch > 0) || !(seqLen > 0))
      throw new Error("batch and seq_len must be positive");
    var block = opts.pagingBlockTokens || 0;
    var frac = opts.pagingOverheadFraction || 0;
    var perSeq = perSequenceKvBytes(spec, seqLen, block, frac);
    var total = batch * perSeq;
    var seqEff = effectiveSeqLen(spec, seqLen);
    var wastePerSeq = block > 0 ? block - 1 : 0;
    var out = formatSizes(total);
    out.family = String(spec.family || "gqa").toLowerCase();
    out.batch = batch; out.seq_len = seqLen; out.seq_effective = seqEff;
    out.per_token_bytes = Math.round(kvBytesPerToken(spec));
    out.per_token_per_layer_bytes = Math.round(
      elementsPerTokenPerLayer(spec) * bytesPerParam(spec.dtype || "bf16"));
    out.paging_waste_tokens_max = batch * wastePerSeq;
    out.paging_overhead_bytes = Math.round(
      total - batch * (seqEff + wastePerSeq) * kvBytesPerToken(spec));
    out.paging_overhead_fraction = frac;
    return out;
  }

  function maxBatchForKv(spec, seqLen, kvBudgetBytes, opts) {
    opts = opts || {};
    if (!(seqLen > 0)) throw new Error("seq_len must be positive");
    if (kvBudgetBytes < 0) throw new Error("kv_budget_bytes must be >= 0");
    var perSeq = perSequenceKvBytes(spec, seqLen,
      opts.pagingBlockTokens || 0, opts.pagingOverheadFraction || 0);
    if (!(perSeq > 0)) throw new Error("per-sequence KV cost must be positive");
    return Math.floor(kvBudgetBytes / perSeq);
  }

  var api = {
    GB: GB, GIB: GIB, BYTES_PER_PARAM: BYTES_PER_PARAM,
    formatSizes: formatSizes, weightBytes: weightBytes,
    kvBytesPerToken: kvBytesPerToken, kvBytes: kvBytes,
    maxBatchForKv: maxBatchForKv, validateKVSpec: validateKVSpec
  };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.HarCapacity = api;
})(typeof self !== "undefined" ? self : this);
