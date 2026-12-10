# RES-0010 Prefill、Decode 与连续批处理机制

状态：M3 候审教材，未独立审核、未实测。所有数字要么由本仓库计算器算出（命令见“计算案例”），要么引自下列原始资料；未引用的数字一律不写。

原始资料：

- Kwon 等，《Efficient Memory Management for Large Language Model Serving with PagedAttention》，arXiv:2309.06180（2023-09-12，摘要 2026-12-08 阅读）：KV 缓存巨大且随请求动态伸缩，管理不当会因碎片与重复复制严重浪费，限制 batch 大小；PagedAttention 借鉴操作系统虚拟内存与分页思想；之上的 vLLM 实现 KV 缓存内存“近零浪费”与请求内/请求间的灵活共享；评估显示 vLLM 在相同延迟下相对 FasterTransformer 与 Orca 等系统吞吐提升 2–4 倍，序列越长、模型越大、解码算法越复杂，提升越明显。
- Yu 等，《Orca: A Distributed Serving System for Transformer-Based Generative Models》，OSDI '22（usenix.org/conference/osdi22/presentation/yu，摘要 2026-12-08 阅读）：Transformer 生成是自回归的，每次迭代只产生一个 token；已有系统不能中途改 batch，先完成的请求不能提前返回、新请求必须等整批跑完；Orca 提出 iteration-level scheduling（以迭代为粒度调度，每次只执行模型的一次迭代）与 selective batching（只对选定的算子做 batching）；在 GPT-3 175B 上，相同延迟下吞吐相对 NVIDIA FasterTransformer 提升 36.9 倍。
- Vaswani 等，《Attention Is All You Need》，arXiv:1706.03762（SRC-0011）：Transformer 原始论文，自回归解码的机制来源。
- Qwen，Qwen2.5-7B-Instruct config.json（SRC-0029）：28 层、28 个 Q 头、4 个 KV 头、隐藏维度 3584、最大上下文 32768。

## 学习目标

能区分 prefill 与 decode 在算术强度、瓶颈、时延构成上的不同；能算出 KV 随 batch 与序列长度的增长，并说出它如何反过来限制 batch；能解释静态 batching 的浪费来源与连续批处理的改进点；能说出 PagedAttention 解决的是内存管理问题、不是算力问题。前置：RES-0001（Roofline）、RES-0003（注意力与 KV）、RES-0008（Dense 与 MoE）。

## 原理

一次 LLM 推理分两个阶段，瓶颈完全不同：

- **Prefill**：处理输入 prompt，一次性算出全部输入 token 的 KV。输入 token 数大（如 4096），权重只读一次、算量大，算术强度高，瓶颈在计算（矩阵单元算力）。首 token 时延（TTFT）主要由 prefill 决定。
- **Decode**：自回归逐 token 生成，每步读一次全部权重、只算一个新 token，算术强度低到接近 1 FLOP/字节（案例一），瓶颈在内存带宽。每 token 时延（TPOT）主要由权重流量决定。KV 每步追加一个 token，只读不重算——这就是 KV 缓存存在的理由，也是它膨胀的根源。

静态 batching 把多个请求绑成一批跑完：问题有二。第一，**长度对齐浪费**：批内请求长度不同，短的要 padding 到最长的长度，白算无效位置（案例三）。第二，**不能中途换批**：Orca 摘要指出，先完成的请求不能提前返回，新到的请求必须等整批跑完——请求到达时间与生成长度都不一致时，GPU 大量时间在等最慢的那个请求。

连续批处理（continuous batching）的改法是把调度粒度从“请求”降到“迭代”：每生成一个 token 就是一次调度机会，完成的请求立即离场、新请求立即入场，batch 大小动态变化。Orca 把这叫 iteration-level scheduling，并配上 selective batching——不是所有算子都适合一起 batch（如注意力部分的形状随序列长度变化），只对选定的算子集合做 batching。vLLM 在此基础上解决另一个瓶颈：KV 内存管理。传统做法给每个请求预分配连续的最大长度空间，碎片与预留造成浪费；PagedAttention 把 KV 按固定大小的块（block）分配、按需增长，像操作系统的分页一样，块可以在请求间共享（如共享前缀只存一份），从而把“近零浪费”与更大的 batch 换回来。注意分工：连续批处理解决**调度**问题，PagedAttention 解决**内存**问题，两者叠加才有 2–4 倍的吞吐提升。

KV 的增长规律决定了 batch 的上限：KV 字节数 = 每 token 字节数 × batch × 序列长度。batch 翻倍、KV 翻倍；序列翻倍、KV 翻倍。显存装下权重后剩多少，就决定了 batch 能开多大——案例二用计算器算出这个上限。PagedAttention 不改变 KV 总量公式，它改变的是分配效率：不浪费的空间才能用来装更多的 batch。

## 计算案例

### 案例一：prefill 与 decode 的算术强度（算术，FLOPs 模型引自 `tools/selector.py` 的 `2 × 参数数`，权重引自计算器）

以 7B 模型 BF16（权重 14 GB，计算器 `weights --params 7000000000 --dtype bf16` 结果）为例：

- Prefill，输入 4096 token：FLOPs ≈ 2 × 7×10⁹ × 4096 = 5.73×10¹³；权重读一次 14 GB；算术强度 ≈ 5.73×10¹³ ÷ 14×10⁹ ≈ 4096 FLOP/字节——计算瓶颈。
- Decode，batch=1，每 token：FLOPs ≈ 2 × 7×10⁹ = 1.4×10¹⁰；权重读一次 14 GB；算术强度 = 1.4×10¹⁰ ÷ 14×10⁹ = 1 FLOP/字节——带宽瓶颈。

同一模型、同一权重，两个阶段的算术强度差 4096 倍。选型时只看一个阶段的数字，另一个阶段必然算错。

### 案例二：KV 随 batch 与序列长度的增长（由本仓库计算器算出）

```bash
python3 tools/capacity.py kv --layers 28 --family gqa --kv-heads 4 --q-heads 28 --head-dim 128 --dtype bf16 --batch 1 --seq-len 4096
# {"bytes": 234881024, "GB": 0.2349, "per_token_bytes": 57344, ...}
python3 tools/capacity.py kv --layers 28 --family gqa --kv-heads 4 --q-heads 28 --head-dim 128 --dtype bf16 --batch 16 --seq-len 4096
# {"bytes": 3758096384, "GB": 3.7581, ...}
python3 tools/capacity.py maxbatch --layers 28 --family gqa --kv-heads 4 --q-heads 28 --head-dim 128 --dtype bf16 --seq-len 4096 --kv-budget-bytes 63000000000
# {"max_batch": 268, ...}
```

Qwen2.5-7B 式 GQA（每 token 57,344 字节），序列 4096 时：batch=1 KV 为 0.2349 GB；batch=16 为 3.7581 GB；若 KV 预算 63 GB（80 GB 卡减 7B FP8 权重 7 GB、减激活预留 3 GB、再减 7 GB 余量），maxbatch 为 268。预算、序列长度、每 token 字节数三者任一变化，maxbatch 都要重算——KV 不是固定开销，是 batch 与序列长度的函数。

### 案例三：静态 batching 的对齐浪费（示例算术，非论文数字）

4 个请求，输入长度分别为 100、200、400、800 token，静态 batching 要 padding 到 800：实际 token 100+200+400+800 = 1500，占用槽位 4×800 = 3200，有效利用率 1500 ÷ 3200 ≈ 46.9%。一半以上的 prefill 算力花在 padding 上。连续批处理不消除 padding（同批请求仍需对齐），但它让短请求提前离场、长请求不必等短请求，从而把浪费从“整批”缩小到“每次迭代的当前批”。

### 案例四：batch 增大提高总吞吐、不降低单序列 TPOT（由本仓库选择器算出，非硬件实测）

70B FP8 权重、80 层 GQA-8 KV（KV 按 BF16 计）、序列 4096、SLO 5 ms、H100 SXM 80 GB（选择器 S2，`tools/selector.py`；权重 70 GB，KV 每 token 2×80×8×128×2 = 327,680 字节）：batch=16 时总吞吐上界 765.71 token/s、TPOT 时延下界 20.90 ms，但足迹 = 70 + 21.47 = 91.47 GB > 80 GB，容量先失败，判定为 INFEASIBLE--capacity；batch=4 时总吞吐 191.43 token/s、TPOT 时延下界同样是 20.90 ms，足迹 = 70 + 5.37 = 75.37 GB 装得下，TPOT 20.90 ms > SLO 5 ms，判定为 INFEASIBLE--bound。batch 翻 4 倍，总吞吐翻 4 倍，单序列 TPOT 不变——因为权重每步只读一次，由 batch 分摊；TPOT 的瓶颈是权重流量除以 batch 再乘以 batch，约掉了。结论：在此简化模型中 batch 提高吞吐，不降低单序列时延；实际调度需实测；SLO 5 ms 在该配置下在该假设下无法达到，加 batch 救不了——batch=16 是容量先死，batch=4 是时延下界先死。

### 案例五：论文的加速比（引自摘要原文，含适用条件）

vLLM 相对 FasterTransformer 与 Orca，在相同延迟下吞吐提升 2–4 倍；Orca 相对 FasterTransformer，在 GPT-3 175B、相同延迟下吞吐提升 36.9 倍。两个数字的基线与硬件都不同（vLLM 的评估覆盖多个模型与解码算法，Orca 的是 GPT-3 175B 单点），不得直接相减或排序。它们共同说明的是：调度与内存管理在推理服务里是第一位的性能因素，不是添头。

## 工程价值

- 延迟预算分开记：TTFT 看 prefill（算力与输入长度），TPOT 看 decode（带宽与权重流量）；压 TTFT 与压 TPOT 是两套优化。
- batch 决策看 KV 账：先算权重 + KV + 预留的容量，再算 TPOT 时延下界是否过 SLO；PagedAttention 类技术把分配效率还给你，但不改变 KV 总量的增长公式。
- 服务选型看调度器：静态 batching 的系统在请求长度方差大时浪费严重；连续批处理 + 分页 KV 是当前服务框架的默认组合，评估时要看调度粒度与 KV 块大小，不只看峰值吞吐。
- 论文加速比要对基线：2–4 倍与 36.9 倍的测试对象、硬件、延迟约束都不同，引用时必须带条件。

## 考核

1. Prefill 与 decode 的瓶颈分别是什么？算术强度各是多少（7B、输入 4096）？答：prefill 计算瓶颈，约 4096 FLOP/字节；decode 带宽瓶颈，约 1 FLOP/字节。
2. Qwen2.5-7B 式 GQA、序列 4096 时，batch=1 与 batch=16 的 KV 各是多少？答：0.2349 GB 与 3.7581 GB。
3. 静态 batching 有哪两个浪费来源？答：长度对齐 padding；不能中途换批，先完成的不能提前返回、新到的必须等整批跑完。
4. batch 从 4 增大到 16，总吞吐与单序列 TPOT 各如何变化（案例四）？答：总吞吐 191.43 → 765.71 token/s，翻 4 倍；TPOT 时延下界不变，仍是 20.90 ms。

## 已知边界

本教材不包含任何硬件实测：全部时延是带宽下界或选择器上界，不是实测 TPOT；vLLM 的 2–4 倍与 Orca 的 36.9 倍是论文在各自硬件与工作负载上的测量结果，不是本仓库的复现。PagedAttention 的块大小、共享前缀的实现细节未在本轮重读论文正文（arXiv PDF 本轮无法拉取），文中只写了摘要确认的机制与结论。Chunked prefill（分块 prefill）、prefill/decode 分离部署（disaggregated serving）、投机解码（speculative decoding）不在本篇范围内。FlashAttention 等 IO-aware 注意力实现见 SRC-0012，未在本篇展开。

资料索引：SRC-0011（Attention Is All You Need）、SRC-0012（FlashAttention）、SRC-0029（Qwen2.5-7B-Instruct config）。
