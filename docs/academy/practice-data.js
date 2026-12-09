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
  }
];
