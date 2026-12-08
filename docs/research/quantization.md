# RES-0002 模型量化：从 BF16 到 FP8 / INT4 / NF4

状态：M3 候审教材，未独立审核、未实测。所有数字要么由本仓库计算器算出（命令见“计算案例”），要么引自下列原始资料；未引用的数字一律不写。

原始资料：

- Micikevicius 等，《FP8 Formats for Deep Learning》，arXiv:2209.05433v2（2022-09-29）：FP8 两种编码 E4M3（1 符号 + 4 指数 + 3 尾数，最大 ±448，无无穷大，只有一个 NaN 模式）与 E5M2（1 + 5 + 2，最大 ±57344，遵循 IEEE 特殊值）；推荐 E4M3 用于权重与前向激活、E5M2 用于梯度；实验用**模拟 FP8**（simulated FP8），不是硬件实测。
- NVIDIA，《Using FP8 and FP4 with Transformer Engine》，Transformer Engine 2.21.0 文档（docs.nvidia.com/deeplearning/transformer-engine/examples/fp8_primer.html）：H100 引入 FP8，Blackwell 增加 NVFP4 与 MXFP8；FP8 需要逐张量缩放因子（delayed scaling，按历史 amax 推导），因为单个 FP8 的动态范围装不下整张量的全部数值。
- OCP 微缩放规范与 NVIDIA Blackwell MXFP8 论文，arXiv:2506.08027v1：MXFP8 按 32 个元素分块，每块一个 E8M0 缩放因子；Blackwell Tensor Core 的 MXFP8 相对 BF16 为 2 倍速率；论文用改进的舍入（round-to-infinity）使 8B 模型在 15T token 上预训练精度与 BF16 相当。
- Dettmers 等，《QLoRA: Efficient Finetuning of Quantized LLMs》，arXiv:2305.14314（2023-05-23）：NF4（4-bit NormalFloat，对正态分布权重信息论最优）、double quantization、paged optimizer；65B 模型在单块 48GB GPU 上微调，任务性能与全 16-bit 微调相当。

## 学习目标

理解量化改变的是**每参数字节数**，从而改变解码时的内存流量与容量；能算出任意精度下的权重体积与解码上界；能说出量化在什么情况下加快推理、在什么情况下不加快、以及精度风险来自哪里。前置：RES-0001（Roofline）、容量计算器文档。

## 原理

对本教材的 Dense、batch=1、每步从目标内存层完整读取权重的简化模型，假设每生成一个 token 读取一次完整权重。权重流量 = 权重字节数 W。带宽为 B 时，单序列解码时延下界 TPOT ≥ W / B（batch=1，忽略 KV 与开销）。量化把 b 从 2 字节（BF16）降到 1 字节（FP8）或 0.5 字节（INT4/NF4），W 同比缩小，TPOT 带宽下界同比下降——**前提是瓶颈在带宽**。如果瓶颈在计算（prefill 阶段或 batch 很大时），决定速度的是低精度算力（Tensor Core 的 FP8/FP4 吞吐），不是体积；如果硬件没有原生低精度算力，反量化开销可能把收益吃掉。

精度风险的来源：FP8 的可表示范围窄（E4M3 最大 448），必须用缩放因子把张量数值搬进可表示区间；离群值（outlier）集中的层、归一化与 softmax、累加器对低精度敏感，通常保留高精度。NF4 是为**权重分布近似正态**设计的 4-bit 格式，常用于低比特权重存储与微调，不等于推理加速格式。

## 计算案例（由本仓库计算器算出，非硬件实测）

命令（在仓库根目录，Python 3.12）：

```bash
python -c "
import sys; sys.path.insert(0, 'tools')
from capacity import *
for p, d in [(7e9, 'bf16'), (7e9, 'fp8'), (7e9, 'int4'), (70e9, 'bf16'), (70e9, 'fp8'), (70e9, 'int4')]:
    print(p, d, weight_bytes(WeightSpec(params=int(p), dtype=d))['bytes'] / 1e9, 'GB')"
```

结果：

| 模型 | BF16 | FP8 | INT4/NF4（4 bit） |
|---|---|---|---|
| 7B | 14.0 GB | 7.0 GB | 3.5 GB |
| 70B | 140.0 GB | 70.0 GB | 35.0 GB |

同一张卡（带宽 2 TB/s，batch=1，只计权重流量）上的解码 TPOT 带宽下界：7B BF16 为 7.0 ms/token，FP8 为 3.5 ms/token，INT4 为 1.75 ms/token；70B BF16 为 70 ms/token，FP8 为 35 ms/token。**这是给定假设下的时延下界，不是实测**：真实 TPOT 还要加 KV 流量、算子与调度开销，且可达带宽低于峰值。

反例（对应 `docs/research/counterexample-decode.md` 的修正）：70B FP8 权重 70 GB 不是 35 GB——35 GB 是 INT4 的数；把 FP8 当 INT4 算会把容量低估一半，结论随之翻转。

## 工程价值

- 选型时先问瓶颈：单用户稠密模型解码常受带宽限制，仍需核验算子和模型，量化直接换速度；高并发 prefill 占主导时，先看低精度算力与 kernel 支持。
- 容量账：70B 模型在 80 GB 卡上，BF16 连权重都装不下（140 GB），FP8 权重 70 GB 装得下但要留 KV 与预留，INT4 才留出长上下文空间——这是量化在选型器里的唯一作用：改变 W。
- 部署检查单：缩放策略（per-tensor / per-block / MXFP8）、敏感层是否保留高精度、精度回归测试（不是只看困惑度，要看任务指标）、反量化是否在热路径上。

## 考核

1. 70B 模型 FP8 权重多少 GB？INT4 呢？答：70 GB；35 GB。
2. E4M3 与 E5M2 各用在什么地方？最大可表示值各是多少？答：E4M3 用于权重与前向激活，最大 ±448；E5M2 用于梯度，最大 ±57344。
3. 为什么量化有时不加快推理？答：瓶颈在计算而非带宽时，体积缩小不改变算力需求；无原生低精度算力时反量化开销抵消收益。
4. NF4 是推理加速格式吗？答：NF4 本身不保证推理加速；QLoRA 使用它作为低比特权重存储格式，用于把大模型微调塞进小显存。

## 已知边界

本教材不包含任何硬件实测：FP8 论文的实验是模拟 FP8；MXFP8 的 2 倍速是 Tensor Core 相对速率，不是端到端推理加速比；NF4 的“性能相当”指微调任务性能，不是推理速度。DGX Spark FP4 测试需独立冻结模型格式和引擎；EXP-001 首轮仅建立单序列基线。

资料索引：SRC-0022、SRC-0023、SRC-0024。MXFP8 引文原为 v1，本轮索引更新至 v2；具体实验数字仍待对照对应版本原表。Transformer Engine 版本与 OCP 规范条款仍待逐项核验。
