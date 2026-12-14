# 全球厂商研究（候审）

状态 M3。本页只写 2026-12-09 核对过的事实；未核对的写未知，不编造。
本页厂商定位与产品规格以本仓库硬件统一目录为准，产品后括号为目录编号；
厂商官网来源见仓库 sources/registry.json（已登记的用 SRC 编号，新来源见
evidence-muse006-t5/sources-to-register.json）。

## 商用加速器厂商

### NVIDIA（美国）

- 定位：GPU 与 AI 系统厂商，产品线覆盖数据中心训练/推理、桌面开发机与
  消费级显卡；软件栈 CUDA 是本仓库多数推理引擎的默认后端。
- 本仓库已收录产品：H100 SXM（HW-NVIDIA-H100-SXM）、H200 SXM
  （HW-NVIDIA-H200-SXM）、B200 SXM（HW-NVIDIA-B200-SXM）、H100 PCIe 80GB
  （HW-0023）、A100 80GB（HW-0001）、L40S（HW-0002）、L4（HW-0024）、
  A10（HW-0025）、RTX 6000 Ada（HW-0026）、RTX A6000（HW-0028）、
  RTX 4090（HW-0003）、T4（HW-0004）、V100 SXM 32GB（HW-0005）、
  A30（HW-0047）、DGX Spark（HW-NVIDIA-DGX-SPARK）、Grace CPU
  （HW-0006）、Jetson AGX Orin 64GB（HW-0027）。
- 商业模式：硬件销售、DGX 整机系统、NVIDIA AI Enterprise 软件订阅、
  云服务合作。DGX Spark 128GB 创始版 2025-10-15 上市价 3,999 美元；
  2026-02-23 创始版建议价上调至 4,699 美元（NVIDIA 开发者论坛帖子，
  经多家第三方报道核对）；2026-10-02 NVIDIA 宣布 64GB OEM 专供配置，
  2026-10-23 起售，起价 4,999 美元（NVIDIA 官方博客，经多家第三方报道
  核对）；NVIDIA 未在其产品页公布 128GB 机型的当前售价，采购前须向
  渠道实时询价。详见 [可核验的价格资料](pricing.md)。
- 下一代：Rubin 平台采用 HBM4，每 GPU 288GB（第三方行业报道，2026-12-09
  核对；NVIDIA 未在本轮核实中披露 Rubin 的 HBM 供应商分配）。
- 供应链地位：多家第三方分析称 NVIDIA 占用 TSMC CoWoS 先进封装产能
  五成以上（不同来源口径为“五成以上”至“七成以上”，见
  [产业链与供应链](supply-chain.md)）。
- 未知：NVIDIA 未公开单卡 H100/B200 的官方标价；DGX Spark 128GB 当前
  实际成交价无 NVIDIA 官方来源。

### AMD（美国）

- 定位：CPU 与 GPU 厂商，数据中心产品线为 Instinct 加速器与 EPYC 处理器；
  软件栈 ROCm 为开源 CUDA 替代方案。
- 本仓库已收录产品：MI300X（HW-AMD-MI300X）、MI325X（HW-0007）、
  MI300A（HW-0030）、MI100（HW-0031）、MI250X（HW-0008）、MI210
  （HW-0009）、EPYC 9965（HW-0010）、EPYC 9654（HW-0032）、
  RX 7900 XTX（HW-AMD-RX7900XTX）。
- 软件：ROCm 10.2.0 发布于 2026-12-02，官方支持 PyTorch 2.15、
  JAX 0.11.2、vLLM 0.32.0、SGLang 0.5.21（第三方核查记录，2026-12-09；
  注意 vLLM 最新版本已为 0.34.0，见 [软件生态](software-ecosystem.md)）。
- 下一代：MI450 采用 HBM4，每 GPU 432GB（第三方行业报道，2026-12-09
  核对）；MI355X 在 MLPerf Inference v6.0 的 Llama 2 70B 测试中达到
  B300 吞吐的 92–104%（第三方报道，未独立核对 MLPerf 原始结果）。
- 未知：MI350/MI355X/MI400 系列的官方规格与售价未在本轮核对；
  ROCm 在具体模型上的实测性能未在本轮验证。

### Intel（美国）

- 定位：CPU 厂商，AI 加速器产品线为 Gaudi 系列，GPU 产品线为
  Max 系列与 Arc 系列；软件栈 oneAPI。
- 本仓库已收录产品：Gaudi 2（HW-0011）、Gaudi 3（HW-INTEL-GAUDI3）、
  Max 1550（HW-0012）、Xeon 6 6980P（HW-0013）、Xeon Max 9480
  （HW-0033）、Arc A770 16GB（HW-0034）。
- Gaudi 3 于 2024 年发布（Intel 新闻稿，SRC-0035）。
- 未知：Gaudi 3 之后的加速器路线、Gaudi 系列当前售价与供货状态
  未在本轮核对；Max 1550 的 839 TFLOPS 算力仍待 Intel ARK 复核
  （见硬件数据库缺口）。

### Google（美国）

- 定位：云厂商与自研 TPU 厂商；TPU 只租不卖，通过 Google Cloud
  按芯片小时计费。
- 本仓库已收录产品：TPU v5p（HW-0037）、TPU v4（HW-0038）、
  TPU v6e（HW-0046）。
- Ironwood（TPU 7x）于 2026-03-31 起正式可用，每芯片 192 GiB HBM，
  美国区按需价 12.00 美元/芯片小时（多家第三方核对 Google Cloud
  价目，2026-12-04 至 2026-12-08）。TPU 8t 与 8i 于 2026-04 宣布，
  截至 2026-12-09 仍为“即将推出”，价目表上无价格。
- TPU 按需价（美国区，2026-12-09 核对）：v5e 1.20、v6e 2.70、
  v5p 4.20、Ironwood 12.00 美元/芯片小时；三年承诺约降 55%。
  详见 [可核验的价格资料](pricing.md)。
- 未知：TPU 各代的芯片功耗、FP8 峰值等部分规格未在 Google 文档中
  公布；TPU 8t/8i 的上市时间与价格未知。

### AWS（美国）

- 定位：云厂商与自研芯片厂商；Trainium（训练）与 Inferentia
  （推理）通过 EC2 提供，未见独立硬件销售渠道。
- 本仓库已收录产品：Trainium2（HW-0039）、Inferentia2（HW-0040）、
  Graviton4（HW-0042）。
- EC2 p5.48xlarge（8×H100 SXM）在 us-east-1 的 Linux 按需价为
  55.04 美元/小时（AWS 价目，经多家第三方镜像核对，2026-11-18 至
  2026-12-07）；单卡等效 6.88 美元/GPU 小时（55.04÷8 的算术值，
  不是 AWS 的单独标价）。
- 未知：Trainium2/Inferentia2 的独立售价不存在公开来源；
  p5e/p5en 机型的 AWS 价目未在标准定价页直接列出。

### Apple（美国）

- 定位：消费电子厂商，自研 Apple Silicon 仅用于自家设备，
  不对外销售芯片。
- 本仓库已收录产品：M4（HW-0015）、M4 Max（HW-0014）、
  M3 Max（HW-0029）。
- 统一内存架构：CPU 与 GPU 共享同一内存池，M4 Max 最高 128GB
  统一内存的说法未在本轮核实——本仓库记录为 M4 Max 128GB
  （HW-0014），以硬件数据库为准；M3 Max 统一内存最高 128GB
  （HW-0029）。
- 未知：Apple 未公布芯片级算力标价；M 系列芯片的 AI 推理实测
  性能未在本轮验证。

### 华为（中国）

- 定位：通信与计算厂商，自研昇腾（Ascend）加速器。
- 本仓库已收录产品：Ascend 910（HW-0043）、Ascend 910B（HW-0017）。
  两者均只有产品存在性证据：910B 全部规格字段为 null；910 仅 TDP
  310W 一项数值，其余规格字段为 null；均不计入有效规格档案
  （MUSE-004/005 结论）。
- 未知：910/910B 的算力、显存、带宽、售价均无本轮核实的公开来源；
  不写入任何数字。

### Meta（美国）

- 定位：互联网厂商，自研 MTIA 推理芯片仅供内部使用。
- 本仓库已收录产品：MTIA v2（HW-0041），仅 TDP 90W、PCIe Gen5、
  LPDDR5 三项非数值/部分证据，为薄记录。
- 未知：MTIA v2 的算力、显存、带宽与任何售价均无公开来源。

### Microsoft（美国）

- 定位：云厂商，自研 Maia 推理芯片仅供内部使用。
- 本仓库未收录 Maia 产品档案。第三方 HBM 需求估算中出现 Maia
  条目（2026 年约 0.02 EB），该估算未独立核实。
- 未知：Maia 的规格、代次与售价均无本轮核实的公开来源。

## 未覆盖厂商

以下厂商未在本轮核实，不写入任何断言，列入缺口台账：

- Cerebras、Groq、SambaNova、Graphcore、Untether AI、Tenstorrent、
  寒武纪（MLU370-S4 除外，HW-0018）、壁仞（BR100 除外，HW-0019，
  仅存在性证据）、摩尔线程（MTT S4000 HW-0020、MTT S2000 HW-0044）、
  沐曦（MetaX C500 HW-0045）、龙芯（3A6000 HW-0022）。
- 其中寒武纪、壁仞、摩尔线程、沐曦、龙芯的产品档案已在硬件数据库
  中，但多数只有存在性证据或部分规格，见硬件数据库缺口。

## 原始资料

- 硬件统一目录：`data/hardware.json`、`data/hardware/catalog.json`
  （本仓库，基线 bcbe883）。
- 厂商产品页：见 sources/registry.json（NVIDIA/AMD/Intel/Apple/
  华为产品页，SRC-0032 至 SRC-0076 等）。
- 新增来源：见 evidence-muse006-t5/sources-to-register.json
  （Lambda 定价页、OpenAI/Anthropic 定价页、TPU 价目核对、
  TSMC 与 HBM 行业报道、DGX Spark 价格报道）。

## 已知边界

- 本页不做厂商排名、不预测市场份额、不给采购推荐。
- 厂商路线与价格变化快；所有价格以 [可核验的价格资料](pricing.md)
  的核对日期为准，过期须重新核对。
- 考核：任选两家厂商，说明其产品在本仓库目录中的编号、软件栈、
  销售模式（硬件销售/只租不卖/仅内部使用）及至少一项未知项。
