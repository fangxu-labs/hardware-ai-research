window.HarLearningTopics = [
  {
    "id": "K01-01",
    "domain": "K01",
    "title": "数值表示与单位",
    "reading": "research/math-foundations.md",
    "outcome": "区分 GB/GiB、浮点有效位与舍入",
    "status": "candidate-reading-mapped",
    "prerequisites": []
  },
  {
    "id": "K01-02",
    "domain": "K01",
    "title": "线性代数",
    "reading": "research/math-foundations.md",
    "outcome": "推导矩阵形状与乘加次数",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K01-01"
    ]
  },
  {
    "id": "K01-03",
    "domain": "K01",
    "title": "概率与信息度量",
    "reading": "research/math-foundations.md",
    "outcome": "计算交叉熵、KL及其适用边界",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K01-01"
    ]
  },
  {
    "id": "K01-04",
    "domain": "K01",
    "title": "优化",
    "reading": "research/math-foundations.md",
    "outcome": "解释梯度、Adam状态及内存账",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K01-01"
    ]
  },
  {
    "id": "K01-05",
    "domain": "K01",
    "title": "算法与复杂度",
    "reading": "research/algorithms-compiler.md",
    "outcome": "比较时间、空间复杂度及数据结构",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K01-01"
    ]
  },
  {
    "id": "K01-06",
    "domain": "K01",
    "title": "编译与数字逻辑",
    "reading": "research/algorithms-compiler.md",
    "outcome": "从语法、IR到机器指令及组合逻辑",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K01-01"
    ]
  },
  {
    "id": "K02-01",
    "domain": "K02",
    "title": "制程与晶体管",
    "reading": "research/semiconductor-process-packaging.md",
    "outcome": "区分工艺命名与物理尺寸",
    "status": "candidate-reading-mapped",
    "prerequisites": []
  },
  {
    "id": "K02-02",
    "domain": "K02",
    "title": "光刻与制造",
    "reading": "research/semiconductor-process-packaging.md",
    "outcome": "解释工艺、良率与产能约束",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K02-01"
    ]
  },
  {
    "id": "K02-03",
    "domain": "K02",
    "title": "先进封装",
    "reading": "research/semiconductor-process-packaging.md",
    "outcome": "识别封装带宽、散热与测试边界",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K02-01"
    ]
  },
  {
    "id": "K02-04",
    "domain": "K02",
    "title": "Chiplet",
    "reading": "research/semiconductor-process-packaging.md",
    "outcome": "区分片间与片内互联",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K02-01"
    ]
  },
  {
    "id": "K02-05",
    "domain": "K02",
    "title": "EDA与验证",
    "reading": "research/eda-chip-economics.md",
    "outcome": "理解 RTL、综合、时序与验证",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K02-01"
    ]
  },
  {
    "id": "K02-06",
    "domain": "K02",
    "title": "设计制造经济性",
    "reading": "research/eda-chip-economics.md",
    "outcome": "区分裸片面积、良率、封装与成本",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K02-01"
    ]
  },
  {
    "id": "K03-01",
    "domain": "K03",
    "title": "ISA与微架构",
    "reading": "research/cpu-instruction-sets.md",
    "outcome": "区分指令集和实现",
    "status": "candidate-reading-mapped",
    "prerequisites": []
  },
  {
    "id": "K03-02",
    "domain": "K03",
    "title": "流水线与缓存",
    "reading": "research/computer-architecture.md",
    "outcome": "推导CPI、AMAT和Amdahl",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K03-01"
    ]
  },
  {
    "id": "K03-03",
    "domain": "K03",
    "title": "GPU执行架构",
    "reading": "research/gpu-microarchitecture.md",
    "outcome": "解释线程、并行与访存约束",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K03-01"
    ]
  },
  {
    "id": "K03-04",
    "domain": "K03",
    "title": "NUMA与内存通道",
    "reading": "research/cpu-numa.md",
    "outcome": "计算通道带宽并识别远端访问",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K03-01"
    ]
  },
  {
    "id": "K03-05",
    "domain": "K03",
    "title": "专用计算与历史演进",
    "reading": "research/computing-evolution.md",
    "outcome": "比较通用及专用计算契约",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K03-01"
    ]
  },
  {
    "id": "K03-06",
    "domain": "K03",
    "title": "FPGA/NPU编程",
    "reading": "research/programmable-accelerators.md",
    "outcome": "比较可编程逻辑、张量算子与编译",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K03-01"
    ]
  },
  {
    "id": "K04-01",
    "domain": "K04",
    "title": "DRAM/HBM/GDDR/LPDDR",
    "reading": "research/memory-technologies.md",
    "outcome": "区分容量、速率与带宽",
    "status": "candidate-reading-mapped",
    "prerequisites": []
  },
  {
    "id": "K04-02",
    "domain": "K04",
    "title": "统一内存",
    "reading": "research/unified-memory-inference.md",
    "outcome": "区分整机共享与专用内存",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K04-01"
    ]
  },
  {
    "id": "K04-03",
    "domain": "K04",
    "title": "NVMe与RAID",
    "reading": "research/storage-systems.md",
    "outcome": "计算理论容量及吞吐",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K04-01"
    ]
  },
  {
    "id": "K04-04",
    "domain": "K04",
    "title": "I/O观测与持久化",
    "reading": "research/storage-observability.md",
    "outcome": "计算区间IOPS、吞吐、平均时延",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K04-01"
    ]
  },
  {
    "id": "K04-05",
    "domain": "K04",
    "title": "CXL内存池化",
    "reading": "research/cxl-distributed-storage.md",
    "outcome": "核对协议、设备类型与一致性域",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K04-01"
    ]
  },
  {
    "id": "K04-06",
    "domain": "K04",
    "title": "分布式存储",
    "reading": "research/cxl-distributed-storage.md",
    "outcome": "区分副本、纠删码、一致性与故障域",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K04-01"
    ]
  },
  {
    "id": "K05-01",
    "domain": "K05",
    "title": "PCIe/NVLink互联",
    "reading": "research/interconnects.md",
    "outcome": "核对单链路、聚合、方向及协议",
    "status": "candidate-reading-mapped",
    "prerequisites": []
  },
  {
    "id": "K05-02",
    "domain": "K05",
    "title": "TCP/QUIC/RDMA",
    "reading": "research/network-transport.md",
    "outcome": "解释协议层与传输速率",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K05-01"
    ]
  },
  {
    "id": "K05-03",
    "domain": "K05",
    "title": "集合通信",
    "reading": "research/parallelism-communication.md",
    "outcome": "计算ring流量与通信预算",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K05-01"
    ]
  },
  {
    "id": "K05-04",
    "domain": "K05",
    "title": "以太网拥塞与无损",
    "reading": "research/fabric-congestion-optics.md",
    "outcome": "区分PFC、ECN、拥塞与队列",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K05-01"
    ]
  },
  {
    "id": "K05-05",
    "domain": "K05",
    "title": "InfiniBand与DPU",
    "reading": "research/fabric-congestion-optics.md",
    "outcome": "掌握适用拓扑与卸载能力",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K05-01"
    ]
  },
  {
    "id": "K05-06",
    "domain": "K05",
    "title": "光通信与线缆",
    "reading": "research/fabric-congestion-optics.md",
    "outcome": "核对端口、模块、距离与兼容",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K05-01"
    ]
  },
  {
    "id": "K06-01",
    "domain": "K06",
    "title": "整机与BMC",
    "reading": "research/servers-datacenters.md",
    "outcome": "区分主机、BMC与Redfish",
    "status": "candidate-reading-mapped",
    "prerequisites": []
  },
  {
    "id": "K06-02",
    "domain": "K06",
    "title": "机柜与电源",
    "reading": "research/servers-datacenters.md",
    "outcome": "核算冗余及峰值供电",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K06-01"
    ]
  },
  {
    "id": "K06-03",
    "domain": "K06",
    "title": "设施能源",
    "reading": "industry/index.md",
    "outcome": "计算PUE和设施用电",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K06-01"
    ]
  },
  {
    "id": "K06-04",
    "domain": "K06",
    "title": "冷板与浸没",
    "reading": "industry/index.md",
    "outcome": "识别介质、CDU、冷却与质保",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K06-01"
    ]
  },
  {
    "id": "K06-05",
    "domain": "K06",
    "title": "机房网络与高可用",
    "reading": "research/server-ha-bom.md",
    "outcome": "制定故障域、冗余与维护策略",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K06-01"
    ]
  },
  {
    "id": "K06-06",
    "domain": "K06",
    "title": "整机BOM兼容",
    "reading": "research/server-ha-bom.md",
    "outcome": "核对CPU、DIMM、盘、卡、散热和电源",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K06-01"
    ]
  },
  {
    "id": "K07-01",
    "domain": "K07",
    "title": "进程、虚拟内存",
    "reading": "research/operating-systems.md",
    "outcome": "区分页表、TLB、调度与缺页",
    "status": "candidate-reading-mapped",
    "prerequisites": []
  },
  {
    "id": "K07-02",
    "domain": "K07",
    "title": "容器资源隔离",
    "reading": "research/container-resource-governance.md",
    "outcome": "读懂限额与OOM诊断",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K07-01"
    ]
  },
  {
    "id": "K07-03",
    "domain": "K07",
    "title": "CUDA/ROCm/CANN",
    "reading": "research/compute-ecosystems.md",
    "outcome": "识别运行时和算子生态",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K07-01"
    ]
  },
  {
    "id": "K07-04",
    "domain": "K07",
    "title": "版本兼容证据",
    "reading": "research/software-compatibility.md",
    "outcome": "建立六层兼容矩阵",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K07-01"
    ]
  },
  {
    "id": "K07-05",
    "domain": "K07",
    "title": "虚拟化与IOMMU",
    "reading": "research/virtualization-compiler-optimization.md",
    "outcome": "区分虚拟机、直通及隔离边界",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K07-01"
    ]
  },
  {
    "id": "K07-06",
    "domain": "K07",
    "title": "编译器与算子优化",
    "reading": "research/virtualization-compiler-optimization.md",
    "outcome": "理解图优化、融合及内核调度",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K07-01"
    ]
  },
  {
    "id": "K08-01",
    "domain": "K08",
    "title": "注意力及Transformer",
    "reading": "research/transformer-computation-source.md",
    "outcome": "推导张量形状与注意力",
    "status": "candidate-reading-mapped",
    "prerequisites": []
  },
  {
    "id": "K08-02",
    "domain": "K08",
    "title": "训练目标及优化",
    "reading": "research/math-foundations.md",
    "outcome": "解释交叉熵与数值稳定",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K08-01"
    ]
  },
  {
    "id": "K08-03",
    "domain": "K08",
    "title": "数据与计算最优",
    "reading": "research/pretraining-distributed.md",
    "outcome": "解释参数、数据与训练预算",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K08-01"
    ]
  },
  {
    "id": "K08-04",
    "domain": "K08",
    "title": "生成与采样",
    "reading": "research/generation-multimodal.md",
    "outcome": "区分temperature、top-k、top-p与停止条件",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K08-01"
    ]
  },
  {
    "id": "K08-05",
    "domain": "K08",
    "title": "多模态理论",
    "reading": "research/generation-multimodal.md",
    "outcome": "解释视觉编码及跨模态对齐",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K08-01"
    ]
  },
  {
    "id": "K08-06",
    "domain": "K08",
    "title": "评估与泛化",
    "reading": "research/generation-multimodal.md",
    "outcome": "设计留出集、重复实验及统计不确定性",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K08-01"
    ]
  },
  {
    "id": "K09-01",
    "domain": "K09",
    "title": "权重与量化",
    "reading": "research/quantization.md",
    "outcome": "计算权重、元数据与精度边界",
    "status": "candidate-reading-mapped",
    "prerequisites": []
  },
  {
    "id": "K09-02",
    "domain": "K09",
    "title": "注意力缓存",
    "reading": "research/attention-kv.md",
    "outcome": "推导GQA/MLA容量差异",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K09-01"
    ]
  },
  {
    "id": "K09-03",
    "domain": "K09",
    "title": "稀疏专家",
    "reading": "research/dense-vs-moe.md",
    "outcome": "区分驻留、激活与通信",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K09-01"
    ]
  },
  {
    "id": "K09-04",
    "domain": "K09",
    "title": "训练并行",
    "reading": "research/pretraining-distributed.md",
    "outcome": "分析状态、激活和通信",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K09-01"
    ]
  },
  {
    "id": "K09-05",
    "domain": "K09",
    "title": "微调与对齐",
    "reading": "research/finetuning-rl.md",
    "outcome": "计算LoRA并解释SFT/RL",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K09-01"
    ]
  },
  {
    "id": "K09-06",
    "domain": "K09",
    "title": "推理调度",
    "reading": "research/inference-engines.md",
    "outcome": "区分引擎、请求级指标及缓存",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K09-01"
    ]
  },
  {
    "id": "K10-01",
    "domain": "K10",
    "title": "RAG数据与索引",
    "reading": "research/retrieval-augmented-generation.md",
    "outcome": "计算切分、向量及上下文",
    "status": "candidate-reading-mapped",
    "prerequisites": []
  },
  {
    "id": "K10-02",
    "domain": "K10",
    "title": "RAG评估与权限",
    "reading": "research/rag-evaluation.md",
    "outcome": "计算召回并验证引用、权限",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K10-01"
    ]
  },
  {
    "id": "K10-03",
    "domain": "K10",
    "title": "Agent工作流",
    "reading": "research/ai-agents.md",
    "outcome": "设计停止、预算与工具权限",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K10-01"
    ]
  },
  {
    "id": "K10-04",
    "domain": "K10",
    "title": "AI应用安全",
    "reading": "research/ai-safety.md",
    "outcome": "识别注入及过度代理风险",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K10-01"
    ]
  },
  {
    "id": "K10-05",
    "domain": "K10",
    "title": "企业私有知识库",
    "reading": "solutions/sol-0004-private-rag.md",
    "outcome": "设计ACL、撤权与验收",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K10-01"
    ]
  },
  {
    "id": "K10-06",
    "domain": "K10",
    "title": "多智能体与长期记忆",
    "reading": "research/agent-state-market.md",
    "outcome": "区分会话、知识与状态，设计控制面",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K10-01"
    ]
  },
  {
    "id": "K11-01",
    "domain": "K11",
    "title": "Roofline性能模型",
    "reading": "research/roofline.md",
    "outcome": "计算算力与带宽上界",
    "status": "candidate-reading-mapped",
    "prerequisites": []
  },
  {
    "id": "K11-02",
    "domain": "K11",
    "title": "容量预算",
    "reading": "research/model-fit-baseline.md",
    "outcome": "分账权重、缓存及运行时",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K11-01"
    ]
  },
  {
    "id": "K11-03",
    "domain": "K11",
    "title": "实验可复现性",
    "reading": "research/experiment-standards.md",
    "outcome": "冻结协议与原始证据",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K11-01"
    ]
  },
  {
    "id": "K11-04",
    "domain": "K11",
    "title": "排队模拟",
    "reading": "research/experiment-portfolio.md",
    "outcome": "区分模拟与实际测量",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K11-01"
    ]
  },
  {
    "id": "K11-05",
    "domain": "K11",
    "title": "性能数据库",
    "reading": "research/performance-database.md",
    "outcome": "建立可比较的跨设备实测数据",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K11-01"
    ]
  },
  {
    "id": "K11-06",
    "domain": "K11",
    "title": "能耗与质量实测",
    "reading": "research/energy-quality-lab.md",
    "outcome": "控制温度、质量、功耗及不确定性",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K11-01"
    ]
  },
  {
    "id": "K12-01",
    "domain": "K12",
    "title": "企业选型与TCO",
    "reading": "research/enterprise-selection-tco.md",
    "outcome": "统一工作负载和成本口径",
    "status": "candidate-reading-mapped",
    "prerequisites": []
  },
  {
    "id": "K12-02",
    "domain": "K12",
    "title": "供应链",
    "reading": "industry/supply-chain.md",
    "outcome": "识别替代件与风险",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K12-01"
    ]
  },
  {
    "id": "K12-03",
    "domain": "K12",
    "title": "厂商与产品生命周期",
    "reading": "industry/lifecycle.md",
    "outcome": "区分生命周期与兼容状态",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K12-01"
    ]
  },
  {
    "id": "K12-04",
    "domain": "K12",
    "title": "公开价格证据",
    "reading": "industry/pricing.md",
    "outcome": "区分币种、时间、配置、计费单位",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K12-01"
    ]
  },
  {
    "id": "K12-05",
    "domain": "K12",
    "title": "专业服务",
    "reading": "industry/professional-services.md",
    "outcome": "定义咨询与PoC交付边界",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K12-01"
    ]
  },
  {
    "id": "K12-06",
    "domain": "K12",
    "title": "市场规模与竞争",
    "reading": "research/agent-state-market.md",
    "outcome": "核对统计口径、时间与数据来源",
    "status": "candidate-reading-mapped",
    "prerequisites": [
      "K12-01"
    ]
  }
];
