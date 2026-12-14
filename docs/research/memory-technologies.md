# RES-0007 HBM、GDDR、LPDDR 与内存带宽

状态：M3 候审教材，未独立审核、未实测。所有数字要么由本仓库计算器算出（命令见“计算案例”），要么引自下列原始资料；未引用的数字一律不写。

原始资料：

- Micron，《Micron's HBM3E: Powering the future of AI with high-bandwidth memory》（my.micron.com，2026-12-08 阅读）：HBM3E 8-high 24 GB、12-high 36 GB，每 placement 带宽超过 1.2 TB/s，引脚速率高于 9.2 Gb/s，16 个独立通道；24 GB 8-high 版 2024 年 2 月量产，随 NVIDIA H200 出货。
- JEDEC，《JEDEC and Industry Leaders Collaborate to Release JESD270-4 HBM4 Standard》（jedec.org，2025-04-16）：HBM4 传输速率最高 8 Gb/s、2048 位接口、每 stack 带宽最高 2 TB/s；独立通道数从 HBM3 的 16 翻倍到 32（每通道 2 个伪通道）；支持 4/8/12/16-high、24 Gb 或 32 Gb 裸片，最高 64 GB/stack。
- JEDEC，《JEDEC Publishes GDDR7 Graphics Memory Standard》（jedec.org，2024-03-05）：JESD239 GDDR7，每器件带宽最高 192 GB/s，是 GDDR6 的两倍；首个采用脉冲幅度调制（PAM）接口的 JEDEC 标准 DRAM，PAM3 以 3 个电平（+1、0、−1）在 2 个周期传 3 bit，传统 NRZ 在 2 个周期传 2 bit；支持 16–32 Gbit 密度与 2-Channel 模式。
- JEDEC JESD209-5B，LPDDR5/5X 标准（2021-07-28 发布；Tom's Hardware 与 Wikipedia 引 JEDEC 公告，2026-12-08 阅读）：LPDDR5X 为 LPDDR5 的扩展，最高数据率从 6,400 MT/s 提到 8,533 MT/s。
- NVIDIA，H100 产品页（nvidia.com/en-us/data-center/h100/，2026-12-08 阅读）：H100 SXM 80 GB HBM3、3.35 TB/s；H100 NVL 94 GB、3.9 TB/s。
- AMD，Instinct MI300X 数据表（amd.com，2026-12-08 阅读）：192 GB HBM3、峰值理论带宽 5.3 TB/s；脚注给出算法：8,192 位接口 × 5.2 Gbps ÷ 8 = 5.325 TB/s。
- NVIDIA，DGX B200 规格页（nvidia.com/en-us/data-center/dgx-b200/，2026-12-08 阅读）与 HGX 参考架构组件页（docs.nvidia.com/enterprise-reference-architectures/hgx-ai-factory-h100-h200-b200/latest/components.html）：B200 SXM 每卡 180 GB HBM3e、带宽最高 8 TB/s（8 卡合计 1,440 GB、64 TB/s）；H200 SXM 每卡 141 GB、4.8 TB/s。
- NVIDIA，DGX Spark 硬件概览（docs.nvidia.com/dgx/dgx-spark/hardware.html，SRC-0028）：128 GB 统一内存，官方标称带宽 273 GB/s。

## 学习目标

能说出 HBM、GDDR、LPDDR 各自为谁设计（宽接口近处堆叠、窄接口远处高速、低功耗移动）；能用“接口宽度 × 引脚速率 ÷ 8”验算任意一款内存的峰值带宽；能解释为什么同一代 HBM 在不同卡上带宽不同（stack 数与引脚速率都变）；能把内存带宽换算成解码时延下界，并说出标称带宽与可达带宽的区别。前置：RES-0001（Roofline）、RES-0002（量化）。

## 原理

内存带宽的算术只有一行：峰值带宽 = 接口宽度（位）× 每引脚数据率 ÷ 8。三类内存的区别在于这行算式里哪一项被推到极限：

- **HBM**把宽度推到极限：1024 位/stack（HBM4 为 2048 位），用硅中介层（interposer）把 DRAM stack 贴在计算 die 旁边，短距离换宽接口；代价是封装复杂、容量按 stack 数算。HBM3E 每 stack 1024 位 × 约 9.2 Gb/s ≈ 1.2 TB/s；一张卡的带宽是 stack 数的倍数：H100 SXM 5 个 stack 约 3.35 TB/s，MI300X 8 个 stack 5.3 TB/s，B200 8 个 stack 8 TB/s。
- **GDDR**把引脚速率推到极限：32 位/器件的窄接口，靠 PAM3/PAM4 等信号调制在单个引脚上塞更多 bit。GDDR7 的 PAM3 用 3 个电平在 2 个周期传 3 bit，比 NRZ 的 2 bit 多 50%，JEDEC 上限 192 GB/s/器件（对应 48 Gb/s/引脚）。GDDR 贴在 PCB 上、离 die 较远，适合消费级显卡，不适合需要 TB/s 级带宽的 AI 加速卡。
- **LPDDR**把功耗推到最低：低压 I/O、短走线、与 SoC 共封装（PoP），数据率上限远低于 HBM/GDDR，但每 bit 能耗最低。LPDDR5X 8,533 MT/s 在 64 位总线上约 68 GB/s——与 HBM 差两个数量级，却是手机与 DGX Spark 这类统一内存设备的选择：Spark 的 128 GB LPDDR5x 以 273 GB/s 服务整机，带宽天花板直接决定了它的解码时延下界（案例五）。

三个易错点：第一，厂商的 TB/s 是十进制（10¹² 字节/秒），与 GiB 换算差 7.4%，本仓库计算器同时输出 GB 与 GiB，引用时注明单位；第二，“每 stack 带宽”不是“整卡带宽”，HBM3E 的 1.2 TB/s 要乘 stack 数；第三，峰值带宽是引脚速率的理论值，真实访存有效率受行命中、刷新、bank 冲突影响，可达带宽低于峰值——选择器用 0.7 的可达系数正是为此留的口子，未经实测不得把峰值当有效值。

## 计算案例

### 案例一：HBM3E 单 stack 带宽（算术，输入引自 Micron）

1024 位 × 9.2 Gb/s ÷ 8 = 1,177.6 GB/s ≈ 1.18 TB/s。Micron 标称“超过 1.2 TB/s”对应引脚速率高于 9.375 Gb/s（1024 × 9.375 ÷ 8 = 1,200 GB/s），与其“高于 9.2 Gb/s”的表述一致——两个数字拼起来才能成立，单独看任何一个都会算错。

### 案例二：MI300X 带宽验算（算术，输入与脚注均引自 AMD 数据表）

8,192 位 × 5.2 Gbps ÷ 8 = 5,324.8 GB/s = 5.3248 TB/s，与 AMD 标称的 5.3 TB/s（脚注 5.325 TB/s）一致。注意 8,192 位 = 8 个 HBM stack × 1024 位，单 stack 为 665.6 GB/s。

### 案例三：HBM4 与 GDDR7 的上限（算术，输入引自 JEDEC）

HBM4：2048 位 × 8 Gb/s ÷ 8 = 2,048 GB/s = 2 TB/s/stack（JESD270-4，2025-04-16）。GDDR7：32 位 × 48 Gb/s ÷ 8 = 192 GB/s/器件（JESD239 上限；48 Gb/s 是由 192 GB/s 反推的引脚速率上限，不是某款量产芯片的速率）。

### 案例四：LPDDR5X 的手机级带宽（算术，输入引自 JEDEC JESD209-5B）

64 位总线 × 8,533 MT/s ÷ 8 = 68,264 MB/s ≈ 68.3 GB/s。同一公式下 LPDDR5（6,400 MT/s）为 51.2 GB/s，LPDDR5X 快约 33%。

### 案例五：带宽换算成解码时延下界（由本仓库计算器与选择器算出，非硬件实测）

```bash
python3 tools/capacity.py weights --params 7000000000 --dtype bf16
# {"bytes": 14000000000, "GB": 14.0, ...}
python3 tools/capacity.py weights --params 70000000000 --dtype fp8
# {"bytes": 70000000000, "GB": 70.0, ...}
python3 -c "import sys; sys.path.insert(0, 'tools'); from capacity import WeightSpec, KVSpec; from selector import GPUCandidate, Workload, evaluate; c = GPUCandidate(name='DGX-Spark', peak_tflops=500.0, bandwidth_tbps=0.273, vram_bytes=128_000_000_000, price_per_hour_usd=0.0); w = Workload(weight=WeightSpec(params=7_000_000_000, dtype='bf16'), kv=KVSpec(layers=28, family='gqa', kv_heads=4, q_heads=28, head_dim=128, dtype='bf16'), batch=1, seq_len=4096, slo_tpot_ms=50.0); print(evaluate(c, w)['verdict'])"   # SLO 50 ms 判 INFEASIBLE--bound（51.28/73.26 ms）；SLO 改为 60.0 时判 UNDECIDABLE
```

7B BF16 权重 14 GB。在 DGX Spark（273 GB/s）上，单序列解码 TPOT 带宽下界为 14 GB ÷ 273 GB/s = 51.28 ms/token；选择器在 SLO 50 ms 时判 INFEASIBLE--bound（下界 51.28 ms 已超 SLO），SLO 60 ms 时判 UNDECIDABLE（峰值 51.28 ms 通过、0.7 可达带宽下 73.26 ms 不通过）。同一模型 FP8（7 GB）在 H100 SXM（3.35 TB/s）上为 2.09 ms/token。带宽差 12.3 倍，时延下界同比例差 12.3 倍——这就是简化带宽模型中的一个重要选型杠杆。

容量对照：70B 模型 BF16 权重 140 GB，单卡 80 GB 装不下；FP8 70 GB 装得下，但要留 KV 与预留（RES-0008 展开）。H200 的 141 GB 相对 H100 的 80 GB，容量为 1.76 倍（141 ÷ 80），带宽 4.8 对 3.35 TB/s 为 1.43 倍——容量与带宽不是同比例增长的，选卡要分开算。

## 工程价值

- 验算任何“TB/s”先问宽度与速率：厂商只给总量时，用 stack 数或器件数反推单 stack/单器件速率，与 JEDEC 上限对照，超上限的数字直接判假。
- 解码选型看带宽，容量选型看 stack 数 × 单 stack 容量：HBM 世代升级同时改宽度、速率与堆叠高度，三者要分开记（HBM4 的 2 TB/s 来自宽度翻倍，速率仍是 8 Gb/s）。
- 统一内存设备（Spark）没有 HBM，273 GB/s 就是全部家当：7B BF16 的 51 ms 下界不是调优能绕过的，降精度（FP8/FP4）或缩短权重流量才是正路。
- 引用带宽数字必须注明十进制/二进制单位与“峰值/可达”：本仓库计算器输出 GB 与 GiB 双列，写报告时只取其一并注明。

## 考核

1. HBM3E 单 stack 带宽 1.2 TB/s 是怎么算出来的？答：1024 位 × 约 9.4 Gb/s ÷ 8；Micron 标称“>1.2 TB/s”要求引脚速率高于 9.375 Gb/s。
2. MI300X 的 5.3 TB/s 对应多少个 HBM stack、单 stack 多少？答：8 个 stack；8,192 位 × 5.2 Gbps ÷ 8 = 5,324.8 GB/s，单 stack 665.6 GB/s。
3. 为什么 GDDR7 每器件只有 192 GB/s，却用在高端显卡上？答：GDDR 靠引脚速率（PAM3、48 Gb/s 上限）而非宽度；显卡用多个器件并联拼总带宽，且功耗与成本结构不同于 HBM。
4. 7B BF16 在 DGX Spark 上的解码 TPOT 下界是多少？它说明什么？答：14 GB ÷ 273 GB/s = 51.28 ms/token；说明统一内存的带宽天花板直接卡住单序列时延，SLO 50 ms 在该设备上连在该假设下不满足目标。

## 已知边界

本教材不包含任何硬件实测：全部带宽是厂商峰值理论值，可达带宽未测；选择器的 0.7 可达系数是假设，不是测量结果。HBM3 的 JEDEC 上限（JESD238，6.4 Gb/s/引脚、819 GB/s/stack）未在本轮重读原文，文中未引用该组数字。GDDR6X 的 PAM4 速率、LPDDR6（JESD209-6，2025-07-09 发布）未纳入——前者无 JEDEC 标准文本可引，后者本轮未读原文。H200 的 141 GB 与 B200 的 180 GB 取自 NVIDIA 参考架构页，与早期二手资料的 144 GB / 192 GB 说法不同，以 NVIDIA 官方页为准。

资料索引：SRC-0014（IEEE IRDS 2024，路线图背景）、SRC-0028（DGX Spark 硬件概览）。
