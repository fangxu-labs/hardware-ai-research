# 72项分层知识点与缺口地图

这是首期固定教学范围，不代表全球知识穷尽。阅读已映射不等于内容已审查或学员掌握；未覆盖项标为缺口。每项有可检验的能力目标，状态以机器台账为准。

## K01 数学与计算机基础

| ID | 知识点 | 能力目标 | 阅读与状态 |
|---|---|---|---|
| K01-01 | 数值表示与单位 | 区分 GB/GiB、浮点有效位与舍入 | [候审阅读](../research/math-foundations.md) |
| K01-02 | 线性代数 | 推导矩阵形状与乘加次数 | [候审阅读](../research/math-foundations.md) |
| K01-03 | 概率与信息度量 | 计算交叉熵、KL及其适用边界 | [候审阅读](../research/math-foundations.md) |
| K01-04 | 优化 | 解释梯度、Adam状态及内存账 | [候审阅读](../research/math-foundations.md) |
| K01-05 | 算法与复杂度 | 比较时间、空间复杂度及数据结构 | [候审阅读](../research/algorithms-compiler.md) |
| K01-06 | 编译与数字逻辑 | 从语法、IR到机器指令及组合逻辑 | [候审阅读](../research/algorithms-compiler.md) |

## K02 半导体与芯片

| ID | 知识点 | 能力目标 | 阅读与状态 |
|---|---|---|---|
| K02-01 | 制程与晶体管 | 区分工艺命名与物理尺寸 | [候审阅读](../research/semiconductor-process-packaging.md) |
| K02-02 | 光刻与制造 | 解释工艺、良率与产能约束 | [候审阅读](../research/semiconductor-process-packaging.md) |
| K02-03 | 先进封装 | 识别封装带宽、散热与测试边界 | [候审阅读](../research/semiconductor-process-packaging.md) |
| K02-04 | Chiplet | 区分片间与片内互联 | [候审阅读](../research/semiconductor-process-packaging.md) |
| K02-05 | EDA与验证 | 理解 RTL、综合、时序与验证 | [候审阅读](../research/eda-chip-economics.md) |
| K02-06 | 设计制造经济性 | 区分裸片面积、良率、封装与成本 | [候审阅读](../research/eda-chip-economics.md) |

## K03 处理器与计算架构

| ID | 知识点 | 能力目标 | 阅读与状态 |
|---|---|---|---|
| K03-01 | ISA与微架构 | 区分指令集和实现 | [候审阅读](../research/cpu-instruction-sets.md) |
| K03-02 | 流水线与缓存 | 推导CPI、AMAT和Amdahl | [候审阅读](../research/computer-architecture.md) |
| K03-03 | GPU执行架构 | 解释线程、并行与访存约束 | [候审阅读](../research/gpu-microarchitecture.md) |
| K03-04 | NUMA与内存通道 | 计算通道带宽并识别远端访问 | [候审阅读](../research/cpu-numa.md) |
| K03-05 | 专用计算与历史演进 | 比较通用及专用计算契约 | [候审阅读](../research/computing-evolution.md) |
| K03-06 | FPGA/NPU编程 | 比较可编程逻辑、张量算子与编译 | [候审阅读](../research/programmable-accelerators.md) |

## K04 内存与存储

| ID | 知识点 | 能力目标 | 阅读与状态 |
|---|---|---|---|
| K04-01 | DRAM/HBM/GDDR/LPDDR | 区分容量、速率与带宽 | [候审阅读](../research/memory-technologies.md) |
| K04-02 | 统一内存 | 区分整机共享与专用内存 | [候审阅读](../research/unified-memory-inference.md) |
| K04-03 | NVMe与RAID | 计算理论容量及吞吐 | [候审阅读](../research/storage-systems.md) |
| K04-04 | I/O观测与持久化 | 计算区间IOPS、吞吐、平均时延 | [候审阅读](../research/storage-observability.md) |
| K04-05 | CXL内存池化 | 核对协议、设备类型与一致性域 | [候审阅读](../research/cxl-distributed-storage.md) |
| K04-06 | 分布式存储 | 区分副本、纠删码、一致性与故障域 | [候审阅读](../research/cxl-distributed-storage.md) |

## K05 网络与通信

| ID | 知识点 | 能力目标 | 阅读与状态 |
|---|---|---|---|
| K05-01 | PCIe/NVLink互联 | 核对单链路、聚合、方向及协议 | [候审阅读](../research/interconnects.md) |
| K05-02 | TCP/QUIC/RDMA | 解释协议层与传输速率 | [候审阅读](../research/network-transport.md) |
| K05-03 | 集合通信 | 计算ring流量与通信预算 | [候审阅读](../research/parallelism-communication.md) |
| K05-04 | 以太网拥塞与无损 | 区分PFC、ECN、拥塞与队列 | [候审阅读](../research/fabric-congestion-optics.md) |
| K05-05 | InfiniBand与DPU | 掌握适用拓扑与卸载能力 | [候审阅读](../research/fabric-congestion-optics.md) |
| K05-06 | 光通信与线缆 | 核对端口、模块、距离与兼容 | [候审阅读](../research/fabric-congestion-optics.md) |

## K06 服务器与数据中心

| ID | 知识点 | 能力目标 | 阅读与状态 |
|---|---|---|---|
| K06-01 | 整机与BMC | 区分主机、BMC与Redfish | [候审阅读](../research/servers-datacenters.md) |
| K06-02 | 机柜与电源 | 核算冗余及峰值供电 | [候审阅读](../research/servers-datacenters.md) |
| K06-03 | 设施能源 | 计算PUE和设施用电 | [候审阅读](../industry/index.md) |
| K06-04 | 冷板与浸没 | 识别介质、CDU、冷却与质保 | [候审阅读](../industry/index.md) |
| K06-05 | 机房网络与高可用 | 制定故障域、冗余与维护策略 | [候审阅读](../research/server-ha-bom.md) |
| K06-06 | 整机BOM兼容 | 核对CPU、DIMM、盘、卡、散热和电源 | [候审阅读](../research/server-ha-bom.md) |

## K07 系统软件与计算生态

| ID | 知识点 | 能力目标 | 阅读与状态 |
|---|---|---|---|
| K07-01 | 进程、虚拟内存 | 区分页表、TLB、调度与缺页 | [候审阅读](../research/operating-systems.md) |
| K07-02 | 容器资源隔离 | 读懂限额与OOM诊断 | [候审阅读](../research/container-resource-governance.md) |
| K07-03 | CUDA/ROCm/CANN | 识别运行时和算子生态 | [候审阅读](../research/compute-ecosystems.md) |
| K07-04 | 版本兼容证据 | 建立六层兼容矩阵 | [候审阅读](../research/software-compatibility.md) |
| K07-05 | 虚拟化与IOMMU | 区分虚拟机、直通及隔离边界 | [候审阅读](../research/virtualization-compiler-optimization.md) |
| K07-06 | 编译器与算子优化 | 理解图优化、融合及内核调度 | [候审阅读](../research/virtualization-compiler-optimization.md) |

## K08 AI 理论

| ID | 知识点 | 能力目标 | 阅读与状态 |
|---|---|---|---|
| K08-01 | 注意力及Transformer | 推导张量形状与注意力 | [候审阅读](../research/transformer-computation-source.md) |
| K08-02 | 训练目标及优化 | 解释交叉熵与数值稳定 | [候审阅读](../research/math-foundations.md) |
| K08-03 | 数据与计算最优 | 解释参数、数据与训练预算 | [候审阅读](../research/pretraining-distributed.md) |
| K08-04 | 生成与采样 | 区分temperature、top-k、top-p与停止条件 | [候审阅读](../research/generation-multimodal.md) |
| K08-05 | 多模态理论 | 解释视觉编码及跨模态对齐 | [候审阅读](../research/generation-multimodal.md) |
| K08-06 | 评估与泛化 | 设计留出集、重复实验及统计不确定性 | [候审阅读](../research/generation-multimodal.md) |

## K09 全球模型与模型工程

| ID | 知识点 | 能力目标 | 阅读与状态 |
|---|---|---|---|
| K09-01 | 权重与量化 | 计算权重、元数据与精度边界 | [候审阅读](../research/quantization.md) |
| K09-02 | 注意力缓存 | 推导GQA/MLA容量差异 | [候审阅读](../research/attention-kv.md) |
| K09-03 | 稀疏专家 | 区分驻留、激活与通信 | [候审阅读](../research/dense-vs-moe.md) |
| K09-04 | 训练并行 | 分析状态、激活和通信 | [候审阅读](../research/pretraining-distributed.md) |
| K09-05 | 微调与对齐 | 计算LoRA并解释SFT/RL | [候审阅读](../research/finetuning-rl.md) |
| K09-06 | 推理调度 | 区分引擎、请求级指标及缓存 | [候审阅读](../research/inference-engines.md) |

## K10 AI 应用与平台

| ID | 知识点 | 能力目标 | 阅读与状态 |
|---|---|---|---|
| K10-01 | RAG数据与索引 | 计算切分、向量及上下文 | [候审阅读](../research/retrieval-augmented-generation.md) |
| K10-02 | RAG评估与权限 | 计算召回并验证引用、权限 | [候审阅读](../research/rag-evaluation.md) |
| K10-03 | Agent工作流 | 设计停止、预算与工具权限 | [候审阅读](../research/ai-agents.md) |
| K10-04 | AI应用安全 | 识别注入及过度代理风险 | [候审阅读](../research/ai-safety.md) |
| K10-05 | 企业私有知识库 | 设计ACL、撤权与验收 | [候审阅读](../solutions/sol-0004-private-rag.md) |
| K10-06 | 多智能体与长期记忆 | 区分会话、知识与状态，设计控制面 | [候审阅读](../research/agent-state-market.md) |

## K11 性能研究与实验

| ID | 知识点 | 能力目标 | 阅读与状态 |
|---|---|---|---|
| K11-01 | Roofline性能模型 | 计算算力与带宽上界 | [候审阅读](../research/roofline.md) |
| K11-02 | 容量预算 | 分账权重、缓存及运行时 | [候审阅读](../research/model-fit-baseline.md) |
| K11-03 | 实验可复现性 | 冻结协议与原始证据 | [候审阅读](../research/experiment-standards.md) |
| K11-04 | 排队模拟 | 区分模拟与实际测量 | [候审阅读](../research/experiment-portfolio.md) |
| K11-05 | 性能数据库 | 建立可比较的跨设备实测数据 | [候审阅读](../research/performance-database.md)；真实设备验证仍待完成 |
| K11-06 | 能耗与质量实测 | 控制温度、质量、功耗及不确定性 | [候审阅读及合成练习](../research/energy-quality-lab.md)；真实设备验证仍待完成 |

## K12 产业与商业

| ID | 知识点 | 能力目标 | 阅读与状态 |
|---|---|---|---|
| K12-01 | 企业选型与TCO | 统一工作负载和成本口径 | [候审阅读](../research/enterprise-selection-tco.md) |
| K12-02 | 供应链 | 识别替代件与风险 | [候审阅读](../industry/supply-chain.md) |
| K12-03 | 厂商与产品生命周期 | 区分生命周期与兼容状态 | [候审阅读](../industry/lifecycle.md) |
| K12-04 | 公开价格证据 | 区分币种、时间、配置、计费单位 | [候审阅读](../industry/pricing.md) |
| K12-05 | 专业服务 | 定义咨询与PoC交付边界 | [候审阅读](../industry/professional-services.md) |
| K12-06 | 市场规模与竞争 | 核对统计口径、时间与数据来源 | [候审阅读](../research/agent-state-market.md) |

[打开个人学习计划](../academy/learning.html)。

2026-12-10：19项原缺口新增候审阅读；70/72项已关联阅读。剩余两项需要真实性能和能耗/质量实测；不会以模拟结果关闭。