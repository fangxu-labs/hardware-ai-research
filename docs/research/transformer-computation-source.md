# RES-0015 Transformer计算过程与源码分析

状态：M3 候审教材，未独立审核、未实测。所有数字要么由本仓库计算器算出（命令见“工程案例”），要么引自下列原始资料；未引用的数字一律不写。

原始资料：

- Vaswani 等，《Attention Is All You Need》，arXiv:1706.03762v7（2017-06-12 提交，2023-08-02 最后修订；摘要页 2026-12-08 阅读）：只用注意力机制、不用循环与卷积的 Transformer；WMT 2014 英德翻译 28.4 BLEU、英法翻译 41.8 BLEU，训练 3.5 天、8 块 GPU；基础模型 d_model=512、h=8、编码器与解码器各 6 层（论文 §3，见 arXiv PDF 正文）。
- ggml-org，《llama.cpp》发布版 v0.9.0（github.com/ggml-org/llama.cpp，发布页、v0.9.0 版 `src/` 文件树、`src/llama-graph.cpp`、`src/llama-kv-cache.h` 均 2026-12-08 实际打开阅读）：C/C++ 推理实现，基于 ggml 库；v0.9.0 引入 OCP FP8 E4M3 量化类型与 `flash_attn_ext_rows` 算子，ggml 升级至 v0.29.0。

## 学习目标

能从输入 token 走到输出 logits，写出每一步的计算与张量形状变化；能算出一次前向的 FLOPs、权重流量与 KV 体积，并说出 prefill 与 decode 各自的瓶颈；能在 llama.cpp v0.9.0 源码中找到注意力掩码、KV 缓存与图输入对应的真实文件与函数名。前置：RES-0001（Roofline）、RES-0003（注意力与 KV）、RES-0010（prefill/decode 与批处理）。

## 底层原理

Transformer 把一个 token 序列变成下一个 token 的概率分布，核心只有三类操作：线性投影（矩阵乘法）、注意力（带掩码的加权求和）与逐位置前馈网络（FFN）。解码器模型（如当今绝大多数大模型）只用解码器栈：输入 token 先查表得到词嵌入、加上位置信息，然后逐层通过“掩码自注意力 → 残差相加与归一化 → FFN → 残差相加与归一化”，最后经输出头（LM head）映射到词表、softmax 后采样出下一个 token；新 token 再拼回输入，重复这个过程，这就是自回归解码。

- **缩放点积注意力**：对每个位置，输入向量分别投影为查询 Q、键 K、值 V；注意力权重是 Q 与全部历史 K 的点积、除以缩放因子后经 softmax 归一化，再对 V 加权求和。缩放因子防止点积随维度增大而把 softmax 推入梯度消失区。掩码（causal mask）保证位置 i 只能看到位置 ≤ i 的历史，这是自回归成立的前提。
- **多头注意力**：把 Q、K、V 切成 h 个头并行做注意力，再拼接、投影回模型维度。原论文基础模型 h=8、d_model=512，每头维度 d_k=64。现代模型把 KV 头数减少（GQA）或压缩潜向量（MLA）以省 KV，机制见前置 RES-0003；注意力公式本身不变。
- **FFN 与残差**：每层注意力之后是一个逐位置的两层前馈网络（先升维、激活、再降维），前后各有残差连接与层归一化。残差让梯度能直通深层网络，是堆几十层的前提。推理时每层权重只读一次、每 token 只算一次，是解码带宽瓶颈的来源。
- **KV 缓存**：decode 每步只算一个新 token，但注意力要读全部历史的 K、V；把历史 K、V 存下来（KV 缓存）避免重算，是推理的标配。代价是 KV 体积随 batch 与序列长度线性增长，见前置 RES-0003 与本篇案例二。

## 可验证公式

- 注意力（论文 §3.2.1）：Attention(Q, K, V) = softmax(QK^T / √d_k)V；多头：MultiHead(Q, K, V) = Concat(head_1, …, head_h)W^O，其中 head_i = Attention(QW_i^Q, KW_i^K, VW_i^V)。
- 自注意力复杂度（每层、序列长 n、模型维度 d）：时间与显存均为 O(n^2·d) 量级——n 个查询各看 n 个键；这是长上下文首先撞上的墙，KV 缓存把它从“每步重算”降为“每步只读”。
- 推理 FLOPs（Kaplan/Chinchilla 口径，见前置 RES-0010 与本仓库 `tools/selector.py` 的 `2 × 参数数`）：每 token 约 2 × 参数量；训练约 6 × 参数量/token（前向约 2×、反向约 4×）。
- 权重体积（本仓库口径）：W = P × b × (1+m)，P 为参数数，b 为每参数字节数，m 为量化元数据占比（本篇 m=0）；GB = 10^9 字节，GiB = 2^30 字节，永不混用。
- 解码时延带宽下界（前置 RES-0002 口径，batch=1、只计权重流量）：TPOT ≥ W / B，B 为内存带宽；KV 流量与算子开销只会让真实 TPOT 更大，下界不是实测值。
- KV 体积（前置 RES-0003 口径）：MHA/GQA 每 token 每层元素数 = 2 × kv_heads × head_dim；KV 总字节 = 层数 × 每 token 每层元素数 × 每元素字节数 × batch × 序列长度。

## 工程案例

### 案例一：7B 模型一次前向的账（由本仓库计算器与选择器算出）

```bash
python3 tools/capacity.py weights --params 7000000000 --dtype bf16
# {"bytes": 14000000000, "GB": 14.0, "GiB": 13.0385, ...}
python3 tools/capacity.py kv --layers 28 --family gqa --kv-heads 4 --q-heads 28 --head-dim 128 --dtype bf16 --batch 1 --seq-len 4096
# {"bytes": 234881024, "GB": 0.2349, "per_token_bytes": 57344, ...}
```

7B BF16 权重 14.0 GB；每 token 前向 FLOPs ≈ 2 × 7×10^9 = 14 GFLOP，训练则约 42 GFLOP/token。Qwen2.5-7B 式 GQA（28 层、4 个 KV 头，配置见前置 RES-0008）batch=1、序列 4096 时 KV 为 0.2349 GB，每 token 57,344 字节。prefill 输入 4096 token 时算术强度约 4096 FLOP/字节（计算瓶颈），decode 每 token 约 1 FLOP/字节（带宽瓶颈），推导见前置 RES-0010 案例一。

### 案例二：选择器实测——7B 在 A100 上的解码下界（本仓库选择器，非硬件实测）

```python
import sys; sys.path.insert(0, 'tools')
from capacity import WeightSpec, KVSpec
from selector import GPUCandidate, Workload, evaluate
a100 = GPUCandidate(name='A100 80GB (HW-0001)', peak_tflops=312, bandwidth_tbps=2.039,
    vram_bytes=80000000000, price_per_hour_usd=0.0)
w = Workload(weight=WeightSpec(params=7000000000, dtype='bf16'),
    kv=KVSpec(layers=28, family='gqa', q_heads=28, kv_heads=4, head_dim=128, dtype='bf16'),
    batch=1, seq_len=4096, slo_tpot_ms=10.0)
evaluate(a100, w)
# {'verdict': 'SURVIVOR', 'tpot_bound_ms_peak': 6.87, 'tpot_bound_ms_achievable': 9.81,
#  'arithmetic_intensity_flop_per_byte': 1.0, 'total_footprint_bytes': 14234881024,
#  'max_batch_at_this_vram': 280, 'bottleneck': 'bandwidth', ...}
```

A100 参数取自本仓库硬件库 HW-0001（BF16 312 TFLOPS、带宽 2039 GB/s、80 GB，价格传 0 故不引用成本输出）。batch=1 时 verdict 为 SURVIVOR，TPOT 下界峰值带宽 6.87 ms、可达带宽（0.7 倍）9.81 ms，对 SLO 10 ms；batch=16 时同样 SURVIVOR、TPOT 下界不变（6.87/9.81 ms），KV 增至 3.7581 GB，总足迹 17,758,096,384 字节。手算复核：14×10^9 ÷ 2.039×10^12 = 6.87 ms，与选择器峰值下界一致。注意：选择器只支持 Dense 同步解码，MoE 会抛错（见前置 RES-0008）。

### 案例三：llama.cpp v0.9.0 源码对照（本轮实际打开的文件，行数以打开时为准）

| 推理环节 | v0.9.0 中的真实位置 | 本轮读到的内容 |
|---|---|---|
| 建图与注意力掩码输入 | `src/llama-graph.cpp`（1,423 行） | `build_attn_inp_kq_mask()` 生成 KQ 掩码张量；`build_attn_inp_attn_mask()` 生成 `llm_attn_mask`；`llm_graph_input_embd::set_input()` 把 ubatch 的 token/embedding 写入图输入张量 |
| KV 缓存结构 | `src/llama-kv-cache.h`（555 行） | `llama_kv_cache` 类：`slot_info` 记录每个 ubatch 应插入的 KV 单元位置；`find_slot()` / `prepare()` 找空位；`get_k()` / `get_v()` 取视图、`cpy_k()` / `cpy_v()` 存入当前 K/V；`state_write()` / `state_read()` 做状态保存与恢复 |
| 仓库结构 | v0.9.0 版 `src/` 文件树 | `src/models/`（分架构模型实现）、`src/llama-model.cpp`、`src/llama-context.cpp`、`src/llama-sampler.cpp`、`src/llama-quant.cpp`、`src/llama-vocab.cpp` 均存在；ggml 为独立子模块目录 |

对照结论：论文的“注意力 + KV”在代码里对应两类对象——建图时生成掩码与输入张量（`llama-graph.cpp`），运行时由 `llama_kv_cache` 管理 KV 单元的分配与读写；采样是独立模块（`llama-sampler.cpp`），与前向计算分离。

## 适用边界

- 本篇只讲 Dense 解码器 Transformer 的前向与解码；编码器-解码器交叉注意力只在原理中提及，未展开计算；MoE、混合注意力变体、投机解码不在本篇范围。
- 公式口径只在“每步完整读权重、无缓存重用”的简化模型下成立；真实引擎有算子融合、图缓存、KV 分页与连续批处理，TPOT 下界只是下界。
- llama.cpp 的对照只覆盖 v0.9.0 的三个打开位置；逐层建图（如各架构的注意力/FFN 张量组装在 `src/models/` 下）未在本轮打开，不得凭本篇推断其函数名。

## 考核

1. 写出缩放点积注意力公式，并说明 √d_k 的作用。答：Attention(Q, K, V) = softmax(QK^T / √d_k)V；缩放防止点积随维度增大把 softmax 推入梯度消失区。
2. 7B BF16 模型每 token 前向 FLOPs 是多少？训练呢？答：推理约 14 GFLOP/token（2 × 7B），训练约 42 GFLOP/token（6 × 7B）。
3. A100（2.039 TB/s）上 7B BF16、batch=1 的 TPOT 带宽下界是多少？选择器 verdict 是什么？答：14 GB ÷ 2.039 TB/s ≈ 6.87 ms；SLO 10 ms 下为 SURVIVOR（可达带宽下界 9.81 ms）。
4. 在 llama.cpp v0.9.0 中，KV 缓存的单元分配与 K/V 读写分别由哪个类的哪些方法负责？答：`llama_kv_cache` 类；`find_slot()` / `prepare()` 负责找空位，`get_k()` / `get_v()` 取视图、`cpy_k()` / `cpy_v()` 存入当前 K/V。

## 已知边界

- 本教材不包含任何硬件实测：全部时延是带宽下界或选择器上界，不是实测 TPOT；A100 的 312 TFLOPS / 2039 GB/s 取自本仓库硬件库 HW-0001，未在本轮重核厂商页面。
- 名义 7B 口径：本文权重数学用 params = 7,000,000,000（BF16 14.0 GB）；真实 Qwen2.5-7B 为 7,615,616,512 参数，BF16 权重实为 15.23 GB，高约 8.8%。KV 数学用真实配置（28 层、4 KV 头、128 维）。
- 原论文基础模型的 d_model=512、h=8、6 层取自论文 §3（arXiv PDF 正文经检索返回核对）；RoPE、SwiGLU、RMSNorm 等现代变体不在 2017 年原文中，本篇未展开。
- llama.cpp 逐层建图的具体函数（如各架构模型文件中的注意力/FFN 组装）未在本轮打开；`src/models/` 下的文件名除目录存在外未逐一核对，不得引用未读到的函数名。
- 采样算法（temperature、top-p 等）的具体实现未在本轮阅读 `src/llama-sampler.cpp` 正文，只确认了该文件存在。

资料索引：arXiv:1706.03762；llama.cpp v0.9.0（ggml-org/llama.cpp）；前置：RES-0001、RES-0002、RES-0003、RES-0008、RES-0010。
