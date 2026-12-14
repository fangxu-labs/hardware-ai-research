# RES-0058 服务可用性、维护窗口与故障域

状态 M3 候审。主学科 K06；先修：[已有基础教材](server-ha-bom.md)。本章使用原创推导和合成算例，不声称执行真实硬件实验或通过独立审核。

## 基础：关键概念

副本、存储、供电和网络故障域必须独立建模；主机冗余不等于服务可用性。可用性指标要明确统计窗口、服务边界、计划维护与错误请求的处理。

## 进阶：模型、公式与前提

在简单可修复稳态模型中 A=MTBF/(MTBF+MTTR)；独立并联且任一可提供服务时 A_parallel=1−(1−A)^n。共享依赖或容量不足使独立并联假设失效。

## 工程：完整 worked example

单副本A=0.99，两个独立副本理想A=0.9999；若共享前置服务可用性0.99，串联系统约0.989901。加入副本未解决共享依赖。

## 科研：可证伪练习与验收

基于逐rank工作表检查失去一个故障域后的可用副本，并设计认证、路由、模型存储与恢复时间测试；理想概率不视为现场SLA。

提交计算过程、原始输入、单位、可观察结果、至少一个反例或失效条件，并区分假设与已核验事实。评分：概念20、推导30、工程过程30、证据与限制20。真实设备、数据或部署另行授权。

## 原始阅读入口

- [SRC-0361 NVIDIA HGX AI Factory logical network architecture](https://docs.nvidia.com/reference-architectures/hgx-ai-factory-h100-h200-b200/network-logical-architecture)（登记版本：rolling; observed 2026-12-10）
- [SRC-0357 Ceph Reef Architecture](https://docs.ceph.com/en/reef/architecture/)（登记版本：Reef）

上述引用为既有注册表记录；本章不是来源全文复现，逐章独立复核仍待完成。
