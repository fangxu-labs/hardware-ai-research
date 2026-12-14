window.HarPractice = [
  {
    "track": "L01",
    "id": "Q01",
    "prompt": "假设7B参数、BF16权重（每参数2字节），理想权重是多少GB？",
    "answer": 14,
    "unit": "GB",
    "tolerance": 0.001,
    "explanation": "7×2=14；不含元数据、激活与KV。",
    "reading": "research/model-fit-baseline.md"
  },
  {
    "track": "L01",
    "id": "Q02",
    "prompt": "十进制16GB约等于多少GiB？保留两位小数。",
    "answer": 14.901161193847656,
    "unit": "GiB",
    "tolerance": 0.01,
    "explanation": "16×10^9/2^30。",
    "reading": "research/quantization.md"
  },
  {
    "track": "L01",
    "id": "Q03",
    "prompt": "14GB权重、2GB KV、4GB预留，24GB标称容量的名义余量？",
    "answer": 4,
    "unit": "GB",
    "tolerance": 0.001,
    "explanation": "24−14−2−4=4；不保证真实可用。",
    "reading": "research/model-fit-baseline.md"
  },
  {
    "track": "L02",
    "id": "Q04",
    "prompt": "8个DDR5-4800有效64位数据通道的理论带宽？",
    "answer": 307.2,
    "unit": "GB/s",
    "tolerance": 0.001,
    "explanation": "8×4800×8/1000=307.2。",
    "reading": "research/cpu-numa.md"
  },
  {
    "track": "L02",
    "id": "Q05",
    "prompt": "TTFT为0.4秒，101个输出Token，首Token后每间隔20ms。请求从到达到最后Token共多久？",
    "answer": 2.4,
    "unit": "s",
    "tolerance": 0.001,
    "explanation": "0.4+100×0.02=2.4。",
    "reading": "research/prefill-decode-batching.md"
  },
  {
    "track": "L02",
    "id": "Q06",
    "prompt": "假设400Gb/s链路有效率0.8，传输8GB数据的纯传输时间？",
    "answer": 0.2,
    "unit": "s",
    "tolerance": 0.001,
    "explanation": "8/(400/8×0.8)=0.2。",
    "reading": "research/network-transport.md"
  },
  {
    "track": "L03",
    "id": "Q07",
    "prompt": "28层、4KV头、头维128、BF16，GQA每Token理想KV缓存字节？",
    "answer": 57344,
    "unit": "B",
    "tolerance": 0,
    "explanation": "2×28×4×128×2。",
    "reading": "research/attention-kv.md"
  },
  {
    "track": "L03",
    "id": "Q08",
    "prompt": "每Token KV 57344B，16序列、每序列4096Token，缓存多少十进制GB？",
    "answer": 3.758096384,
    "unit": "GB",
    "tolerance": 0.001,
    "explanation": "57344×16×4096/10^9。",
    "reading": "research/model-fit-baseline.md"
  },
  {
    "track": "L03",
    "id": "Q09",
    "prompt": "矩阵输入维4096、输出维1024，LoRA rank=8，不计偏置，可训练参数数目？",
    "answer": 40960,
    "unit": "参数",
    "tolerance": 0,
    "explanation": "8×(4096+1024)=40960。",
    "reading": "research/finetuning-rl.md"
  },
  {
    "track": "L04",
    "id": "Q10",
    "prompt": "假设峰值100 TFLOP/s、带宽2TB/s、算术强度10FLOP/B，Roofline计算上界？",
    "answer": 20,
    "unit": "TFLOP/s",
    "tolerance": 0.001,
    "explanation": "min(100,2×10)。",
    "reading": "research/roofline.md"
  },
  {
    "track": "L04",
    "id": "Q11",
    "prompt": "4个rank的经典ring all-reduce，每rank初始8GB数据，每rank发送数据量？",
    "answer": 12,
    "unit": "GB",
    "tolerance": 0.001,
    "explanation": "2×(4−1)/4×8=12。",
    "reading": "research/network-transport.md"
  },
  {
    "track": "L04",
    "id": "Q12",
    "prompt": "4台128GB共享内存设备，各自系统预留16GB，名义剩余容量聚合是多少？（不代表单模型可用）",
    "answer": 448,
    "unit": "GB",
    "tolerance": 0.001,
    "explanation": "4×(128−16)=448；仍需核对分片、通信及运行时。",
    "reading": "research/unified-memory-inference.md"
  },
  {
    "track": "L05",
    "id": "Q13",
    "prompt": "假设采购价12万元、每年维保2万元，三年不折现且不计其他支出，总成本？",
    "answer": 180000,
    "unit": "元",
    "tolerance": 0.01,
    "explanation": "120000+3×20000。",
    "reading": "research/enterprise-selection-tco.md"
  },
  {
    "track": "L05",
    "id": "Q14",
    "prompt": "一年处理1000万输入Token和200万输出Token，单价分别1元、5元/百万Token，纯用量成本？",
    "answer": 20,
    "unit": "元",
    "tolerance": 0.01,
    "explanation": "10×1+2×5=20；非市场报价。",
    "reading": "solutions/sol-0003-build-vs-buy.md"
  },
  {
    "track": "L05",
    "id": "Q15",
    "prompt": "假设4台卡各24GB，模型需60GB理想权重，完全均匀分片且不计复制，每卡权重？",
    "answer": 15,
    "unit": "GB",
    "tolerance": 0.001,
    "explanation": "60/4=15；不是实际部署承诺。",
    "reading": "solutions/sol-0002-multi-device.md"
  },
  {
    "track": "L06",
    "id": "Q16",
    "prompt": "某合成实验三次样本为10、12、14ms，算术平均值？",
    "answer": 12,
    "unit": "ms",
    "tolerance": 0.001,
    "explanation": "(10+12+14)/3=12；保留所有原始样本。",
    "reading": "research/experiment-standards.md"
  },
  {
    "track": "L06",
    "id": "Q17",
    "prompt": "假设16个同步序列，每步各生成1Token，总吞吐1000Token/s，对应理想TPOT？",
    "answer": 16,
    "unit": "ms",
    "tolerance": 0.001,
    "explanation": "1000×16/1000=16。",
    "reading": "research/prefill-decode-batching.md"
  },
  {
    "track": "L06",
    "id": "Q18",
    "prompt": "预测10ms，模拟观测12ms，相对预测的偏差（正值百分比）？",
    "answer": 20,
    "unit": "%",
    "tolerance": 0.01,
    "explanation": "(12−10)/10×100=20；先核查假设，不自动删除。",
    "reading": "research/innovation-measurement-gap.md"
  },
  {
    "track": "L07",
    "id": "Q19",
    "prompt": "10kW额定IT功率、平均负载0.7、PUE1.3、全年8760小时，设施用电？",
    "answer": 79716,
    "unit": "kWh",
    "tolerance": 0.01,
    "explanation": "10×0.7×1.3×8760。",
    "reading": "industry/index.md"
  },
  {
    "track": "L07",
    "id": "Q20",
    "prompt": "每月节省40小时，每小时完全成本80元，假设节省可全部兑现，则月毛收益？",
    "answer": 3200,
    "unit": "元",
    "tolerance": 0.01,
    "explanation": "40×80=3200；是否能兑现需业务验证。",
    "reading": "solutions/sol-0003-build-vs-buy.md"
  },
  {
    "track": "L07",
    "id": "Q21",
    "prompt": "假设年毛收益6万元，年增量运维2万元，初始投入8万元，不折现静态回收期？",
    "answer": 2,
    "unit": "年",
    "tolerance": 0.001,
    "explanation": "80000/(60000−20000)=2；不含不确定性。",
    "reading": "research/enterprise-selection-tco.md"
  },
  {
    "id": "Q22",
    "track": "L01",
    "prompt": "一百万条记录有序且可随机访问，二分搜索最坏比较次数的数量级（取ceil(log2(N+1))）？",
    "answer": 20,
    "unit": "次",
    "tolerance": 0,
    "explanation": "ceil(log2(1000001))=20。",
    "reading": "research/algorithms-compiler.md"
  },
  {
    "id": "Q23",
    "track": "L01",
    "prompt": "256GiB本地内存、128GiB扩展内存、32GiB保留，名义系统预算？",
    "answer": 352,
    "unit": "GiB",
    "tolerance": 0,
    "explanation": "256+128−32=352；不是独立显存。",
    "reading": "research/cxl-distributed-storage.md"
  },
  {
    "id": "Q24",
    "track": "L01",
    "prompt": "224×224图像按16×16非重叠patch切分，不计特殊token，patch数量？",
    "answer": 196,
    "unit": "个",
    "tolerance": 0,
    "explanation": "14×14=196。",
    "reading": "research/generation-multimodal.md"
  },
  {
    "id": "Q25",
    "track": "L02",
    "prompt": "cpu.max为150000 100000，相当于多少逻辑CPU的平均时间额度？",
    "answer": 1.5,
    "unit": "CPU",
    "tolerance": 0.001,
    "explanation": "150000/100000=1.5；不代表绑核。",
    "reading": "research/container-resource-governance.md"
  },
  {
    "id": "Q26",
    "track": "L02",
    "prompt": "10秒内完成40000次I/O，平均IOPS？",
    "answer": 4000,
    "unit": "IOPS",
    "tolerance": 0,
    "explanation": "40000/10=4000。",
    "reading": "research/storage-observability.md"
  },
  {
    "id": "Q27",
    "track": "L02",
    "prompt": "2000W负载、两只1600W电源按1+1设计，损失一只后功率预算缺口？",
    "answer": 400,
    "unit": "W",
    "tolerance": 0,
    "explanation": "2000−1600=400；须核对原厂降额。",
    "reading": "research/server-ha-bom.md"
  },
  {
    "id": "Q28",
    "track": "L03",
    "prompt": "四个候选概率0.5、0.3、0.15、0.05，理想top-p=0.8截断后首候选概率？",
    "answer": 0.625,
    "unit": "概率",
    "tolerance": 0.0001,
    "explanation": "0.5/(0.5+0.3)=0.625。",
    "reading": "research/generation-multimodal.md"
  },
  {
    "id": "Q29",
    "track": "L03",
    "prompt": "94层、4KV头、128维、BF16，全量GQA每Token理想KV字节？",
    "answer": 192512,
    "unit": "B",
    "tolerance": 0,
    "explanation": "2×94×4×128×2=192512。",
    "reading": "research/attention-kv.md"
  },
  {
    "id": "Q30",
    "track": "L03",
    "prompt": "相关文档4项，检索结果5项中3项相关，Recall百分比？",
    "answer": 75,
    "unit": "%",
    "tolerance": 0.01,
    "explanation": "3/4×100=75%。",
    "reading": "research/rag-evaluation.md"
  },
  {
    "id": "Q31",
    "track": "L04",
    "prompt": "250MHz流水线、II=2，理想稳态吞吐为多少百万项/s？",
    "answer": 125,
    "unit": "M项/s",
    "tolerance": 0.001,
    "explanation": "250/2=125，不计带宽瓶颈。",
    "reading": "research/programmable-accelerators.md"
  },
  {
    "id": "Q32",
    "track": "L04",
    "prompt": "8×200G下行、3×400G上行，聚合超售比（下/上）？",
    "answer": 1.3333333333333333,
    "unit": "倍",
    "tolerance": 0.01,
    "explanation": "1600/1200≈1.333；非单流带宽。",
    "reading": "research/server-ha-bom.md"
  },
  {
    "id": "Q33",
    "track": "L04",
    "prompt": "200Gb/s成功协商、80%有效率，单链路传输8GB所需秒数？",
    "answer": 0.4,
    "unit": "s",
    "tolerance": 0.001,
    "explanation": "8/(200/8×0.8)=0.4。",
    "reading": "research/fabric-congestion-optics.md"
  },
  {
    "id": "Q34",
    "track": "L05",
    "prompt": "12000币种单位晶圆加工费、600裸片、70%良率，预计单个良裸片加工费？",
    "answer": 28.571428571428573,
    "unit": "币种单位",
    "tolerance": 0.01,
    "explanation": "12000/(600×0.7)=28.5714；非报价。",
    "reading": "research/eda-chip-economics.md"
  },
  {
    "id": "Q35",
    "track": "L05",
    "prompt": "90TB原始存储容量，3副本的理想逻辑容量？",
    "answer": 30,
    "unit": "TB",
    "tolerance": 0.001,
    "explanation": "90/3=30，未计水位与元数据。",
    "reading": "research/cxl-distributed-storage.md"
  },
  {
    "id": "Q36",
    "track": "L05",
    "prompt": "服务直接成本17000元，假设目标毛利30%，不含税的情景价格？",
    "answer": 24285.714285714286,
    "unit": "元",
    "tolerance": 0.01,
    "explanation": "17000/(1−0.30)≈24285.71。",
    "reading": "industry/service-delivery-kit.md"
  },
  {
    "id": "Q37",
    "track": "L06",
    "prompt": "n=5、均值12ms、s=2ms、t=2.776，均值置信区间半宽？",
    "answer": 2.482929882215766,
    "unit": "ms",
    "tolerance": 0.01,
    "explanation": "t×s/√n≈2.483；不是p95区间。",
    "reading": "research/generation-multimodal.md"
  },
  {
    "id": "Q38",
    "track": "L06",
    "prompt": "两个任务20和30分钟完全并行，随后独立评审15分钟，理想关键路径？",
    "answer": 45,
    "unit": "分钟",
    "tolerance": 0,
    "explanation": "max(20,30)+15=45。",
    "reading": "research/agent-state-market.md"
  },
  {
    "id": "Q39",
    "track": "L06",
    "prompt": "固定100个合成问题，80个通过；另发现1次越权。问质量通过率百分比（权限硬门禁另判失败）？",
    "answer": 80,
    "unit": "%",
    "tolerance": 0,
    "explanation": "80/100=80%；不能掩盖越权。",
    "reading": "research/rag-evaluation.md"
  },
  {
    "id": "Q40",
    "track": "L07",
    "prompt": "市场同范围销售额100亿元，A厂商25亿元，金额份额百分比？",
    "answer": 25,
    "unit": "%",
    "tolerance": 0,
    "explanation": "25/100×100=25%。",
    "reading": "research/agent-state-market.md"
  },
  {
    "id": "Q41",
    "track": "L07",
    "prompt": "IT负载500kW、设施650kW，PUE？",
    "answer": 1.3,
    "unit": "倍",
    "tolerance": 0.001,
    "explanation": "650/500=1.3，同一统计边界。",
    "reading": "research/servers-datacenters.md"
  },
  {
    "id": "Q42",
    "track": "L07",
    "prompt": "模型项目年度毛收益12万元、年度运维4万元、初始投入20万元，静态回收期？",
    "answer": 2.5,
    "unit": "年",
    "tolerance": 0.001,
    "explanation": "20/(12−4)=2.5。",
    "reading": "research/enterprise-selection-tco.md"
  },
  {
    "track": "L01",
    "id": "Q43",
    "prompt": "1GB十进制等于多少字节？",
    "answer": 1000000000,
    "unit": "B",
    "tolerance": 0,
    "explanation": "十进制10^9。",
    "reading": "research/floating-point-error.md"
  },
  {
    "track": "L01",
    "id": "Q44",
    "prompt": "对角矩阵diag(2,0.002)的2范数条件数？",
    "answer": 1000,
    "unit": "倍",
    "tolerance": 0,
    "explanation": "最大/最小奇异值=2/0.002。",
    "reading": "research/matrix-conditioning.md"
  },
  {
    "track": "L01",
    "id": "Q45",
    "prompt": "f(x)=x²/2，x=7时解析梯度？",
    "answer": 7,
    "unit": "数值",
    "tolerance": 0,
    "explanation": "导数为x。",
    "reading": "research/matrix-conditioning.md"
  },
  {
    "track": "L01",
    "id": "Q46",
    "prompt": "4个DDR5-5600有效64位数据通道理论带宽？",
    "answer": 179.2,
    "unit": "GB/s",
    "tolerance": 0.001,
    "explanation": "4×5600×8/1000。",
    "reading": "research/memory-channel-budget.md"
  },
  {
    "track": "L01",
    "id": "Q47",
    "prompt": "8个DDR5-5600有效64位数据通道理论带宽？",
    "answer": 358.4,
    "unit": "GB/s",
    "tolerance": 0.001,
    "explanation": "8×5600×8/1000。",
    "reading": "research/memory-channel-budget.md"
  },
  {
    "track": "L01",
    "id": "Q48",
    "prompt": "1048576个INT4参数的理想payload？",
    "answer": 524288,
    "unit": "B",
    "tolerance": 0,
    "explanation": "每参数0.5B。",
    "reading": "research/quantization-block-overhead.md"
  },
  {
    "track": "L01",
    "id": "Q49",
    "prompt": "1048576个参数每128参数一组，每组2B尺度；尺度总大小？",
    "answer": 16384,
    "unit": "B",
    "tolerance": 0,
    "explanation": "1048576/128×2。",
    "reading": "research/quantization-block-overhead.md"
  },
  {
    "track": "L01",
    "id": "Q50",
    "prompt": "词表32000，嵌入维4096，一张嵌入矩阵参数数量？",
    "answer": 131072000,
    "unit": "参数",
    "tolerance": 0,
    "explanation": "32000×4096。",
    "reading": "research/tokenizer-version-evidence.md"
  },
  {
    "track": "L01",
    "id": "Q51",
    "prompt": "上述嵌入BF16存储理想字节数（独立题：32000×4096，每参数2B）？",
    "answer": 262144000,
    "unit": "B",
    "tolerance": 0,
    "explanation": "词表×维度×2。",
    "reading": "research/tokenizer-version-evidence.md"
  },
  {
    "track": "L01",
    "id": "Q52",
    "prompt": "16×16阵列共有多少MAC单元（每格1单元假设）？",
    "answer": 256,
    "unit": "单元",
    "tolerance": 0,
    "explanation": "16×16。",
    "reading": "research/heterogeneous-dataflow.md"
  },
  {
    "track": "L01",
    "id": "Q53",
    "prompt": "正确目标概率0.5时负自然对数损失？",
    "answer": 0.6931471805599453,
    "unit": "nats",
    "tolerance": 0.0001,
    "explanation": "−ln(0.5)。",
    "reading": "research/loss-and-generalization.md"
  },
  {
    "track": "L01",
    "id": "Q54",
    "prompt": "行主序2×3矩阵，0起始位置(1,2)元素偏移？",
    "answer": 5,
    "unit": "元素",
    "tolerance": 0,
    "explanation": "1×3+2。",
    "reading": "research/tensor-layout-and-strides.md"
  },
  {
    "track": "L01",
    "id": "Q55",
    "prompt": "8台服务器每台IT输入1.5kW，合计功率？",
    "answer": 12,
    "unit": "kW",
    "tolerance": 0,
    "explanation": "8×1.5。",
    "reading": "research/rack-power-redundancy.md"
  },
  {
    "track": "L02",
    "id": "Q56",
    "prompt": "3.84TB SSD每天主机写1.92TB，主机DWPD？",
    "answer": 0.5,
    "unit": "次/日",
    "tolerance": 0.001,
    "explanation": "1.92/3.84。",
    "reading": "research/storage-amplification.md"
  },
  {
    "track": "L02",
    "id": "Q57",
    "prompt": "主机每日写1.92TB，物理写放大2，介质写入？",
    "answer": 3.84,
    "unit": "TB/日",
    "tolerance": 0.001,
    "explanation": "1.92×2。",
    "reading": "research/storage-amplification.md"
  },
  {
    "track": "L02",
    "id": "Q58",
    "prompt": "3副本无压缩，逻辑写100GB，理想副本数据总量？",
    "answer": 300,
    "unit": "GB",
    "tolerance": 0,
    "explanation": "3×100，日志另算。",
    "reading": "research/storage-amplification.md"
  },
  {
    "track": "L02",
    "id": "Q59",
    "prompt": "IT输入12kW，PUE=1.25，设施功率？",
    "answer": 15,
    "unit": "kW",
    "tolerance": 0.001,
    "explanation": "12×1.25。",
    "reading": "research/rack-power-redundancy.md"
  },
  {
    "track": "L02",
    "id": "Q60",
    "prompt": "PSU输出1.8kW、效率90%，输入功率？",
    "answer": 2,
    "unit": "kW",
    "tolerance": 0.001,
    "explanation": "1.8/0.9。",
    "reading": "research/rack-power-redundancy.md"
  },
  {
    "track": "L02",
    "id": "Q61",
    "prompt": "12kW热量全部由水带走，cp=4.18kJ/(kg·K)，温升5K，流量？",
    "answer": 0.5741626794258373,
    "unit": "kg/s",
    "tolerance": 0.001,
    "explanation": "稳态Q/(cpΔT)，仅教学。",
    "reading": "research/rack-power-redundancy.md"
  },
  {
    "track": "L02",
    "id": "Q62",
    "prompt": "4×100Gb/s入流到100Gb/s出口，积压增长率？",
    "answer": 300,
    "unit": "Gb/s",
    "tolerance": 0,
    "explanation": "400−100。",
    "reading": "research/incast-queue-budget.md"
  },
  {
    "track": "L02",
    "id": "Q63",
    "prompt": "净积压300Gb/s、缓冲4MB，忽略反馈，填满时间？",
    "answer": 0.10666666666666666,
    "unit": "ms",
    "tolerance": 0.001,
    "explanation": "4MB/37500MB/s×1000。",
    "reading": "research/incast-queue-budget.md"
  },
  {
    "track": "L02",
    "id": "Q64",
    "prompt": "可修复设备MTBF=990h、MTTR=10h，理想可用性百分比？",
    "answer": 99,
    "unit": "%",
    "tolerance": 0.001,
    "explanation": "990/(990+10)×100。",
    "reading": "research/availability-failure-domain.md"
  },
  {
    "track": "L02",
    "id": "Q65",
    "prompt": "两个独立副本均99%可用，任一可服务，理想可用性百分比？",
    "answer": 99.99,
    "unit": "%",
    "tolerance": 0.001,
    "explanation": "(1−0.01²)×100。",
    "reading": "research/availability-failure-domain.md"
  },
  {
    "track": "L02",
    "id": "Q66",
    "prompt": "20请求，19个100ms、1个2000ms，均值？",
    "answer": 195,
    "unit": "ms",
    "tolerance": 0,
    "explanation": "(1900+2000)/20。",
    "reading": "research/latency-distribution.md"
  },
  {
    "track": "L02",
    "id": "Q67",
    "prompt": "同一20请求样本，nearest-rank P99？",
    "answer": 2000,
    "unit": "ms",
    "tolerance": 0,
    "explanation": "ceil(0.99×20)=20。",
    "reading": "research/latency-distribution.md"
  },
  {
    "track": "L02",
    "id": "Q68",
    "prompt": "每步理想读28GB，有效带宽180GB/s，纯读时间？",
    "answer": 155.55555555555557,
    "unit": "ms",
    "tolerance": 0.01,
    "explanation": "28/180×1000，不含计算。",
    "reading": "research/memory-channel-budget.md"
  },
  {
    "track": "L03",
    "id": "Q69",
    "prompt": "32层、32Q头、8KV头、128维、BF16 GQA每Token KV？",
    "answer": 131072,
    "unit": "B",
    "tolerance": 0,
    "explanation": "2×32×8×128×2。",
    "reading": "research/attention-shape-derivation.md"
  },
  {
    "track": "L03",
    "id": "Q70",
    "prompt": "32层、32KV头、128维、BF16 MHA每Token KV？",
    "answer": 524288,
    "unit": "B",
    "tolerance": 0,
    "explanation": "2×32×32×128×2。",
    "reading": "research/attention-shape-derivation.md"
  },
  {
    "track": "L03",
    "id": "Q71",
    "prompt": "131072B/Token，4序列×4096，KV占多少GiB？",
    "answer": 2,
    "unit": "GiB",
    "tolerance": 0.001,
    "explanation": "131072×16384/2^30。",
    "reading": "research/attention-shape-derivation.md"
  },
  {
    "track": "L03",
    "id": "Q72",
    "prompt": "524288B/Token，4序列×4096，KV占多少GiB？",
    "answer": 8,
    "unit": "GiB",
    "tolerance": 0.001,
    "explanation": "524288×16384/2^30。",
    "reading": "research/attention-shape-derivation.md"
  },
  {
    "track": "L03",
    "id": "Q73",
    "prompt": "1048576参数INT4、128一组、2B尺度，理想布局总字节？",
    "answer": 540672,
    "unit": "B",
    "tolerance": 0,
    "explanation": "524288+16384。",
    "reading": "research/quantization-block-overhead.md"
  },
  {
    "track": "L03",
    "id": "Q74",
    "prompt": "上述独立参数条件，尺度相对payload的开销百分比？（16384/524288）",
    "answer": 3.125,
    "unit": "%",
    "tolerance": 0.001,
    "explanation": "16384/524288×100。",
    "reading": "research/quantization-block-overhead.md"
  },
  {
    "track": "L03",
    "id": "Q75",
    "prompt": "16Token，每Token选择2专家，4专家，均衡平均分配？",
    "answer": 8,
    "unit": "次",
    "tolerance": 0,
    "explanation": "16×2/4。",
    "reading": "research/moe-routing-balance.md"
  },
  {
    "track": "L03",
    "id": "Q76",
    "prompt": "专家负载[16,8,4,4]最大/平均？",
    "answer": 2,
    "unit": "倍",
    "tolerance": 0,
    "explanation": "16/(32/4)。",
    "reading": "research/moe-routing-balance.md"
  },
  {
    "track": "L03",
    "id": "Q77",
    "prompt": "两个正确目标概率0.5、0.25，平均自然对数损失？",
    "answer": 1.0397207708399179,
    "unit": "nats",
    "tolerance": 0.0001,
    "explanation": "−(ln.5+ln.25)/2。",
    "reading": "research/loss-and-generalization.md"
  },
  {
    "track": "L03",
    "id": "Q78",
    "prompt": "两个正确目标概率0.5、0.25，困惑度？",
    "answer": 2.8284271247461903,
    "unit": "倍",
    "tolerance": 0.0001,
    "explanation": "exp平均NLL=√8。",
    "reading": "research/loss-and-generalization.md"
  },
  {
    "track": "L03",
    "id": "Q79",
    "prompt": "转置3×2视图stride=(1,3)，位置(2,1)元素偏移？",
    "answer": 5,
    "unit": "元素",
    "tolerance": 0,
    "explanation": "2×1+1×3。",
    "reading": "research/tensor-layout-and-strides.md"
  },
  {
    "track": "L03",
    "id": "Q80",
    "prompt": "长度100万FP16向量，未融合5Ns全局流量？",
    "answer": 10,
    "unit": "MB",
    "tolerance": 0.001,
    "explanation": "5×1e6×2/1e6。",
    "reading": "research/operator-fusion-budget.md"
  },
  {
    "track": "L03",
    "id": "Q81",
    "prompt": "长度100万FP16向量，融合3Ns全局流量？",
    "answer": 6,
    "unit": "MB",
    "tolerance": 0.001,
    "explanation": "3×1e6×2/1e6。",
    "reading": "research/operator-fusion-budget.md"
  },
  {
    "track": "L04",
    "id": "Q82",
    "prompt": "65536寄存器，256线程/block，64寄存器/线程，仅寄存器约束允许多少block？",
    "answer": 4,
    "unit": "块",
    "tolerance": 0,
    "explanation": "floor(65536/(256×64))。",
    "reading": "research/gpu-execution-occupancy.md"
  },
  {
    "track": "L04",
    "id": "Q83",
    "prompt": "驻留1024线程，上限2048，教学占用率百分比？",
    "answer": 50,
    "unit": "%",
    "tolerance": 0,
    "explanation": "1024/2048×100。",
    "reading": "research/gpu-execution-occupancy.md"
  },
  {
    "track": "L04",
    "id": "Q84",
    "prompt": "32个连续FP32地址，32B sector且起始对齐，覆盖多少sector？",
    "answer": 4,
    "unit": "个",
    "tolerance": 0,
    "explanation": "32×4/32。",
    "reading": "research/gpu-execution-occupancy.md"
  },
  {
    "track": "L04",
    "id": "Q85",
    "prompt": "32线程每线程stride=32B，各读4B且对齐，覆盖多少32B sector？",
    "answer": 32,
    "unit": "个",
    "tolerance": 0,
    "explanation": "每线程独立sector。",
    "reading": "research/gpu-execution-occupancy.md"
  },
  {
    "track": "L04",
    "id": "Q86",
    "prompt": "16×16阵列、1GHz、2 FLOP/MAC，理想峰值？",
    "answer": 512,
    "unit": "GFLOP/s",
    "tolerance": 0.001,
    "explanation": "2×256×1GHz。",
    "reading": "research/heterogeneous-dataflow.md"
  },
  {
    "track": "L04",
    "id": "Q87",
    "prompt": "8×8单tile填入16×16阵列，空间利用率？",
    "answer": 25,
    "unit": "%",
    "tolerance": 0,
    "explanation": "64/256×100。",
    "reading": "research/heterogeneous-dataflow.md"
  },
  {
    "track": "L04",
    "id": "Q88",
    "prompt": "8 rank ring all-reduce，逻辑缓冲8GB，每rank发送量？",
    "answer": 14,
    "unit": "GB",
    "tolerance": 0.001,
    "explanation": "2×7/8×8。",
    "reading": "research/collective-topology.md"
  },
  {
    "track": "L04",
    "id": "Q89",
    "prompt": "每rank发送14GB，有效40GB/s，忽略延迟耗时？",
    "answer": 0.35,
    "unit": "s",
    "tolerance": 0.001,
    "explanation": "14/40。",
    "reading": "research/collective-topology.md"
  },
  {
    "track": "L04",
    "id": "Q90",
    "prompt": "8 rank ring all-reduce阶段数？",
    "answer": 14,
    "unit": "阶段",
    "tolerance": 0,
    "explanation": "2×(8−1)。",
    "reading": "research/collective-topology.md"
  },
  {
    "track": "L04",
    "id": "Q91",
    "prompt": "14阶段、每阶段启动延迟5μs，延迟分量？",
    "answer": 70,
    "unit": "μs",
    "tolerance": 0,
    "explanation": "14×5。",
    "reading": "research/collective-topology.md"
  },
  {
    "track": "L04",
    "id": "Q92",
    "prompt": "8序列每40ms各生成1Token，系统吞吐？",
    "answer": 200,
    "unit": "Token/s",
    "tolerance": 0.001,
    "explanation": "8/0.04。",
    "reading": "research/serving-scheduler-tradeoffs.md"
  },
  {
    "track": "L04",
    "id": "Q93",
    "prompt": "16序列每70ms各生成1Token，系统吞吐？",
    "answer": 228.57142857142856,
    "unit": "Token/s",
    "tolerance": 0.01,
    "explanation": "16/0.07。",
    "reading": "research/serving-scheduler-tradeoffs.md"
  },
  {
    "track": "L04",
    "id": "Q94",
    "prompt": "每序列同步步耗时70ms，单序列吞吐？",
    "answer": 14.285714285714285,
    "unit": "Token/s",
    "tolerance": 0.01,
    "explanation": "1/0.07。",
    "reading": "research/serving-scheduler-tradeoffs.md"
  },
  {
    "track": "L05",
    "id": "Q95",
    "prompt": "4卡实例$12/h，等效每卡小时算术分摊？",
    "answer": 3,
    "unit": "USD/GPU-hour",
    "tolerance": 0.001,
    "explanation": "12/4，非单卡报价。",
    "reading": "research/procurement-normalization.md"
  },
  {
    "track": "L05",
    "id": "Q96",
    "prompt": "实例$12/h，1000有效输出Token/s，满利用每百万输出Token成本？",
    "answer": 3.3333333333333335,
    "unit": "USD",
    "tolerance": 0.001,
    "explanation": "12/(3600×1000)×1e6。",
    "reading": "research/procurement-normalization.md"
  },
  {
    "track": "L05",
    "id": "Q97",
    "prompt": "相同实例全时付费，50%有效运行，平均有效输出500Token/s，每百万成本？",
    "answer": 6.666666666666667,
    "unit": "USD",
    "tolerance": 0.001,
    "explanation": "12/(3600×500)×1e6。",
    "reading": "research/procurement-normalization.md"
  },
  {
    "track": "L05",
    "id": "Q98",
    "prompt": "采购30万、部署5万、三年维护9万，不含其他项，合计？",
    "answer": 44,
    "unit": "万元",
    "tolerance": 0,
    "explanation": "30+5+9。",
    "reading": "research/supply-chain-risk-evidence.md"
  },
  {
    "track": "L05",
    "id": "Q99",
    "prompt": "采购25万、部署8万、三年维护12万，不含其他项，合计？",
    "answer": 45,
    "unit": "万元",
    "tolerance": 0,
    "explanation": "25+8+12。",
    "reading": "research/supply-chain-risk-evidence.md"
  },
  {
    "track": "L05",
    "id": "Q100",
    "prompt": "A总成本44万，B45万，B比A多？",
    "answer": 1,
    "unit": "万元",
    "tolerance": 0,
    "explanation": "45−44。",
    "reading": "research/supply-chain-risk-evidence.md"
  },
  {
    "track": "L05",
    "id": "Q101",
    "prompt": "8B参数INT4纯payload，十进制GB？",
    "answer": 4,
    "unit": "GB",
    "tolerance": 0,
    "explanation": "8×0.5。",
    "reading": "research/quantization-block-overhead.md"
  },
  {
    "track": "L05",
    "id": "Q102",
    "prompt": "每Token KV 131072B、8序列×8192，多少GiB？",
    "answer": 8,
    "unit": "GiB",
    "tolerance": 0.001,
    "explanation": "131072×65536/2^30。",
    "reading": "research/attention-shape-derivation.md"
  },
  {
    "track": "L05",
    "id": "Q103",
    "prompt": "IT负载12kW、PUE 1.25、运行100h，设施用电？",
    "answer": 1500,
    "unit": "kWh",
    "tolerance": 0,
    "explanation": "12×1.25×100。",
    "reading": "research/rack-power-redundancy.md"
  },
  {
    "track": "L05",
    "id": "Q104",
    "prompt": "服务系统200有效输出Token/s，持续1800秒，输出总量？",
    "answer": 360000,
    "unit": "Token",
    "tolerance": 0,
    "explanation": "200×1800。",
    "reading": "research/serving-scheduler-tradeoffs.md"
  },
  {
    "track": "L05",
    "id": "Q105",
    "prompt": "四个副本中两个处于同一故障域，该域失效，假设其他均正常，剩余多少？",
    "answer": 2,
    "unit": "副本",
    "tolerance": 0,
    "explanation": "4−2，仍需真实服务验证。",
    "reading": "research/availability-failure-domain.md"
  },
  {
    "track": "L05",
    "id": "Q106",
    "prompt": "400Gb/s链路，理论单方向字节速率？",
    "answer": 50,
    "unit": "GB/s",
    "tolerance": 0,
    "explanation": "400/8。",
    "reading": "research/memory-channel-budget.md"
  },
  {
    "track": "L05",
    "id": "Q107",
    "prompt": "有效带宽40GB/s，传输12GB纯数据时间？",
    "answer": 0.3,
    "unit": "s",
    "tolerance": 0.001,
    "explanation": "12/40。",
    "reading": "research/memory-channel-budget.md"
  },
  {
    "track": "L06",
    "id": "Q108",
    "prompt": "Poisson模型D=0.2/cm²，面积4cm²，良率百分比？",
    "answer": 44.932896411722155,
    "unit": "%",
    "tolerance": 0.01,
    "explanation": "exp(−0.8)×100。",
    "reading": "research/chiplet-yield-economics.md"
  },
  {
    "track": "L06",
    "id": "Q109",
    "prompt": "Poisson模型D=0.2/cm²，单芯粒面积2cm²，良率百分比？",
    "answer": 67.03200460356393,
    "unit": "%",
    "tolerance": 0.01,
    "explanation": "exp(−0.4)×100。",
    "reading": "research/chiplet-yield-economics.md"
  },
  {
    "track": "L06",
    "id": "Q110",
    "prompt": "500MHz时钟周期？",
    "answer": 2,
    "unit": "ns",
    "tolerance": 0.001,
    "explanation": "1/500MHz=2ns。",
    "reading": "research/timing-verification.md"
  },
  {
    "track": "L06",
    "id": "Q111",
    "prompt": "周期2ns，tcq=.15、逻辑1.5、setup=.1、不确定性=.15ns，setup余量？",
    "answer": 0.1,
    "unit": "ns",
    "tolerance": 0.001,
    "explanation": "2−1.9。",
    "reading": "research/timing-verification.md"
  },
  {
    "track": "L06",
    "id": "Q112",
    "prompt": "前题逻辑路径增加0.2ns，setup余量（允许负数）？",
    "answer": -0.1,
    "unit": "ns",
    "tolerance": 0.001,
    "explanation": "0.1−0.2。",
    "reading": "research/timing-verification.md"
  },
  {
    "track": "L06",
    "id": "Q113",
    "prompt": "A=[10,12,11]ms，B=[9,11,10]ms，配对B−A均值？",
    "answer": -1,
    "unit": "ms",
    "tolerance": 0.001,
    "explanation": "每对均−1。",
    "reading": "research/experiment-confounders.md"
  },
  {
    "track": "L06",
    "id": "Q114",
    "prompt": "三对差值[-1,0,1]ms，样本标准差？",
    "answer": 1,
    "unit": "ms",
    "tolerance": 0.001,
    "explanation": "sqrt((1+0+1)/(3−1))。",
    "reading": "research/experiment-confounders.md"
  },
  {
    "track": "L06",
    "id": "Q115",
    "prompt": "20样本19个100ms、1个2000ms，nearest-rank P95？",
    "answer": 100,
    "unit": "ms",
    "tolerance": 0,
    "explanation": "第ceil(19)=19个。",
    "reading": "research/latency-distribution.md"
  },
  {
    "track": "L06",
    "id": "Q116",
    "prompt": "二项预测p=0.9、真实y=0，Brier？",
    "answer": 0.81,
    "unit": "数值",
    "tolerance": 0.001,
    "explanation": "(0.9−0)²。",
    "reading": "research/loss-and-generalization.md"
  },
  {
    "track": "L06",
    "id": "Q117",
    "prompt": "相关A,C,D，排序B,C,E,A,D，Recall@3百分比？",
    "answer": 33.333333333333336,
    "unit": "%",
    "tolerance": 0.01,
    "explanation": "1/3×100。",
    "reading": "research/retrieval-ranking-evaluation.md"
  },
  {
    "track": "L06",
    "id": "Q118",
    "prompt": "同一排名首相关C位于第2位，倒数排名？",
    "answer": 0.5,
    "unit": "数值",
    "tolerance": 0.001,
    "explanation": "1/2。",
    "reading": "research/retrieval-ranking-evaluation.md"
  },
  {
    "track": "L06",
    "id": "Q119",
    "prompt": "未融合10MB、融合6MB，流量下降百分比？",
    "answer": 40,
    "unit": "%",
    "tolerance": 0,
    "explanation": "(10−6)/10×100。",
    "reading": "research/operator-fusion-budget.md"
  },
  {
    "track": "L06",
    "id": "Q120",
    "prompt": "diag(1,0.001)x=(1,0.0011)，x第二分量？",
    "answer": 1.1,
    "unit": "数值",
    "tolerance": 0.001,
    "explanation": "0.0011/0.001。",
    "reading": "research/matrix-conditioning.md"
  },
  {
    "track": "L07",
    "id": "Q121",
    "prompt": "全年8760小时，99.9%可用对应理想不可用小时？",
    "answer": 8.76,
    "unit": "h",
    "tolerance": 0.001,
    "explanation": "8760×0.001，SLA口径另核。",
    "reading": "research/availability-failure-domain.md"
  },
  {
    "track": "L07",
    "id": "Q122",
    "prompt": "独立双副本99.99%与共享服务99%串联，理想可用性百分比？",
    "answer": 98.9901,
    "unit": "%",
    "tolerance": 0.001,
    "explanation": "相乘。",
    "reading": "research/availability-failure-domain.md"
  },
  {
    "track": "L07",
    "id": "Q123",
    "prompt": "设施功率15kW、IT输入12kW，PUE？",
    "answer": 1.25,
    "unit": "倍",
    "tolerance": 0.001,
    "explanation": "15/12。",
    "reading": "research/rack-power-redundancy.md"
  },
  {
    "track": "L07",
    "id": "Q124",
    "prompt": "设施持续15kW，24小时用电？",
    "answer": 360,
    "unit": "kWh",
    "tolerance": 0,
    "explanation": "15×24。",
    "reading": "research/rack-power-redundancy.md"
  },
  {
    "track": "L07",
    "id": "Q125",
    "prompt": "采购30万、部署5万、维护9万、残值4万，情景总成本？",
    "answer": 40,
    "unit": "万元",
    "tolerance": 0,
    "explanation": "30+5+9−4。",
    "reading": "research/supply-chain-risk-evidence.md"
  },
  {
    "track": "L07",
    "id": "Q126",
    "prompt": "A总成本40万、B42万，B相对A高百分比？",
    "answer": 5,
    "unit": "%",
    "tolerance": 0,
    "explanation": "(42−40)/40×100。",
    "reading": "research/supply-chain-risk-evidence.md"
  },
  {
    "track": "L07",
    "id": "Q127",
    "prompt": "$12/h实例每月运行100h，不计其他费用，费用？",
    "answer": 1200,
    "unit": "USD",
    "tolerance": 0,
    "explanation": "12×100。",
    "reading": "research/procurement-normalization.md"
  },
  {
    "track": "L07",
    "id": "Q128",
    "prompt": "假设GPU计费$3/h、4卡、100h，总GPU费用？",
    "answer": 1200,
    "unit": "USD",
    "tolerance": 0,
    "explanation": "3×4×100；与实例并非必然等价。",
    "reading": "research/procurement-normalization.md"
  },
  {
    "track": "L07",
    "id": "Q129",
    "prompt": "1000请求，成功980个，成功率百分比？",
    "answer": 98,
    "unit": "%",
    "tolerance": 0,
    "explanation": "980/1000×100。",
    "reading": "research/latency-distribution.md"
  },
  {
    "track": "L07",
    "id": "Q130",
    "prompt": "固定100个查询，80个符合质量标准，通过率？",
    "answer": 80,
    "unit": "%",
    "tolerance": 0,
    "explanation": "80/100；安全门禁另判。",
    "reading": "research/retrieval-ranking-evaluation.md"
  },
  {
    "track": "L07",
    "id": "Q131",
    "prompt": "200Token/s情景提升至250Token/s，吞吐增幅？",
    "answer": 25,
    "unit": "%",
    "tolerance": 0,
    "explanation": "(250−200)/200×100，不代表延迟改善。",
    "reading": "research/serving-scheduler-tradeoffs.md"
  },
  {
    "track": "L07",
    "id": "Q132",
    "prompt": "假设晶圆成本10000，gross dies=100，良率50%，每良品裸片理论成本？",
    "answer": 200,
    "unit": "货币单位",
    "tolerance": 0,
    "explanation": "10000/(100×0.5)，封装另计。",
    "reading": "research/chiplet-yield-economics.md"
  },
  {
    "track": "L07",
    "id": "Q133",
    "prompt": "三年总成本44万元，其中维护9万元，维护占比百分比？",
    "answer": 20.454545454545457,
    "unit": "%",
    "tolerance": 0.01,
    "explanation": "9/44×100。",
    "reading": "research/supply-chain-risk-evidence.md"
  }
];
