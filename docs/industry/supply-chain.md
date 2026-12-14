# 产业链与供应链研究（候审）

状态 M3。本页只写 2026-12-09 核对过的事实；未核对的写未知，不编造。
供应链数字来自厂商公开口径或第三方行业报道，凡第三方报道均已标注；
不同来源口径不一处并列写出，不取单一数字当定论。

## 链条总览

| 环节 | 主要参与方（本轮核实） | 瓶颈属性 |
|---|---|---|
| EDA/IP 与芯片设计 | NVIDIA、AMD、Intel、Google、AWS、Apple、华为、Meta、Microsoft 等 | 架构、软件接口、设计工具 |
| 晶圆代工 | TSMC 为先进制程主力；Samsung、Intel 为追赶方 | 先进制程产能、良率 |
| 先进封装 | TSMC CoWoS/SoIC | AI 芯片产能瓶颈（见下） |
| 存储（HBM） | SK Hynix、Samsung、Micron 三家 | 供给高度集中、已售罄 |
| 整机与服务器 | NVIDIA DGX、OEM（Dell、HPE、Supermicro 等，未逐一核对） | 交付周期、机柜供电 |
| 云服务 | AWS、Google Cloud、Azure、Lambda、CoreWeave 等 | 区域配额、预留条款 |
| 软件生态 | CUDA、ROCm、oneAPI、CANN、vLLM、SGLang 等 | 迁移成本、算子覆盖 |

## 晶圆代工：TSMC 先进制程

- TSMC N2（2nm）于 2025 年第四季度开始量产，采用 GAA
  （Gate-All-Around）纳米片晶体管结构，是 FinFET 之后的首个
  晶体管结构换代（多家第三方报道，2026-12-09 核对）。
- TSMC 官方口径（经第三方报道）：与 N3E 相比，N2 在相同功耗下
  速度提升 10%–15%，相同速度下功耗降低 25%–30%，芯片密度
  提升 15% 以上；N2P 作为 2nm 家族延伸，量产计划为 2026 年下半年。
- 产能扩张：TSMC 2025 年资本开支为 380–420 亿美元（公司指引，
  经多家第三方报道）；2026 年资本开支计划在不同报道中为
  520–560 亿美元与 600–640 亿美元两个口径，口径不一，本页不取
  单一数字为准。
- 2nm 生产在新竹与高雄两地启动，高雄规划 5 座 2nm 晶圆厂；
  2025 年新建/扩建 9 座先进工厂与 1 条 CoWoS 封装线（TSMC 2025 年
  技术研讨会口径，经第三方报道）。
- 未知：TSMC 各节点的实际良率、代工报价、具体客户分配均无公开来源。

## 先进封装：CoWoS 是当前瓶颈

- CoWoS（Chip-on-Wafer-on-Substrate）是 TSMC 的 2.5D 封装技术，
  将 GPU 芯粒与 HBM 堆叠在硅中介层上；Blackwell 及后续 AI 加速器
  均依赖 CoWoS 完成 GPU 与 HBM 的集成。
- TSMC 预测 CoWoS 产能 2022–2026 年增长 80% 以上（公司预测，
  经第三方报道）；另有报道称 CoWoS 产能年复合增长目标为 2022–2025
  年 80%。
- 产能规模（第三方分析，口径不一）：2025 年底 CoWoS 月产能约
  7 万片晶圆，2026 年底超过 13 万片，2027 年目标 20 万片；
  另有报道称 2026 年 2nm 月产能最高可达 14 万片。以上均为第三方
  分析数字，未经 TSMC 官方确认。
- 客户占用：多家第三方分析称 NVIDIA 占用 TSMC CoWoS 产能五成以上；
  另有报道称 NVIDIA 占比超过七成。口径不一，本页并列记录，不取
  单一数字为准；其余产能由 Google、Apple、Meta 等争夺。
- CoWoS 产能已被预订至 2027 年（第三方分析，2026-11-08 报道）。
- 采购含义：先进封装交期与分配比单纯的芯片制程更可能决定
  AI 加速器的到货时间；采购合同应单独确认封装产能与交付承诺，
  不能只看芯片制程节点。

## 存储：HBM 三家供给

- 全球 HBM 只有三家供应商：SK Hynix、Samsung、Micron。
  产能扩张需要 12–18 个月前置期（第三方行业分析）。
- HBM4 标准：JEDEC JESD270-4（2025-04-16），接口翻倍至 2,048 位、
  通道数 32、每引脚最高 8 Gb/s、每堆叠最高 2 TB/s、4–16 层堆叠、
  最高 64GB（第三方标准解读，2026-11-13）。
- 量产进度（2026-12-09 核对）：
  - SK Hynix：2025-09 完成 HBM4 量产准备，2026 年第二季度开始
    大规模出货；HBM4 速率超过 10 Gb/s。
  - Samsung：2026-02-12 宣布 HBM4 量产与首批商业出货，速率
    11.7 Gb/s，最高可达 13 Gb/s；2026-05 发出首批 HBM4E 样品。
  - Micron：2026 年 HBM4 提前一个季度进入大批量生产，2026 年
    HBM4 已售罄（公司声明，经第三方报道）。
- HBM 收入份额（2026 年第二季度，Counterpoint 经第三方报道）：
  SK Hynix 50%、Samsung 33%、Micron 18%。
- 下游用量（第三方报道）：NVIDIA Rubin 每 GPU 288GB HBM4；
  AMD MI450 每 GPU 432GB HBM4；Google TPU 8i 采用 288GB HBM3E；
  Rubin Ultra 计划 2027 年采用 1TB HBM4E（内存方案据报道可能调整）。
- HBM4E 样品已于 2026 年中送达客户，最高 16 Gb/s 每引脚、
  每堆叠 48GB；量产预期 2027 年；截至 2026-12-09 未见已发布的
  JEDEC HBM4E 标准。
- 三家供应商的 2027 年 HBM 均已售罄（第三方行业报道）；
  SK Hynix 称其 DRAM 与 HBM 在 14 家客户的长期协议下“实际全部售罄”
  至 2029 年（公司声明，经第三方报道）。
- 采购含义：HBM 供给是加速器交付的硬约束；任何“现货充足”的
  承诺都应要求供应商出示分配证明；HBM 合同价无公开来源，
  本页不写价格数字。

## 供应链依赖与风险

[SIA 供应链依赖研究](https://www.semiconductors.org/understanding-dependencies-in-the-u-s-semiconductor-supply-chain/)（SRC-0296）
从美国行业协会视角研究材料与设备依赖及潜在中断；不当作全球中立
市场份额数据库。

| 风险 | 表现 | 缓解方向（定性建议，非保证） |
|---|---|---|
| 单一来源 | HBM 三家、先进封装 TSMC 主导、EUV 光刻设备高度集中 | 多源验证、替代件清单、长约 |
| 地理集中 | 先进制程与封装集中于台湾地区 | 区域产能跟踪、交付缓冲 |
| 封装瓶颈 | CoWoS 产能决定到货节奏 | 合同单独确认封装交付承诺 |
| 内存售罄 | HBM 已售罄至 2027 年 | 提前锁定分配、接受配置降级或延期 |
| 需求波动 | AI 需求波动传导至代工与内存排期 | 分批采购、保留取消/调整条款 |
| 软件锁定 | CUDA/ROCm/CANN 生态迁移成本 | 冻结版本、PoC 验证、双栈评估 |

## 采购台账要求

- 每项采购记录：SKU、配置、地区、币种、税费、报价日期、有效期、
  交付期、维保、来源 URL。缺少可比配置的价格不得排序。
- 供应链证据单独建档：代工节点、封装方式、HBM 代次与供应商、
  交付承诺、替代件。
- 低价不是替代性的证明；数据无法确认时保留未知，采购前补证。
- 模板见 [采购工作表](procurement.md)，价格引用见
  [可核验的价格资料](pricing.md)。

## 原始资料

- SIA 供应链依赖研究（SRC-0296）；IEA 能源与 AI 报告
  （SRC-0297、SRC-0298）。
- 新增来源：见 evidence-muse006-t5/sources-to-register.json
  （TSMC 2nm/CoWoS 报道、HBM4 市场与标准解读）。

## 已知边界

- 本页不预测市场份额、不给代工或内存价格、不做采购推荐。
- 产能与份额数字均为第三方报道或分析，未经厂商官方确认；
  采购决策前须向供应商直接核实。
- 考核：说明 CoWoS 为什么是当前 AI 芯片的交付瓶颈，并指出
  本页中哪两个数字存在来源口径差异。

## EUV设备产业链一手资料（2026-12-10）

[ASML EUV历史](https://www.asml.com/en/products/euv-lithography-systems)（SRC-0406）说明2013年交付NXE:3300生产设备，2023年12月交付首台High NA系统。新平台数值孔径由0.33增至0.55；[EXE:5200B](https://www.asml.com/en/products/euv-lithography-systems/twinscan-exe-5200b)（SRC-0407）明确标称8nm分辨率及ZEISS SMT投影光学合作。分辨率不等于芯片制程节点；用更高NA减少多重曝光的潜力不等于客户已实现相同良率或成本。芯片制造需共同核对光源、光学、掩模、光刻胶、刻蚀、量测和封装，不能把单台光刻设备等同完整产线。设备交付时间、工厂工艺导入、良率与量产是不同证据。未知实际产能、供应商分配及交期仍留空。

## 2026-12-14 封装及存储一手补证

- SRC-0414 [CoWoS](https://3dfabric.tsmc.com/english/dedicatedFoundry/technology/cowos.htm)：2.5D封装连接计算SoC和HBM；S、L、R是不同集成方案，不从其名称推断客户供货量。
- SRC-0415 [SoIC](https://3dfabric.tsmc.com/english/dedicatedFoundry/technology/SoIC.htm)：3D堆叠后的芯粒仍可组合后续封装方案。芯粒级互联与整包集成不等同。
- SRC-0416 [Micron 2026-03-16公告](https://investors.micron.com/news/press-release/2026/Micron-in-High-Volume-Production-of-HBM4-Designed-for-NVIDIA-Vera-Rubin-PCIe-Gen6-SSD-and-SOCAMM2-03-16-2026/default.aspx)：报告36GB 12层HBM4已进入批量发货，48GB 16层为样品阶段。公告描述的时间点与当前状态分别核查；样品不是量产，特定客户设计不是市场份额或供应承诺。

采购评估区分晶圆、封装平台、HBM堆叠、系统验证、成品供货；尚无可核验的各客户容量分配、交付量或价格，本轮不填。
