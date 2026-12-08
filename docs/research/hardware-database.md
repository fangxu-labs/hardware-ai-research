# 硬件产品数据库（首批 21 条，去重修订版）

状态：M3 候审数据，未独立审核、未实测。数据文件：`data/hardware.json`。所有规格数字均引自厂商原始资料（产品页、数据表、白皮书），核对日期 2026-12-08；无法确认的字段记为 `null`，不推测填充。算力均为**稠密**峰值（除非记录的 `notes` 中另有说明）；带宽单位为十进制 GB/s（1 GB/s = 10⁹ B/s）。

**去重修订（2026-12-08）**：与 ChatGPT P2 首批成果 PR #8（分支 `research/p2-r01-product-catalog`，未合并）去重，删除 6 条已由 PR #8 覆盖的产品（H100 SXM、H200、B200、GB10/DGX Spark、MI300X、Gaudi 3），按 CPU 产品体系、国产计算生态、历史硬件三个优先方向补入 6 条（V100 SXM 32GB、Apple M4、Intel Xeon 6 6980P、AMD EPYC 9965、Ampere Altra Q80-30、龙芯 3A6000）。PR #8 的第 7 条 AMD RX 7900 XTX 从未在本库清单中，无需处理。删除/替换明细见 `evidence-muse004/hardware-verification.log` 的去重附录。

## 产品一览

| ID | 厂商 | 产品 | 类别 | 架构 | 显存 | 带宽 (GB/s) | FP16 / BF16 / FP8 (TFLOPS) | TDP (W) | 发布 |
|---|---|---|---|---|---|---|---|---|---|
| HW-0001 | NVIDIA | A100 80GB | gpu | Ampere | 80 GB HBM2e | 2039 | 312 / 312 / — | 400 | 2020-05 |
| HW-0002 | NVIDIA | L40S | gpu | Ada Lovelace | 48 GB GDDR6 | 864 | 362 / 362 / 733 | 350 | 2023-08 |
| HW-0003 | NVIDIA | RTX 4090 | gpu | Ada Lovelace | 24 GB GDDR6X | 1008 | 330 / 330 / 661 | 450 | 2022-10 |
| HW-0004 | NVIDIA | T4 | gpu | Turing | 16 GB GDDR6 | 320 | 65 / — / — | 70 | 2018-09 |
| HW-0005 | NVIDIA | V100 SXM 32GB | gpu | Volta | 32 GB HBM2 | 900 | 125 / — / — | 300 | 2018-03 |
| HW-0006 | NVIDIA | Grace CPU (GH200) | cpu | Grace (Neoverse V2) | 480 GB LPDDR5X | 500 | — / — / — | — | 2023-05 |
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
| HW-0019 | Biren | BR100 | accelerator | — | — | — | — / — / — | — | — |
| HW-0020 | Moore Threads | MTT S4000 | gpu | MUSA (3rd gen) | 48 GB | 768 | — / — / — | 450 | — |
| HW-0022 | Loongson | 3A6000 | cpu | LA664 | — | — | — / — / — | 80 | 2023-11 |

“—”表示该字段为 `null`（未确认或厂商未发布该能力），不是 0。CPU 记录的显存容量为厂商标称的最大值（系统配置决定，非固定容量），见各记录 `notes`。

## 覆盖情况

- 厂商：NVIDIA 6 条（含 Grace CPU）、AMD 4 条、Intel 3 条、Apple 2 条、Ampere 1 条、国产 5 条（华为、寒武纪、壁仞、摩尔线程、龙芯——其中龙芯为 CPU，其余 4 家为加速器/GPU）。
- 类别：gpu 10、cpu 5、accelerator 4、soc 2。
- 架构覆盖：Dense 主流（Volta/Ampere/Ada/Hopper 前代与现役、CDNA 2/3、Xe-HPC、Gaudi）与 MoE 适用机型（大显存 HBM3/HBM3E 卡）；服务器 CPU 线新增 Granite Rapids、Zen 5c、Neoverse N1、LA664；注意力架构不在硬件档案中记录，见模型数据库的对应字段。
- 完整度（按 null 字段数）：0 个 null：2 条（HW-0003、HW-0007）；1–7 个 null（部分缺失）：17 条；全部规格字段为 null：2 条（HW-0017、HW-0019）。

## 如何读一条记录

- `sources`：每个已填规格组至少一条来源，含字段名、URL、版本、核对日期（均为 2026-12-08）。只引用厂商原始资料，不引用博客、百科或 AI 摘要。
- `license`：全部为 `NOASSERTION` / `pending` / `link-only`——本数据库只做链接引用，不复用厂商文本与图片。
- `notes`：记录口径说明（稠密/稀疏、SXM 与 PCIe 变体、OAM 与板卡 TDP 区别、CPU 最大内存含义）与已发现的厂商资料内不一致。
- `null` 的两种含义：① 厂商未发布该能力（如 A100 无 FP8、CDNA 2 无 FP8、Max 1550 无 FP8、Volta 无 BF16/FP8）；② 厂商未公开该数字（如国产厂商无公开数据表、CPU 厂商不公布 TFLOPS）。两者都在 `notes` 中区分说明，不混为一谈。
- CPU 记录的带宽口径：只记录厂商明确给出的 GB/s 数字，绝不由通道数 × 速率推导（因此 EPYC 9965、Xeon 6 6980P、Altra Q80-30、3A6000 的带宽均为 `null`，即使通道数与速率已知）。

## 已知缺口与未决项

1. **国产两条几乎全空**：HW-0017 Ascend 910B、HW-0019 BR100——厂商无公开数据表，全部规格字段为 `null`，仅各有一条厂商来源佐证产品存在。HW-0021 DCU Z100 在整合复核时已删除：无任何可引用的厂商来源、全部规格字段为 `null`，按“无原始来源即不入库”规则不保留；后续工作：联系厂商公开资料、或以可验证的同厂商替代产品替换，不可从二手资料补数。
2. **派生值待再确认**：HW-0012 Max 1550 的算力由 Intel oneAPI 每核速率 × 128 核 × 1.6 GHz 推导，其中 1.6 GHz 来自 ARK 经二手报道，未能直接打开 ARK 页面核对——须先对 ARK 复核再视为厂商确认值。
3. **厂商资料内不一致（已在各记录 notes 中标注）**：Grace CPU：通用说明称 512 GB / 546 GB/s，GH200 专属文档称 480 GB / 500 GB/s（本库用 GH200 专属值）；T4 带宽：2018 年数据表称 300 GB/s，产品简报与当前页面称 320 GB/s（本库用 320）；MI250X TDP：厂商页面写“500W | 560W Peak”（本库记 560，注明名义值为 500）；MI200 带宽：标题值 3.2/1.6 TB/s 与未舍入计算值 3276.8/1638.4 GB/s 并存（本库用标题值十进制换算）；EPYC 9965：数据表正文称每插槽 128 条 PCIe Gen5 通道（双路共 160 条），数据表表格所列 160 为双路合计；同一份数据表称最大内存 6TB、DDR5-6400，而 AMD 合作伙伴概览页称 9TB、DDR5-6000（本库用数据表值）。
4. **总线位宽缺失最多**：14/21 条为 `null`——多数厂商数据表不公布该字段，不从显存类型与容量反推。
5. **Apple M4 / M4 Max 未标注 LPDDR5X**：Apple 只称“统一内存”，新闻稿全文无 LPDDR 字样，故两条记录的 `memory.type` 均为 `null`。
6. **EPYC 9965 带宽留空**：二手资料汇总称 AMD 产品页给出 614 GB/s/插槽，但本轮复核未能直接打开 AMD 该型号产品页核对，且数据表与发布稿只给出 12 通道 DDR5-6400、未给 GB/s 数字，故按规则记 `null`、不推导；待后续直接打开 AMD 产品页复核后填补。
7. **龙芯 3A6000 发布日期已补证**：2023-11 原取自龙芯官网新闻页搜索摘要；整合复核时改引北京市科学技术委员会页面（kw.beijing.gov.cn，2023-11-29），该页明确写明 3A6000 于 11 月 28 日的 2023 龙芯产品发布会上发布，与 CCTV 等多家报道一致。
8. **Gaudi 2 发布日期**：Intel 新闻稿页重定向至通用索引，2022-05 以有日期的发布报道（2022 年 5 月 10 日）佐证，非直接可读的 Intel 页面。
