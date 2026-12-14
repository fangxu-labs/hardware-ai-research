# RES-0057 机柜功率预算、冗余电源与冷却

状态 M3 候审。主学科 K06；先修：[已有基础教材](servers-datacenters.md)。本章使用原创推导和合成算例，不声称执行真实硬件实验或通过独立审核。

## 基础：关键概念

服务器PSU额定输出不等于整机输入功耗；双电源冗余也不表示容量可相加。机柜容量需按最坏单路故障、电源效率、配电限制及散热设计核验。

## 进阶：模型、公式与前提

IT输入电功率估算为负载输出/PSU效率；设施功率=IT功率×PUE（同一测量边界和统计期）。水冷教学热平衡 Q=m_dot c_p ΔT，假设稳态、流量与温差均可测。

## 工程：完整 worked example

8台每台1.5kW IT输入，合计12kW；PUE=1.25则设施功率15kW。若所有IT热量由水带走，c_p≈4.18kJ/(kg·K)、温升5K，理论流量约0.574kg/s；冷却支路和实际余量另算。

## 科研：可证伪练习与验收

给出A/B供电切换后单路承载、冷却设计和运维告警表；不从理论热量直接签核现场供电或液冷系统。

提交计算过程、原始输入、单位、可观察结果、至少一个反例或失效条件，并区分假设与已核验事实。评分：概念20、推导30、工程过程30、证据与限制20。真实设备、数据或部署另行授权。

## 原始阅读入口

- [SRC-0017 Open Compute Project Cooling Environments](https://www.opencompute.org/projects/cooling-environments/)（登记版本：dynamic index observed 2026-12-08）
- [SRC-0307 DMTF Redfish Standard](https://www.dmtf.org/standards/redfish)（登记版本：DSP0266 v1.25.0 (2026-09-14)）
- [SRC-0308 Power Usage Effectiveness (IEEE Technology Navigator)](https://technav.ieee.org/topic/power-usage-effectiveness/)（登记版本：PUE 定义与计算；ISO/IEC 30134-2:2016）

上述引用为既有注册表记录；本章不是来源全文复现，逐章独立复核仍待完成。
