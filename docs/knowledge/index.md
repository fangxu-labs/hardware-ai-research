# 十二学科知识地图

| 编号 | 学科 | 范围 | 当前已索引资料入口 |
|---|---|---|---:|
| K01 | 数学与计算机基础 | 线性代数、概率、优化、算法、数字电路、编译 | 5 |
| K02 | 半导体与芯片 | 制程、EDA、封装、Chiplet、设计制造 | 11 |
| K03 | 处理器与计算架构 | CPU、GPU、NPU、TPU、FPGA、ASIC、ISA | 101 |
| K04 | 内存与存储 | DDR、HBM、GDDR、CXL、NVMe、分布式存储 | 16 |
| K05 | 网络与通信 | Ethernet、IB、RDMA、RoCE、DPU、光通信 | 14 |
| K06 | 服务器与数据中心 | 整机、BMC、液冷、供电、机柜、智算中心 | 13 |
| K07 | 系统软件与计算生态 | Linux、虚拟化、容器、CUDA、ROCm、CANN、算子 | 24 |
| K08 | AI 理论 | 机器学习、深度学习、Transformer、强化学习 | 6 |
| K09 | 全球模型与模型工程 | LLM、MoE、多模态、训练、量化、推理、评测 | 197 |
| K10 | AI 应用与平台 | RAG、Agent、MCP、平台、安全 | 5 |
| K11 | 性能研究与实验 | Roofline、Benchmark、调优、复现 | 10 |
| K12 | 产业与商业 | 厂商、产品、价格、供应链、采购、方案 | 31 |

来源数不是知识覆盖率，学科级基线不是细分知识点分母。


- [72项首期分层知识地图及能力目标](topics.md)

## 第一阶段：四层深度教材（2026-12-14）

新增26章，十二学科各2章，另补模型Tokenizer与推理调度2章。每章包含基础概念、进阶推导、工程算例及科研练习；候审不等于独立审核或学员掌握。

| ID | 学科 | 教材 | 原始来源 | 状态 |
|---|---|---|---|---|
| RES-0047 | K01 | [浮点误差、累加与稳定计算](../research/floating-point-error.md) | SRC-0002、SRC-0303 | 候审 |
| RES-0048 | K01 | [矩阵条件数、线性方程与梯度检查](../research/matrix-conditioning.md) | SRC-0002、SRC-0004 | 候审 |
| RES-0049 | K02 | [芯粒良率、成本与封装取舍](../research/chiplet-yield-economics.md) | SRC-0014、SRC-0414、SRC-0415 | 候审 |
| RES-0050 | K02 | [RTL时序收敛、CDC与验证覆盖](../research/timing-verification.md) | SRC-0001、SRC-0353 | 候审 |
| RES-0051 | K03 | [GPU执行资源、占用率与访存合并](../research/gpu-execution-occupancy.md) | SRC-0006、SRC-0033 | 候审 |
| RES-0052 | K03 | [CPU、GPU、TPU、FPGA与数据流执行](../research/heterogeneous-dataflow.md) | SRC-0015、SRC-0006、SRC-0035 | 候审 |
| RES-0053 | K04 | [DDR、HBM带宽、内存控制器与NUMA预算](../research/memory-channel-budget.md) | SRC-0033、SRC-0125、SRC-0416 | 候审 |
| RES-0054 | K04 | [存储写放大、耐久与容量故障域](../research/storage-amplification.md) | SRC-0009、SRC-0345、SRC-0357 | 候审 |
| RES-0055 | K05 | [集合通信、链路瓶颈与拓扑层次](../research/collective-topology.md) | SRC-0016、SRC-0361 | 候审 |
| RES-0056 | K05 | [拥塞、Incast与RDMA流量工程](../research/incast-queue-budget.md) | SRC-0342、SRC-0358、SRC-0378 | 候审 |
| RES-0057 | K06 | [机柜功率预算、冗余电源与冷却](../research/rack-power-redundancy.md) | SRC-0017、SRC-0307、SRC-0308 | 候审 |
| RES-0058 | K06 | [服务可用性、维护窗口与故障域](../research/availability-failure-domain.md) | SRC-0361、SRC-0357 | 候审 |
| RES-0059 | K07 | [张量布局、Stride及编译器数据移动](../research/tensor-layout-and-strides.md) | SRC-0006、SRC-0352 | 候审 |
| RES-0060 | K07 | [算子融合、内存流量与精度边界](../research/operator-fusion-budget.md) | SRC-0405、SRC-0006、SRC-0352 | 候审 |
| RES-0061 | K08 | [MHA、GQA、MQA与注意力形状推导](../research/attention-shape-derivation.md) | SRC-0011、SRC-0025、SRC-0026 | 候审 |
| RES-0062 | K08 | [交叉熵、困惑度、校准与泛化](../research/loss-and-generalization.md) | SRC-0004、SRC-0005 | 候审 |
| RES-0063 | K09 | [分组量化、尺度元数据与实际权重布局](../research/quantization-block-overhead.md) | SRC-0022、SRC-0024 | 候审 |
| RES-0064 | K09 | [MoE路由负载、专家并行与通信](../research/moe-routing-balance.md) | SRC-0004、SRC-0025 | 候审 |
| RES-0065 | K10 | [RAG检索排名、向量表征与重排评估](../research/retrieval-ranking-evaluation.md) | SRC-0304、SRC-0366 | 候审 |
| RES-0066 | K10 | [Agent状态机、工具边界与可恢复执行](../research/agent-state-contract.md) | SRC-0018、SRC-0305、SRC-0350 | 候审 |
| RES-0067 | K11 | [延迟分布、分位数与排队验收](../research/latency-distribution.md) | SRC-0008、SRC-0367 | 候审 |
| RES-0068 | K11 | [性能对照、混杂因素与配对实验](../research/experiment-confounders.md) | SRC-0008、SRC-0367、SRC-0021 | 候审 |
| RES-0069 | K12 | [算力报价规范化与单位经济性](../research/procurement-normalization.md) | SRC-0390、SRC-0311 | 候审 |
| RES-0070 | K12 | [供应链风险、替代路径与证据等级](../research/supply-chain-risk-evidence.md) | SRC-0414、SRC-0415、SRC-0416 | 候审 |
| RES-0071 | K09 | [Tokenizer、词表与模型版本冻结](../research/tokenizer-version-evidence.md) | SRC-0005、SRC-0004 | 候审 |
| RES-0072 | K09 | [vLLM、SGLang与llama.cpp调度研究](../research/serving-scheduler-tradeoffs.md) | SRC-0005、SRC-0030、SRC-0031、SRC-0405 | 候审 |
