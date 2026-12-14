# 产业与商业研究中心（候审）

本页为原始资料研究及独立工程案例，非实际报价、市场排名或已执行项目。日期2026-12-09。

## IND-0001 半导体产业链与采购风险

[SIA 供应链依赖研究](https://www.semiconductors.org/understanding-dependencies-in-the-u-s-semiconductor-supply-chain/)（SRC-0296）研究材料、设备依赖与潜在中断；属于美国行业协会视角，不当作全球中立市场份额数据库。

| 环节 | 影响 | 企业采购证据 |
|---|---|---|
| EDA/IP/芯片设计 | 架构及软件接口、生命周期 | 指令集、编译器、SKU |
| 晶圆制造/封装 | 交期、良率、异构集成 | 批次、供货承诺、替代件 |
| HBM/DDR/高速互联 | 容量、带宽、网络及模块供应 | 规格、拓扑、兼容清单 |
| 整机与机房 | 供电、冷却、维护、交付 | BOM、机柜、SLA、备件 |
| 软件生态 | 迁移、维护、算子及模型适配 | 冻结版本、PoC、支持矩阵 |

实施：分别维护BOM替代关系、兼容矩阵及供货风险台账。低价不是替代性的证明；数据无法确认时保留未知，采购前补证。

## IND-0002 算力基础设施能源与散热

[IEA 2025 Energy and AI](https://www.iea.org/reports/energy-and-ai/executive-summary)（SRC-0297）估计2024年全球数据中心用电约415 TWh；[IEA 2026报告](https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary)（SRC-0298）将2025年估计为485 TWh、2030年预测约950 TWh。预测不是历史数据；这些为数据中心总体用电，不是单一AI负载耗电。

假设IT额定功率10kW，平均功率比例70%，全年8760小时，PUE 1.3，则IT用电61,320 kWh、设施用电79,716 kWh。电价0.8元/kWh时为63,772.8元/年。额定功率比例不是Token利用率；峰值配电、冗余、制冷容量需另算。

[OCP Cold Plate](https://www.opencompute.org/projects/cooling-environments/cold-plate/)（SRC-0299）和[OCP Immersion](https://www.opencompute.org/projects/cooling-environments/immersion/)（SRC-0300）提供冷却技术标准化入口。方案评估需核对OEM许可、冷却介质、进出水温、压降、CDU冗余、维护、泄漏检测、设备质保。不能把“液冷”直接等同节能，PUE也不是设备瞬时功耗。

## IND-0003 软件生态替代与商业价值

同一模型、权重、精度、输入输出长度和请求负载下，分别评估架构、驱动、算子、量化、通信库、服务稳定性和维护；不能运行的候选保留失败原因。详见[计算生态](../research/compute-ecosystems.md)、[推理引擎](../research/inference-engines.md)。国产和国际产品一视同仁，按证据与场景评价。

建议专业服务方向：部署选型、迁移、验证、培训及故障诊断；开放教材和工具不因商业服务而关闭。实际客户数据、报价与合同不得提交公共仓库，利益冲突必须披露。目前未确认任何真实商业收入。

## 采购台账与价格证据

价格必须同时记录SKU、地区、币种、税费、配置、报价日期、交付期、维保、有效期和来源。缺少可比配置的价格不得排序；不虚构实际市场价。可用 [采购记录模板](procurement.md) 进行匿名公开记录或在自己的私有环境填写完整报价。

已核实的价格引用见 [可核验的价格资料](pricing.md)（Lambda、AWS、Google Cloud TPU、OpenAI、Anthropic、DGX Spark，核对日期 2026-12-09）；未收录的价格见该页“未收录的价格”一节，不得自行补写数字。

## 新增研究文档

- [全球厂商研究](vendors.md)：NVIDIA、AMD、Intel、Google、AWS、Apple、华为、Meta、Microsoft 的定位、产品、销售模式与未知项。
- [产业链与供应链研究](supply-chain.md)：TSMC 先进制程、CoWoS 封装瓶颈、HBM 三家供给与供应链风险。
- [产品生命周期研究](lifecycle.md)：驱动分支、AI Enterprise 生命周期状态、服务器寿命五限与退役净化。
- [软件生态研究](software-ecosystem.md)：CUDA/ROCm 栈分层、推理引擎版本快照、迁移评估与锁定风险。
- [可核验的价格资料](pricing.md)：带来源 URL 与核对日期的价格表与演示算例。