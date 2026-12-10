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
  }
];
