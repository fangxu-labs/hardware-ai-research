# RES-0019 主流推理引擎架构

状态：M3 候审教材，未独立审核、未实测。所有数字要么由本仓库计算器与选择器算出（命令见“工程案例”），要么引自下列原始资料；未引用的数字一律不写。本篇不写任何引擎之间的性能对比数字。

## 原始资料

- Kwon 等，《Efficient Memory Management for Large Language Model Serving with PagedAttention》，arXiv:2309.06180（2023-09-12；摘要 2026-12-08 阅读）：PagedAttention 把 KV 缓存按操作系统分页思想切块；在其上构建的 vLLM 实现 KV 缓存内存“近零浪费”与请求内/请求间的灵活共享。
- Zheng 等，《Efficiently Programming Large Language Models using SGLang》，arXiv:2312.07104v1（2023-12-12；最新 v2 2024-06-06；摘要 2026-12-08 阅读）：SGLang 是内嵌于 Python 的结构化生成语言，带解释器、编译器与高性能运行时；RadixAttention 用基数树维护全部请求的 KV 缓存 LRU，实现跨多次生成调用的自动复用。
- NVIDIA，《Welcome to TensorRT LLM's Documentation! — TensorRT LLM》，nvidia.github.io/TensorRT-LLM/（文档站 latest，2026-12-08 阅读；站内同时可见 0.21.0 与 1.1.0 版本页，本篇未固定某一版本）：LLM API、trtllm-serve 在线服务、离线推理、Paged Attention 与 In-flight Batching、Chunked Prefill、Disaggregated Serving、Wide-EP、量化与投机解码。
- ggml-org，《llama.cpp README》，github.com/ggml-org/llama.cpp（master，2026-12-08 阅读）：目标是在广泛硬件上以最小配置实现 LLM（含多模态）推理；基于 ggml 库；提供 `llama cli` 与 `llama serve`（OpenAI 兼容 API 服务），可经 llama.app、Docker、预编译包或源码构建安装。

## 学习目标

能说出 vLLM、TensorRT-LLM、llama.cpp、SGLang 各自的核心机制（分页 KV、编译引擎、GGUF 本地推理、基数树前缀复用）；能按部署形态（在线服务、离线批处理、单机边缘、多轮调用）把四个引擎分到各自的位置；能用本仓库计算器算出一个引擎实例的容量账与时延下界；能说出为什么四个引擎之间没有可直接引用的性能对比数字。前置：RES-0003（注意力与 KV）、RES-0010（Prefill、Decode 与连续批处理）。

## 底层原理

四个引擎解决的是同一推理过程里的不同瓶颈，架构差异来自各自的优化目标：

- **vLLM**：核心是内存管理。传统服务给每个请求预分配连续的最大长度空间，碎片与预留浪费严重，限制 batch 大小。PagedAttention 把 KV 按固定大小的块分配、按需增长，块可以在请求间共享（如共享前缀只存一份），从而把浪费降到接近零，换回更大的 batch。调度上用连续批处理：每生成一个 token 就是一次调度机会，完成的请求立即离场、新请求立即入场。分工要分清：连续批处理解决调度问题，PagedAttention 解决内存问题，两者叠加才有效（前置：RES-0010）。
- **TensorRT-LLM**：核心是编译。用户用 Python API 定义 LLM，框架把它编译成 TensorRT 引擎（包含针对 NVIDIA GPU 的优化），再由 Python 或 C++ 运行时执行。编译期的优化包括量化模式、注意力后端选择、KV 缓存管理与并行策略。服务形态分两条：`trtllm-serve` 提供在线服务，LLM API 提供离线推理。调度上用 In-flight Batching（进行中批处理，即连续批处理在该框架的名字）与 Chunked Prefill（分块 prefill，避免长 prompt 阻塞正在生成的请求）；部署上支持 Disaggregated Serving（prefill 与 decode 分离到不同实例）与 Wide-EP（MoE 专家并行）。
- **llama.cpp**：核心是可移植的本地推理。纯 C/C++ 实现、基于 ggml 库，不依赖重型框架，目标是在广泛硬件上以最小配置跑起来。模型以 GGUF 格式文件加载，`llama cli` 做命令行推理，`llama serve` 提供 OpenAI 兼容的 HTTP 服务。它的位置是单机与边缘：没有 GPU 服务器也能跑、改动成本低；代价是没有面向大规模在线服务的调度器与分布式并行。
- **SGLang**：核心是多轮调用的结构复用。LLM 程序常由多次链式生成调用组成（如智能体、推理、RAG、多轮对话），传统引擎每次调用结束就丢弃 KV 缓存。RadixAttention 把全部请求的 KV 缓存维护在一棵基数树里做 LRU，相同前缀的调用自动命中已算好的 KV，不再重复做 prefill；前端语言提供生成与并行控制原语，运行时再配压缩有限状态机做结构化输出解码。它的收益集中在“多次调用共享前缀”的工作负载上；单次独立调用的收益有限。
- **共性**：四个引擎都不改变 KV 总量的增长公式（KV 字节数 = 每 token 字节数 × batch × 序列长度，见前置：RES-0010）；它们改变的是分配效率、复用率与调度粒度。容量账永远先算，引擎只能把预算花得更有效，不能把预算变大。

## 可验证公式

- **权重体积**：`W = P × b × (1+m)`，P 为参数数、b 为每参数字节数、m 为量化元数据占比。本仓库计算器口径；GB = 10⁹ 字节，GiB = 2³⁰ 字节，永不混用。
- **KV 体积**：每 token 字节数 × batch × 序列长度；GQA 下每 token 每层存 `2 × KV 头数 × 头维度` 个元素。计算器口径见前置：RES-0003。
- **分页浪费上界**：块大小为 B 个 token 时，单序列的浪费至多为 `B−1` 个 token 的 KV，即 `(B−1) × 每 token 字节数`；序列长度恰为块大小整数倍时浪费为零。定义式，由 PagedAttention 的按块分配机制直接得出。
- **解码时延下界**：batch=1 时 `TPOT ≥ 权重字节 ÷ 带宽`；batch 增大时总吞吐上界提高、单序列 TPOT 下界不变（权重每步只读一次，由 batch 分摊）。口径沿用前置：RES-0002、RES-0003、RES-0004；本仓库选择器只支持 Dense 同步解码。
- **Prefill 与 decode 的算术强度**：7B 模型、输入 4096 token 时，prefill 约 4096 FLOP/字节（计算瓶颈），decode 约 1 FLOP/字节（带宽瓶颈）。引自前置：RES-0010 案例一，不再重算。

## 工程案例

### 案例一：容量账——7B 模型在 80 GB 卡上的 KV 预算（由本仓库计算器算出）

```bash
python3 tools/capacity.py weights --params 7000000000 --dtype bf16
# {"bytes": 14000000000, "GB": 14.0, ...}
python3 tools/capacity.py kv --layers 28 --family gqa --kv-heads 4 --q-heads 28 --head-dim 128 --dtype bf16 --batch 16 --seq-len 4096
# {"bytes": 3758096384, "GB": 3.7581, "per_token_bytes": 57344, ...}
python3 tools/capacity.py maxbatch --layers 28 --family gqa --kv-heads 4 --q-heads 28 --head-dim 128 --dtype bf16 --seq-len 4096 --kv-budget-bytes 63000000000
# {"max_batch": 268, ...}
```

7B BF16 权重 14 GB；Qwen2.5-7B 式 GQA（每 token 57,344 字节），batch=16、序列 4096 时 KV 为 3.7581 GB；KV 预算 63 GB 时 maxbatch 为 268。引擎选型前先算这笔账：PagedAttention、RadixAttention 都不改变 KV 总量公式，只改变分配效率与复用率。

### 案例二：分页浪费的上界（由本仓库计算器算出）

```bash
python3 tools/capacity.py kv --layers 28 --family gqa --kv-heads 4 --q-heads 28 --head-dim 128 --dtype bf16 --batch 1 --seq-len 4097 --paging-block-tokens 16
# {"bytes": 235798528, "GB": 0.2358, "paging_waste_tokens_max": 15, ...}
```

块大小 16 token、序列 4097 时，KV 按 4112 个 token 当量分配（257 个块），共 0.2358 GB；其中浪费 15 个 token，即 `15 × 57,344 = 860,160 字节`。序列 4096 时块数恰为 256、浪费为零（案例一的 `--paging-block-tokens 16` 输出为 3.7719 GB，含每序列 15 个 token 的最坏情况预留，见计算器口径）。分页把“按最大长度预留整段”的浪费收敛到“最后一个块没填满”，这是 PagedAttention“近零浪费”的定量含义。

### 案例三：选择器实测——7B 模型在两块卡上的时延下界（由本仓库选择器算出）

```python
import sys; sys.path.insert(0, 'tools')
from capacity import WeightSpec, KVSpec
from selector import GPUCandidate, Workload, select
w = WeightSpec(params=7_000_000_000, dtype='bf16')
kv = KVSpec(layers=28, family='gqa', kv_heads=4, q_heads=28, head_dim=128, dtype='bf16')
wl = Workload(weight=w, kv=kv, batch=16, seq_len=4096, slo_tpot_ms=50.0,
              daily_tokens=10_000_000, activations_bytes=3_000_000_000, runtime_reserved_bytes=0)
h100 = GPUCandidate(name='H100 SXM', peak_tflops=989, bandwidth_tbps=3.35,
                    vram_bytes=80_000_000_000, price_per_hour_usd=2.00, achievable_fraction=0.7)
a100 = GPUCandidate(name='A100 80GB', peak_tflops=312, bandwidth_tbps=2.039,
                    vram_bytes=80_000_000_000, price_per_hour_usd=2.00, achievable_fraction=0.7)
select([h100, a100], wl)
# H100 SXM: SURVIVOR, tpot_bound_ms_peak 4.18, achievable 5.97, bottleneck bandwidth
# A100 80GB: SURVIVOR, tpot_bound_ms_peak 6.87, achievable 9.81, bottleneck bandwidth
# cost_per_million_tokens_usd_scenario: H100 0.2073, A100 0.3406（单价 2.00 美元/小时为情景假设输入）
```

两块卡都通过 50 ms SLO；时延下界由带宽决定（14 GB ÷ 3.35 TB/s = 4.18 ms，14 GB ÷ 2.039 TB/s = 6.87 ms，与选择器输出一致）。单价 2.00 美元/小时是情景假设输入，不是市场报价；成本数字只在该情景假设下成立，见 RES-0020。

### 案例四：四引擎对照（只写原始资料确认的架构事实，不写性能对比数字）

| 维度 | vLLM | TensorRT-LLM | llama.cpp | SGLang |
|---|---|---|---|---|
| 核心机制 | PagedAttention 分页 KV | 编译成 TensorRT 引擎 | C/C++ + ggml，GGUF 本地推理 | RadixAttention 基数树前缀复用 |
| 主要语言 | Python 服务系统 | Python API + C++/Python 运行时 | C/C++ | Python 内嵌 DSL + 运行时 |
| 批量调度 | 连续批处理 | In-flight Batching + Chunked Prefill | 未在已读 README 中说明在线调度器 | 连续批处理（运行时调度） |
| 并行 | 张量并行（文档与论文提及） | 张量并行、Wide-EP | 多 GPU 用法见 README 文档区，未核对细节 | 分布式推理（论文提及） |
| 适用形态 | 在线服务 | 在线服务（trtllm-serve）与离线推理 | 单机、边缘、本地服务 | 多轮调用、智能体、结构化输出 |
| 硬件范围 | GPU 服务 | 仅 NVIDIA GPU | 广泛硬件（含 CPU 与 Apple Silicon） | GPU 服务 |

## 适用边界

- vLLM 适用于 GPU 在线服务；KV 分页不减少 KV 总量，长上下文仍先算容量账。
- TensorRT-LLM 适用于 NVIDIA GPU 且愿意接受编译步骤的部署；换模型或改量化要重新编译引擎，迭代成本高于即开即用的引擎。
- llama.cpp 适用于单机、边缘与离线场景；大规模在线服务、高并发调度与多卡并行不是它的设计目标。
- SGLang 的复用收益取决于工作负载里共享前缀的占比；全部请求前缀都不相同，基数树的命中率就没有收益。
- 四个引擎的论文与文档给出的加速数字基线、硬件与工作负载各不相同，本篇一律不写、不排序；选型要以自己的工作负载实测为准。
- 本仓库选择器只支持 Dense 同步解码；MoE 模型不能直接用选择器评估，见前置：RES-0008。

## 考核

1. PagedAttention 解决的是什么问题？它改变 KV 总量公式吗？答：解决 KV 内存分配的碎片与预留浪费；不改变总量公式，只提高分配效率。
2. 7B BF16、batch=16、序列 4096 时 KV 是多少？KV 预算 63 GB 时 maxbatch 是多少？答：3.7581 GB；268。
3. 块大小 16、序列 4097 时单序列最多浪费多少 KV？答：15 个 token，即 860,160 字节。
4. 哪个引擎的收益最依赖“多次调用共享前缀”？为什么？答：SGLang；RadixAttention 的复用建立在前缀相同的前提上，前缀全不相同就没有命中收益。

## 已知边界

本教材不包含任何硬件实测：全部时延是带宽下界或选择器上界，不是实测 TPOT。名义 7B 口径：本文权重数学用 params = 7,000,000,000（BF16 14.0 GB）；真实 Qwen2.5-7B 为 7,615,616,512 参数，BF16 权重实为 15.23 GB，高约 8.8%。KV 数学用真实配置（28 层、4 KV 头、128 维）。各引擎论文与文档报告的加速比本篇有意不写：基线、硬件与工作负载没有共同口径，无法直接比较。vLLM 与 SGLang 的当前版本号未在本轮固定（只读论文摘要）；TensorRT-LLM 文档站为 latest，未固定 0.21.0 或 1.1.0 某一版本。llama.cpp 的整数量化位宽列表未在本轮重读 README 全文核对，文中未列。TensorRT-LLM 的 Disaggregated Serving 与 Wide-EP 只在文档目录层确认存在，未读其用法页细节。投机解码、Chunked Prefill 的具体调度参数不在本篇范围内。
