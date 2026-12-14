# 硬件产品数据库（46 条，MUSE-005 扩充版）

状态：M3 候审数据，未独立审核、未实测。数据文件：`data/hardware.json`（46 条；另有 PR #8 的 `data/hardware/catalog.json` 7 条，全库 53 身份、51 个有效规格档案）。所有规格数字均引自厂商原始资料（产品页、数据表、白皮书），核对日期 2026-12-08；2026-12-09 T1 复核补入 BR100 厂商演示文稿规格，有效规格 50→51；无法确认的字段记为 `null`，不推测填充。算力均为**稠密**峰值（除非记录的 `notes` 中另有说明）；带宽单位为十进制 GB/s（1 GB/s = 10⁹ B/s）。

**去重修订（2026-12-08）**：与 ChatGPT P2 首批成果 PR #8（分支 `research/p2-r01-product-catalog`，未合并）去重，删除 6 条已由 PR #8 覆盖的产品（H100 SXM、H200、B200、GB10/DGX Spark、MI300X、Gaudi 3），按 CPU 产品体系、国产计算生态、历史硬件三个优先方向补入 6 条（V100 SXM 32GB、Apple M4、Intel Xeon 6 6980P、AMD EPYC 9965、Ampere Altra Q80-30、龙芯 3A6000）。PR #8 的第 7 条 AMD RX 7900 XTX 从未在本库清单中，无需处理。删除/替换明细见 `evidence-muse004/hardware-verification.log` 的去重附录。

## 产品一览

| ID | 厂商 | 产品 | 类别 | 架构 | 显存 | 带宽 (GB/s) | FP16 / BF16 / FP8 (TFLOPS) | TDP (W) | 发布 |
|---|---|---|---|---|---|---|---|---|---|
| HW-0001 | NVIDIA | A100 80GB | gpu | Ampere | 80 GB HBM2e | 2039 | 312 / 312 / — | 400 | 2020-05 |
| HW-0002 | NVIDIA | L40S | gpu | Ada Lovelace | 48 GB GDDR6 | 864 | 362 / 362 / 733 | 350 | 2023-08 |
| HW-0003 | NVIDIA | RTX 4090 | gpu | Ada Lovelace | 24 GB GDDR6X | 1008 | 330 / 330 / 661 | 450 | 2022-10 |
| HW-0004 | NVIDIA | T4 | gpu | Turing | 16 GB GDDR6 | 320 | 65 / — / — | 70 | 2018-09 |
| HW-0005 | NVIDIA | V100 SXM 32GB | gpu | Volta | 32 GB HBM2 | 900 | 125 / — / — | 300 | 2018-03 |
| HW-0006 | NVIDIA | Grace CPU (GH200) | cpu | NVIDIA Grace (Arm Neoverse V2) | 480 GB LPDDR5X（最大值） | 500 | — / — / — | — | 2023-05 |
| HW-0007 | AMD | MI325X | gpu | CDNA 3 | 256 GB HBM3E | 6000 | 1307.4 / 1307.4 / 2614.9 | 1000 | 2024-10 |
| HW-0008 | AMD | MI250X | gpu | CDNA 2 | 128 GB HBM2e | 3200 | 383 / 383 / — | 560 | 2021-11 |
| HW-0009 | AMD | MI210 | gpu | CDNA 2 | 64 GB HBM2e | 1600 | 181 / 181 / — | 300 | 2022-03 |
| HW-0010 | AMD | EPYC 9965 | cpu | Zen 5c | 6144 GB DDR5（最大值） | — | — / — / — | 500 | 2024-10 |
| HW-0011 | Intel | Gaudi 2 | accelerator | Gaudi 2 | 96 GB HBM2E | 2450 | — / 432 / 865 | 600 | 2022-05 |
| HW-0012 | Intel | Max 1550 | gpu | Xe-HPC | 128 GB HBM2E | — | 839 / 839 / — | 600 | 2023-01 |
| HW-0013 | Intel | Xeon 6 6980P | cpu | Granite Rapids | 3072 GB DDR5（最大值） | — | — / — / — | 500 | 2024-09 |
| HW-0014 | Apple | M4 Max | soc | Apple M4 | 128 GB 统一内存 | 546 | — / — / — | — | 2024-10 |
| HW-0015 | Apple | M4 | soc | Apple M4 | 32 GB 统一内存 | 120 | — / — / — | — | 2024-05 |
| HW-0016 | Ampere | Altra Q80-30 | cpu | Neoverse N1 | 4096 GB DDR4（最大值） | — | — / — / — | 210 | 2020-03 |
| HW-0017 | Huawei | Ascend 910B | accelerator | — | — | — | — / — / — | — | — |
| HW-0018 | Cambricon | MLU370-S4 | accelerator | MLUarch03 | 24 GB LPDDR5 | 307.2 | 72 / 72 / — | 75 | 2021-11 |
| HW-0019 | Biren | BR100 | accelerator | SPC | 64GB HBM2e | — | — / 1024 / — | 550 | 2022-08 |
| HW-0020 | Moore Threads | MTT S4000 | gpu | MUSA (3rd generation) | 48 GB | 768 | — / — / — | 450 | — |
| HW-0022 | Loongson | 3A6000 | cpu | LA664 | DDR4（容量未确认） | — | — / — / — | 80 | 2023-11 |
| HW-0023 | NVIDIA | H100 PCIe 80GB | gpu | Hopper | 80 GB HBM2e | 2000 | 756.5 / 756.5 / 1513 | 350 | 2022-03 |
| HW-0024 | NVIDIA | L4 | gpu | Ada Lovelace | 24 GB GDDR6 | 300 | 121 / 121 / 242.5 | 72 | 2023-03 |
| HW-0025 | NVIDIA | A10 | gpu | Ampere | 24 GB GDDR6 | 600 | 125 / 125 / — | 150 | 2021-04 |
| HW-0026 | NVIDIA | RTX 6000 Ada | gpu | Ada Lovelace | 48 GB GDDR6 | 960 | — / — / 728.5 | 300 | 2022-09 |
| HW-0027 | NVIDIA | Jetson AGX Orin 64GB | soc | Ampere | 64 GB LPDDR5 统一内存 | 204.8 | — / — / — | 60 | 2021-11 |
| HW-0028 | NVIDIA | RTX A6000 | gpu | Ampere | 48 GB GDDR6 | 768 | 154.85 / — / — | 300 | 2020-10 |
| HW-0029 | Apple | M3 Max | soc | Apple M3 | 128 GB 统一内存 | 400 | — / — / — | — | 2023-10 |
| HW-0030 | AMD | MI300A | gpu | CDNA 3 | 128 GB HBM3 | 5300 | 980.6 / 980.6 / 1960 | 550 | 2023-12-06 |
| HW-0031 | AMD | MI100 | gpu | CDNA | 32 GB HBM2 | 1200 | 184.6 / 92.3 / — | 300 | 2020-11-16 |
| HW-0032 | AMD | EPYC 9654 | cpu | Zen 4 | 6144 GB DDR5（最大值） | 460.8 | — / — / — | 360 | 2022-11-10 |
| HW-0033 | Intel | Xeon Max 9480 | cpu | Sapphire Rapids HBM | 4096 GB DDR5（最大值） | — | — / — / — | 350 | 2023-01 |
| HW-0034 | Intel | Arc A770 16GB | gpu | — | 16 GB | — | — / — / — | — | 2022-10 |
| HW-0035 | Fujitsu | A64FX | cpu | Armv8.2-A SVE | 32 GB HBM2（最大值） | 1024 | — / — / — | — | — |
| HW-0036 | Ampere | AmpereOne A192-32X | cpu | Ampere custom Arm v8.6+ | 4096 GB DDR5（最大值） | — | — / — / — | — | 2023-05 |
| HW-0037 | Google | TPU v5p | accelerator | — | 95 GB HBM | 2765 | — / 459 / 459 | — | — |
| HW-0038 | Google | TPU v4 | accelerator | — | 32 GB HBM2 | 1200 | — / 275 / — | — | — |
| HW-0039 | AWS | AWS Trainium2 | accelerator | NeuronCore-v3 | 96 GB HBM | 2900 | 667 / 667 / 1299 | — | — |
| HW-0040 | AWS | AWS Inferentia2 | accelerator | NeuronCore-v2 | 32 GB HBM | 820 | 190 / 190 / 190 | — | — |
| HW-0041 | Meta | Meta MTIA v2 | accelerator | — | LPDDR5（容量未确认） | — | — / — / — | 90 | — |
| HW-0042 | AWS | AWS Graviton4 | cpu | Arm Neoverse V2 | DDR5（容量未确认） | — | — / — / — | — | — |
| HW-0043 | Huawei | Ascend 910 | accelerator | — | — | — | 256 / — / — | 310 | 2019-08 |
| HW-0044 | Moore Threads | MTT S2000 | gpu | MUSA 1st Gen | 32 GB | — | — / — / — | 150 | 2022-03 |
| HW-0045 | MetaX | MetaX C500 | accelerator | — | 64 GB | — | — / — / — | 350 | — |
| HW-0046 | Google | Google TPU v6e | accelerator | — | 32 GB HBM | 1638 | — / 918 / — | — | — |
| HW-0047 | NVIDIA | NVIDIA A30 | gpu | Ampere | 24 GB HBM2 | 933 | 165 / 165 / — | 165 | 2021-04 |

“—”表示该字段为 `null`（未确认或厂商未发布该能力），不是 0。CPU 记录的显存容量为厂商标称的最大值（系统配置决定，非固定容量），见各记录 `notes`。

## 覆盖情况

- 厂商：NVIDIA 13 条、AMD 7 条、Intel 5 条、Apple 3 条、Google 3 条、AWS 3 条、Ampere 2 条、华为 2 条、摩尔线程 2 条、Fujitsu 1 条、Meta 1 条、寒武纪 1 条、壁仞 1 条、沐曦 1 条、龙芯 1 条。
- 类别：gpu 20、cpu 10、accelerator 12、soc 4。
- 架构覆盖：Dense 主流（Volta/Ampere/Ada/Hopper 前代与现役、CDNA 2/3、Xe-HPC、Gaudi）与 MoE 适用机型（大显存 HBM3/HBM3E 卡）；服务器 CPU 线新增 Granite Rapids、Zen 5c、Neoverse N1、LA664；云厂商自研加速器线新增 TPU v4/v5p/v6e、Trainium2、Inferentia2、MTIA v2、Graviton4；国产线新增 Ascend 910（与 910B 区分产品）、MTT S2000、MetaX C500；注意力架构不在硬件档案中记录，见模型数据库的对应字段。
- 完整度（按数值规格）：24/25 条新增记录含至少一个数值规格；全部规格字段为 null：1 条（HW-0017，见缺口 1；HW-0019 于 2026-12-09 由厂商 Hot Chips 34 演示文稿补入规格，有效规格档案 50→51）；仅非数值证据：1 条（HW-0042 Graviton4，不计入有效规格目标）。


## 如何读一条记录

- `sources`：每个已填规格组至少一条来源，含字段名、URL、版本、核对日期（均为 2026-12-08）。只引用厂商原始资料，不引用博客、百科或 AI 摘要。
- `license`：全部为 `NOASSERTION` / `pending` / `link-only`——本数据库只做链接引用，不复用厂商文本与图片。
- `notes`：记录口径说明（稠密/稀疏、SXM 与 PCIe 变体、OAM 与板卡 TDP 区别、CPU 最大内存含义）与已发现的厂商资料内不一致。
- `null` 的两种含义：① 厂商未发布该能力（如 A100 无 FP8、CDNA 2 无 FP8、Max 1550 无 FP8、Volta 无 BF16/FP8）；② 厂商未公开该数字（如国产厂商无公开数据表、CPU 厂商不公布 TFLOPS）。两者都在 `notes` 中区分说明，不混为一谈。
- CPU 记录的带宽口径：只记录厂商明确给出的 GB/s 数字，绝不由通道数 × 速率推导（因此 EPYC 9965、Xeon 6 6980P、Altra Q80-30、3A6000 的带宽均为 `null`，即使通道数与速率已知）。

## 已知缺口与未决项

1. **国产一条仍全空**：HW-0017 Ascend 910B——厂商无公开数据表，全部规格字段为 `null`，仅有一条厂商来源佐证产品存在；二级数字互相冲突（FP16 约 320/376/400 TFLOPS、带宽 400 GB/s/1.6 TB/s/1224 GB/s），按一级来源标准均不入库。HW-0019 BR100 已于 2026-12-09 由厂商 Hot Chips 34 演示文稿补入规格（7nm、64GB HBM2e、BF16 1024、INT8 2048、550W），显存带宽仍为 `null`（演示文稿只给 2.3 TB/s 外部 I/O 带宽，非显存带宽）。HW-0021 DCU Z100 在整合复核时已删除：无任何可引用的厂商来源、全部规格字段为 `null`，按“无原始来源即不入库”规则不保留；后续工作：联系厂商公开资料、或以可验证的同厂商替代产品替换，不可从二手资料补数。
2. **派生值待再确认**：HW-0012 Max 1550 的算力由 Intel oneAPI 每核速率 × 128 核 × 1.6 GHz 推导，其中 1.6 GHz 来自 ARK 经二手报道，未能直接打开 ARK 页面核对——须先对 ARK 复核再视为厂商确认值。
3. **厂商资料内不一致（已在各记录 notes 中标注）**：Grace CPU：通用说明称 512 GB / 546 GB/s，GH200 专属文档称 480 GB / 500 GB/s（本库用 GH200 专属值）；T4 带宽：2018 年数据表称 300 GB/s，产品简报与当前页面称 320 GB/s（本库用 320）；MI250X TDP：厂商页面写“500W | 560W Peak”（本库记 560，注明名义值为 500）；MI200 带宽：标题值 3.2/1.6 TB/s 与未舍入计算值 3276.8/1638.4 GB/s 并存（本库用标题值十进制换算）；EPYC 9965：数据表正文称每插槽 128 条 PCIe Gen5 通道（双路共 160 条），数据表表格所列 160 为双路合计；同一份数据表称最大内存 6TB、DDR5-6400，而 AMD 合作伙伴概览页称 9TB、DDR5-6000（本库用数据表值）。
4. **总线位宽缺失最多**：14/21 条为 `null`——多数厂商数据表不公布该字段，不从显存类型与容量反推。
5. **Apple M4 / M4 Max 未标注 LPDDR5X**：Apple 只称“统一内存”，新闻稿全文无 LPDDR 字样，故两条记录的 `memory.type` 均为 `null`。
6. **EPYC 9965 带宽留空**：二手资料汇总称 AMD 产品页给出 614 GB/s/插槽，但本轮复核未能直接打开 AMD 该型号产品页核对，且数据表与发布稿只给出 12 通道 DDR5-6400、未给 GB/s 数字，故按规则记 `null`、不推导；待后续直接打开 AMD 产品页复核后填补。
7. **龙芯 3A6000 发布日期已补证**：2023-11 原取自龙芯官网新闻页搜索摘要；整合复核时改引北京市科学技术委员会页面（kw.beijing.gov.cn，2023-11-29），该页明确写明 3A6000 于 11 月 28 日的 2023 龙芯产品发布会上发布，与 CCTV 等多家报道一致。
8. **Gaudi 2 发布日期**：Intel 新闻稿页重定向至通用索引，2022-05 以有日期的发布报道（2022 年 5 月 10 日）佐证，非直接可读的 Intel 页面。

9. **MUSE-005 新增薄记录**：HW-0034 Arc A770（仅 16GB + 发布日期，ARK 规格表 JS 渲染未抓到）、HW-0041 MTIA v2（仅 TDP 90W / PCIe Gen5 / LPDDR5）、HW-0042 Graviton4（仅架构与内存类型等非数值证据，不计入有效规格目标）。
10. **H100 PCIe 数据表来源**：引自 Cisco 托管的 NVIDIA 文档逐字副本，未找到 NVIDIA 自家托管副本；2026-12-09 T1 复核：NVIDIA 产品页已确认不再列 PCIe 变体（只列 SXM 与 NVL），PNY 托管的 Mar24 修订版数据表可作第二镜像，但非 nvidia.com 托管，仍不满足原厂托管要求，Cisco 副本保留。RTX 6000 Ada 与 M3 Max 当时因 429/浏览器异常以官网检索文本核对，建议直读复核。
11. **MUSE-005 跳过 4 款（均只有存在性证据，不入库）**：寒武纪 MLU590（官网无数字，二手口径冲突）、天数智芯 天垓100（产品详情页本轮未打开）、燧原 邃思2.0（检索不到官网规格页）、百度昆仑芯 P800（官网无此产品）。

## 2026-12-10 计算产品扩展

新增五个明确变体，统一计算硬件档案由53增至58（56个含数值规格）；加16个基础设施档案共74个身份。以下为厂商标称规格，不是项目实测。功率字段沿用既有schema，AMD为TBP，NVIDIA RTX为最大功耗，不可当作实测能效。

| 产品 | 容量 GB | 带宽 GB/s | FP16/BF16 稠密矩阵 TFLOPS | 板功率 W | 来源 |
|---|---:|---:|---:|---:|---|
| MI350X | 288 | 8000 | 2300 / 2300 | 1000 | [SRC-0400](https://www.amd.com/en/products/accelerators/instinct/mi350/mi350x.html) |
| MI355X | 288 | 8000 | 2500 / 2500 | 1400 | [SRC-0401](https://www.amd.com/en/products/accelerators/instinct/mi350/mi355x.html) |
| RTX PRO 6000 Blackwell Server Edition | 96 | 1597 | 未知 / 未知 | 600 | [SRC-0402](https://www.nvidia.com/en-us/data-center/rtx-pro-6000-blackwell-server-edition/) |
| RTX PRO 6000 Blackwell Workstation Edition | 96 | 1792 | 未知 / 未知 | 600 | [SRC-0403](https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/rtx-pro-6000/) |
| B300 (DGX B300 nominal GPU) | 288 | 未知 | 未知 / 未知 | 未知 | [SRC-0404](https://docs.nvidia.com/dgx/dgxb300-user-guide/introduction-to-dgxb300.html) |

MI350X与MI355X容量、带宽相同，矩阵峰值及板功率不同；两款RTX 96GB并不代表带宽相同。B300只记录DGX手册单GPU标称容量，不把整机总吞吐或供电除以卡数当成单卡测量。具体未知字段见原始JSON notes。

## DGX Spark 复核（2026-12-10）

SRC-0028 [原厂硬件指南](https://docs.nvidia.com/dgx/dgx-spark/hardware.html) 2026-11-25修订明确128GB整机LPDDR5X共享内存、273GB/s标称带宽、GB10 SoC 140W TDP、240W配套电源，以及两个ConnectX-7 QSFP接口和一个10GbE RJ45口。240W为电源额定值，不是整机功耗；140W为SoC设计功率，不是GPU独占功耗。不能把四台整机的512GB总内存视为单一GPU共享地址空间，跨节点依赖具体引擎、通信与分片。原厂页面未在此次规格表中给出每端口有效RDMA吞吐，必须另核链路、拓扑及实测。

## 2026-12-14 桌面推理设备扩展

新增12个计算硬件身份（RTX 5060 Ti两种显存分开），计算硬件70、基础设施16，共86。标称带宽非应用实测。消费卡与企业卡的ECC、驱动及维保不可互推。

| GPU | 标称GB | GB/s | 来源 |
|---|---:|---:|---|
| GeForce RTX 5090 | 32 | 1792 | [SRC-0417](https://www.nvidia.com/en-us/geforce/graphics-cards/compare/?section=compare-16) |
| GeForce RTX 5080 | 16 | 960 | [SRC-0417](https://www.nvidia.com/en-us/geforce/graphics-cards/compare/?section=compare-16) |
| GeForce RTX 5070 Ti | 16 | 896 | [SRC-0417](https://www.nvidia.com/en-us/geforce/graphics-cards/compare/?section=compare-16) |
| GeForce RTX 5070 | 12 | 672 | [SRC-0417](https://www.nvidia.com/en-us/geforce/graphics-cards/compare/?section=compare-16) |
| GeForce RTX 5060 Ti 16GB | 16 | 448 | [SRC-0417](https://www.nvidia.com/en-us/geforce/graphics-cards/compare/?section=compare-16) |
| GeForce RTX 5060 Ti 8GB | 8 | 448 | [SRC-0417](https://www.nvidia.com/en-us/geforce/graphics-cards/compare/?section=compare-16) |
| GeForce RTX 5060 | 8 | 448 | [SRC-0417](https://www.nvidia.com/en-us/geforce/graphics-cards/compare/?section=compare-16) |
| GeForce RTX 5050 | 8 | 320 | [SRC-0417](https://www.nvidia.com/en-us/geforce/graphics-cards/compare/?section=compare-16) |
| Radeon AI PRO R9700 | 32 | 640 | [SRC-0418](https://www.amd.com/en/products/graphics/workstations/radeon-ai-pro/ai-9000-series/amd-radeon-ai-pro-r9700.html) |
| Radeon RX 9070 XT | 16 | 640 | [SRC-0419](https://www.amd.com/en/products/graphics/desktops/radeon/9000-series/amd-radeon-rx-9070XT.html) |
| Arc B580 | 12 | 456 | [SRC-0420](https://www.intel.com/content/www/us/en/products/sku/241598/intel-arc-b580-graphics/specifications.html) |
| Arc B570 | 10 | 380 | [SRC-0421](https://www.intel.com/content/www/us/en/products/sku/241676/intel-arc-b570-graphics/specifications.html) |

## 2026-12-14 历史GPU及服务器CPU扩展

从[NVIDIA历史规格表](https://www.nvidia.com/en-us/geforce/graphics-cards/compare/)和[AMD EPYC 9005系列表](https://www.amd.com/en/partner/articles/epyc-9005-series-processors.html)新增23个历史GPU显存变体、11个服务器CPU，累计计算硬件104、基础设施16、合计120。NVIDIA未列出该历史表对应带宽，不填推断值。AMD每socket理论内存带宽的推导仅写入注释，容量、实际带宽与矩阵算力未核不填。CPU不计为GPU专用显存。此数量是代表性身份，并非全市场型号穷尽。
