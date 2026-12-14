# RES-0070 供应链风险、替代路径与证据等级

状态 M3 候审。主学科 K12；先修：[已有基础教材](enterprise-selection-tco.md)。本章使用原创推导和合成算例，不声称执行真实硬件实验或通过独立审核。

## 基础：关键概念

产品可售、产能已投放、客户订单分配、现场可部署和维保可续签是不同证据。不能用新闻中的量产信息证明某一客户可按时取得设备。

## 进阶：模型、公式与前提

用简单的情景总成本=采购+部署+维护+切换成本−残值；延迟损失和风险准备单独呈现。没有概率证据时不硬算期望损失；用明确的乐观、基准和受阻情景。

## 工程：完整 worked example

方案A采购30万、部署5万、三年维护9万；B采购25万、部署8万、维护12万，则分别44万和45万，尚未计残值/停机。B裸价更低但总成本更高。

## 科研：可证伪练习与验收

提交芯片、系统、网卡、光模块、软件许可、备件和服务的依赖表，逐条引用原厂版本和询价证据；未知交期不填。

提交计算过程、原始输入、单位、可观察结果、至少一个反例或失效条件，并区分假设与已核验事实。评分：概念20、推导30、工程过程30、证据与限制20。真实设备、数据或部署另行授权。

## 原始阅读入口

- [SRC-0414 TSMC CoWoS technology](https://3dfabric.tsmc.com/english/dedicatedFoundry/technology/cowos.htm)（登记版本：rolling observed 2026-12-14）
- [SRC-0415 TSMC SoIC technology](https://3dfabric.tsmc.com/english/dedicatedFoundry/technology/SoIC.htm)（登记版本：rolling observed 2026-12-14）
- [SRC-0416 Micron HBM4 volume production announcement](https://investors.micron.com/news/press-release/2026/Micron-in-High-Volume-Production-of-HBM4-Designed-for-NVIDIA-Vera-Rubin-PCIe-Gen6-SSD-and-SOCAMM2-03-16-2026/default.aspx)（登记版本：2026-03-16 press release）

上述引用为既有注册表记录；本章不是来源全文复现，逐章独立复核仍待完成。
