/* FANGXU-HAR hardware comparison + model/hardware fit — browser version
 * (MUSE-006-T3).
 *
 * Pure functions, no DOM, no network, no backend. Data comes from the
 * generated snapshot docs/tools/browser/compare-data.js
 * (window.HarCompareData), produced by
 * tools/browser/generate_compare_data.py from data/hardware.json,
 * data/hardware/catalog.json and data/models.json. Null in the data
 * means "no value recorded" and is always shown as missing, never
 * silently treated as zero.
 *
 * Capacity math reuses docs/tools/browser/capacity.js
 * (window.HarCapacity): weights W = P x b x (1 + m), GB = 10**9,
 * GiB = 2**30, MLA stores one latent vector per token per layer
 * (no x2 K/V factor). KV per-token costs come from the recorded
 * kv_bytes_per_token_bf16 when present; for non-MLA models with full
 * architecture fields the value is cross-checked against
 * capacity.kvBytesPerToken in the Node tests.
 *
 * The optional TPOT bound reuses the selector formula from
 * tools/selector.py: per-step bound tokens/s =
 * min(peak TFLOPS, bandwidth TB/s x intensity) x 1e12 / (2P), and
 * TPOT = 1000 x batch / bound_tok_s. It is a Roofline upper bound,
 * not a measurement; the output says so.
 *
 * Works in Node (module.exports) and in the browser
 * (window.HarCompare). In the browser, load capacity.js and
 * compare-data.js before this file.
 */
(function (root, factory) {
  "use strict";
  var C;
  var DATA = null;
  if (typeof module !== "undefined" && module.exports) {
    C = require("./capacity.js");
    module.exports = factory(C, null);
  } else {
    C = root.HarCapacity;
    DATA = root.HarCompareData;
    root.HarCompare = factory(C, DATA);
  }
})(typeof self !== "undefined" ? self : this, function (C, DATA) {
  "use strict";

  function fail(msg) { throw new Error(msg); }

  function isNum(x) { return typeof x === "number" && Number.isFinite(x); }

  function needData(data) {
    data = data || DATA;
    if (!data || !Array.isArray(data.hardware) || !Array.isArray(data.models))
      fail("compare data not loaded (HarCompareData missing)");
    return data;
  }

  function findById(list, id, what) {
    for (var i = 0; i < list.length; i++)
      if (list[i].id === id) return list[i];
    fail("unknown " + what + " id '" + id + "'");
    return null;
  }

  function checkIds(ids, list, what) {
    if (!Array.isArray(ids)) fail("ids must be an array");
    if (ids.length < 2) fail("select at least 2 " + what);
    if (ids.length > 4) fail("select at most 4 " + what);
    var seen = {};
    for (var i = 0; i < ids.length; i++) {
      if (typeof ids[i] !== "string" || !ids[i])
        fail(what + " id must be a non-empty string");
      if (seen[ids[i]]) fail("duplicate " + what + " id '" + ids[i] + "'");
      seen[ids[i]] = true;
      findById(list, ids[i], what);
    }
  }

  /* ---------------- hardware comparison ---------------- */

  // Each row: { key, label, unit, higherIsBetter, values: [...], best: idx|null }
  // values entries are numbers or null (missing). best is the index of
  // the winning column among non-null values, or null when no value
  // exists or the row is not ranked (text rows).
  var COMPARE_ROWS = [
    { key: "memory_gb", label: "内存 / 显存", unit: "GB", higherIsBetter: true },
    { key: "bandwidth_gb_s", label: "内存带宽", unit: "GB/s", higherIsBetter: true },
    { key: "fp16_tflops", label: "FP16 算力（稠密）", unit: "TFLOPS", higherIsBetter: true },
    { key: "bf16_tflops", label: "BF16 算力（稠密）", unit: "TFLOPS", higherIsBetter: true },
    { key: "fp8_tflops", label: "FP8 算力（稠密）", unit: "TFLOPS", higherIsBetter: true },
    { key: "int8_tops", label: "INT8 算力（稠密）", unit: "TOPS", higherIsBetter: true },
    { key: "tdp_w", label: "TDP", unit: "W", higherIsBetter: false },
    { key: "memory_type", label: "内存类型", unit: "", higherIsBetter: null },
    { key: "architecture", label: "架构", unit: "", higherIsBetter: null },
    { key: "process_nm", label: "制程", unit: "nm", higherIsBetter: null },
    { key: "launch", label: "发布", unit: "", higherIsBetter: null }
  ];

  function derivedRows(hw) {
    // Recomputable derived rows; null when an input is missing.
    // bandwidth_per_watt = bandwidth_gb_s / tdp_w (GB/s per W).
    // bf16_per_watt = bf16_tflops / tdp_w (TFLOPS per W).
    var rows = [];
    var bw = hw.map(function (h) {
      return (isNum(h.bandwidth_gb_s) && isNum(h.tdp_w) && h.tdp_w > 0)
        ? h.bandwidth_gb_s / h.tdp_w : null;
    });
    rows.push({ key: "bandwidth_per_watt", label: "带宽 / TDP",
      unit: "GB/s/W", higherIsBetter: true, values: bw, derived: "bandwidth_gb_s / tdp_w" });
    var bp = hw.map(function (h) {
      return (isNum(h.bf16_tflops) && isNum(h.tdp_w) && h.tdp_w > 0)
        ? h.bf16_tflops / h.tdp_w : null;
    });
    rows.push({ key: "bf16_per_watt", label: "BF16 算力 / TDP",
      unit: "TFLOPS/W", higherIsBetter: true, values: bp, derived: "bf16_tflops / tdp_w" });
    return rows;
  }

  function bestIndex(values, higherIsBetter) {
    if (higherIsBetter === null) return null;
    var best = null;
    for (var i = 0; i < values.length; i++) {
      if (!isNum(values[i])) continue;
      if (best === null) { best = i; continue; }
      if (higherIsBetter ? values[i] > values[best] : values[i] < values[best])
        best = i;
    }
    return best;
  }

  function compareHardware(data, ids) {
    data = needData(data);
    checkIds(ids, data.hardware, "hardware");
    var hw = ids.map(function (id) { return findById(data.hardware, id, "hardware"); });
    var rows = COMPARE_ROWS.map(function (def) {
      var values = hw.map(function (h) { return h[def.key] === undefined ? null : h[def.key]; });
      return { key: def.key, label: def.label, unit: def.unit,
        higherIsBetter: def.higherIsBetter, values: values,
        best: bestIndex(values, def.higherIsBetter) };
    });
    // Capacity and bandwidth are not comparable across distinct memory scopes.
    var mixedScope = new Set(hw.map(function(h){return h.memory_scope;})).size !== 1;
    if (mixedScope) rows.forEach(function(row){if (row.key === "memory_gb" || row.key === "bandwidth_gb_s") row.best = null;});
    var extra = derivedRows(hw);
    for (var i = 0; i < extra.length; i++)
      extra[i].best = mixedScope ? null : bestIndex(extra[i].values, extra[i].higherIsBetter);
    rows = rows.concat(extra);
    return {
      columns: hw.map(function (h) {
        return { id: h.id, vendor: h.vendor, product: h.product,
          category: h.category, memory_scope: h.memory_scope,
          sources: h.sources || [] };
      }),
      rows: rows,
      missing_note: "— 表示原始数据无此值，不参与最高/最低比较；不以缺失值判断优劣。混合内存口径不评出容量、带宽或派生比值优胜；其余为标称数值比较，不代表实测排名。"
    };
  }

  /* ---------------- model / hardware fit ---------------- */

  var KV_DTYPES = { bf16: 2, fp16: 2, fp8: 1 };

  function kvBytesPerToken(model, kvDtype) {
    // Returns { per_token_bytes, basis } or { per_token_bytes: null, basis }.
    var bpe = KV_DTYPES[kvDtype];
    if (bpe === undefined) fail("unknown KV dtype '" + kvDtype + "'");
    if (isNum(model.kv_bytes_per_token_bf16)) {
      // Recorded BF16 cost already includes layers; scale by element width.
      return { per_token_bytes: model.kv_bytes_per_token_bf16 * bpe / 2,
        basis: "recorded kv_bytes_per_token_bf16 scaled by KV dtype" };
    }
    if (model.attention && isNum(model.layers) && isNum(model.num_kv_heads)
        && isNum(model.head_dim)) {
      var spec = { layers: model.layers, family: model.attention,
        qHeads: model.num_attention_heads || 0,
        kvHeads: model.num_kv_heads, headDim: model.head_dim,
        latentDim: 0, dtype: kvDtype, slidingWindow: 0 };
      return { per_token_bytes: C.kvBytesPerToken(spec),
        basis: "recomputed from architecture fields via capacity.kvBytesPerToken" };
    }
    return { per_token_bytes: null,
      basis: "unknown: no recorded KV cost and no architecture fields" };
  }

  function fitModel(data, modelId, hardwareId, opts) {
    data = needData(data);
    opts = opts || {};
    var model = findById(data.models, modelId, "model");
    var hw = findById(data.hardware, hardwareId, "hardware");
    var dtype = opts.dtype || "bf16";
    var kvDtype = opts.kvDtype || "bf16";
    var batch = opts.batch === undefined ? 1 : opts.batch;
    var seqLen = opts.seqLen === undefined ? 4096 : opts.seqLen;
    var slidingWindow = opts.slidingWindow === undefined ? 0 : opts.slidingWindow;
    var activations = opts.activationsBytes === undefined ? 0 : opts.activationsBytes;
    var reserve = opts.runtimeReservedBytes === undefined ? 2000000000 : opts.runtimeReservedBytes;
    var achievable = opts.achievableFraction === undefined ? 0.7 : opts.achievableFraction;
    if (!Number.isSafeInteger(batch) || batch <= 0)
      fail("batch must be a positive safe integer");
    if (!Number.isSafeInteger(seqLen) || seqLen <= 0)
      fail("seq_len must be a positive safe integer");
    if (!Number.isSafeInteger(slidingWindow) || slidingWindow < 0)
      fail("sliding_window must be a non-negative safe integer");
    if (!Number.isSafeInteger(activations) || activations < 0)
      fail("activations_bytes must be a non-negative safe integer");
    if (!Number.isSafeInteger(reserve) || reserve < 0)
      fail("runtime_reserved_bytes must be a non-negative safe integer");
    if (!isNum(achievable) || !(achievable > 0 && achievable <= 1))
      fail("achievable_fraction must be in (0, 1]");
    if (!isNum(model.params_total_b) || !(model.params_total_b > 0))
      fail("model '" + modelId + "' has no params_total_b");
    if (!isNum(hw.memory_gb) || !(hw.memory_gb > 0))
      fail("hardware '" + hardwareId + "' has no memory_gb");

    var warnings = [];
    var params = Math.round(model.params_total_b * 1e9);
    var w = C.weightBytes({ params: params, dtype: dtype,
      metadataFraction: 0, tiedEmbeddingParams: 0 });
    warnings.push("权重按 params_total_b x 1e9 估算（源数据保留 2 位小数）；精确值以权重文件头为准。");

    var kv = kvBytesPerToken(model, kvDtype);
    var effSeq = slidingWindow ? Math.min(seqLen, slidingWindow) : seqLen;
    var kvTotal = null, perSeqKv = null, maxBatch = null;
    if (kv.per_token_bytes !== null) {
      perSeqKv = effSeq * kv.per_token_bytes;
      kvTotal = batch * perSeqKv;
    } else {
      warnings.push("KV Cache 未知：" + kv.basis + "；总足迹与最大 batch 无法计算。");
    }

    var usableBytes = Math.round(hw.memory_gb * 1e9);
    var shared = hw.memory_scope !== "dedicated-per-accelerator";
    if (slidingWindow) warnings.push("滑窗为用户假设：只有实际模型所有相关层与运行时支持该缓存上限时才适用；不据此确认适配。");
    warnings.push("容量为标称预算，未确认可用内存、量化元数据或算子兼容性。");
    if (shared)
      warnings.push("共享内存硬件：整机内存与 CPU/系统共享，不能把全部 "
        + hw.memory_gb + " GB 当作 GPU 可用显存；以下比较仅以上限为参照，不构成部署结论。");
    var total = null;
    if (kvTotal !== null) total = w.bytes + kvTotal + activations + reserve;
    if (perSeqKv !== null && perSeqKv > 0)
      maxBatch = Math.floor(Math.max(usableBytes - w.bytes - activations - reserve, 0) / perSeqKv);

    var verdict, reason;
    if (total === null) {
      verdict = "UNKNOWN";
      reason = "KV Cache 未知，无法判定总足迹；权重部分见下。";
    } else if (shared) {
      verdict = "UNKNOWN";
      reason = "共享内存硬件：总足迹与整机内存上限比较仅供参考，可用 GPU 内存未知。";
    } else if (slidingWindow) {
      verdict = "UNKNOWN";
      reason = "用户指定滑窗，模型及运行时缓存行为未验证。";
    } else if (total <= usableBytes) {
      verdict = "FITS";
      reason = "权重 + KV + 激活 + 预留 <= 标称容量（" + usableBytes + " B）。";
    } else {
      verdict = "DOES_NOT_FIT";
      reason = "总足迹超出标称容量 " + (total - usableBytes) + " B。";
    }

    // Optional Roofline TPOT bound (selector formula). Only when the
    // hardware records a compute peak for the weight dtype.
    var tpot = null;
    var peak = null;
    if (dtype === "bf16") peak = isNum(hw.bf16_tflops) ? hw.bf16_tflops : null;
    else if (dtype === "fp16") peak = isNum(hw.fp16_tflops) ? hw.fp16_tflops : null;
    else if (dtype === "fp8")
      peak = isNum(hw.fp8_tflops) ? hw.fp8_tflops : null;
    if (model.architecture === "dense" && peak !== null && peak > 0 && isNum(hw.bandwidth_gb_s) && hw.bandwidth_gb_s > 0) {
      var flopsPerToken = 2 * params;
      var trafficPerToken = w.bytes / batch;
      var intensity = trafficPerToken > 0 ? flopsPerToken / trafficPerToken : 0;
      var bwTbps = hw.bandwidth_gb_s / 1000;
      var boundTokS = Math.min(peak, bwTbps * intensity) * 1e12 / flopsPerToken;
      var achTokS = Math.min(peak, bwTbps * achievable * intensity) * 1e12 / flopsPerToken;
      tpot = {
        peak_tflops_used: peak,
        bandwidth_tbps: bwTbps,
        arithmetic_intensity_flop_per_byte: Math.round(intensity * 10000) / 10000,
        bound_tok_per_s_peak: Math.round(boundTokS * 100) / 100,
        bound_tok_per_s_achievable: Math.round(achTokS * 100) / 100,
        tpot_bound_ms_peak: Math.round(1000 * batch / boundTokS * 100) / 100,
        tpot_bound_ms_achievable: Math.round(1000 * batch / achTokS * 100) / 100,
        achievable_fraction_assumed: achievable,
        note: "Dense 同步完整读权重情景：吞吐上界与时延下界，不是实测；可达比例为假设，KV 流量未计入。"
      };
    } else {
      warnings.push("TPOT 下界未给出：非 Dense 模型，或无对应精度算力峰值/带宽证据。");
    }

    return {
      model: { id: model.id, name: model.name, attention: model.attention,
        params_total_b: model.params_total_b, dtype: dtype },
      hardware: { id: hw.id, vendor: hw.vendor, product: hw.product,
        memory_gb: hw.memory_gb, memory_scope: hw.memory_scope,
        bandwidth_gb_s: hw.bandwidth_gb_s },
      inputs: { kv_dtype: kvDtype, batch: batch, seq_len: seqLen,
        seq_effective: effSeq, sliding_window: slidingWindow,
        activations_bytes: activations, runtime_reserved_bytes: reserve },
      weights: C.formatSizes(w.bytes),
      kv_cache: kvTotal === null ? null : C.formatSizes(kvTotal),
      kv_per_token_bytes: kv.per_token_bytes,
      kv_basis: kv.basis,
      activations: C.formatSizes(activations),
      runtime_reserved: C.formatSizes(reserve),
      total: total === null ? null : C.formatSizes(total),
      usable_bytes: usableBytes,
      headroom_bytes: total === null ? null : usableBytes - total,
      max_batch_at_this_memory: maxBatch,
      verdict: verdict,
      reason: reason,
      tpot_bound: tpot,
      warnings: warnings
    };
  }

  function listHardware(data) {
    data = needData(data);
    return data.hardware.map(function (h) {
      return { id: h.id, vendor: h.vendor, product: h.product,
        category: h.category, memory_gb: h.memory_gb,
        bandwidth_gb_s: h.bandwidth_gb_s, memory_scope: h.memory_scope };
    });
  }

  function listModels(data) {
    data = needData(data);
    return data.models.map(function (m) {
      return { id: m.id, name: m.name, family: m.family,
        architecture: m.architecture, attention: m.attention,
        params_total_b: m.params_total_b,
        kv_known: isNum(m.kv_bytes_per_token_bf16) ||
          (isNum(m.layers) && isNum(m.num_kv_heads) && isNum(m.head_dim)) };
    });
  }

  return {
    compareHardware: compareHardware,
    fitModel: fitModel,
    listHardware: listHardware,
    listModels: listModels,
    kvBytesPerToken: kvBytesPerToken
  };
});
