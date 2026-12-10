# RES-0038 CXL内存扩展与分布式存储故障域

M3 候审。知识点 K04-05、K04-06。本篇为原创工程解释、计算情景及验收练习；来源仅核验公开入口及有关摘录，不声称全文独立审核，不引用未测性能。

## 内存与存储不是同一种资源
CXL建立在PCIe物理基础上，具体设备与版本支持CXL.io、cache或mem中的适用协议。Type 3内存扩展器提供主机可寻址内存，Linux通过设备、端口、解码器及region管理映射；主机系统RAM与DAX访问方式需按平台确认。内存池化、设备共享和多主机一致性并非同一概念；支持某代标准不意味着主机BIOS、交换机、OS、设备及管理软件全部支持。CXL内存不能直接当作独立GPU显存相加。

假设主机本地256GiB、扩展128GiB、操作系统和保留合计32GiB，名义系统内存预算352GiB；不代表任何GPU模型可用352GiB。若数据访问40%在扩展层、本地平均100ns、扩展平均250ns，简单混合平均160ns（无排队、相同访问定义）；真实并发与拓扑影响分布。

## 分布式存储
Ceph将对象放置、故障域和状态管理分离，CRUSH依据拓扑与规则映射对象到设备，OSD处理存储和恢复，Monitor维护集群关键状态。副本策略需核对主机/机架等故障域，而非仅统计盘数。假设原始容量90TB、3副本，理论逻辑30TB；6+3理想纠删码可用60TB，但需另计元数据、空闲水位、重建和小写放大。3副本不是备份；错误删除、权限误配置、相关故障和勒索仍可传播。

## 练习及验收
三个节点各30TB，若要求任失一节点仍具备完整数据，三副本的布置须跨节点，不能将三个副本放同节点的三块盘。设计重建流量预算：假设需复制10TB，有效恢复速率500MB/s，纯传输约20,000秒=5.56小时。真实读写、业务竞争、纠删重建、故障域及恢复窗口另验。CXL采购先核对主板、固件、内核、设备类别及具体region能力。

## 原始资料入口

- SRC-0355：[Linux CXL device types](https://docs.kernel.org/driver-api/cxl/devices/device-types.html)（rolling; observed 2026-12-10）
- SRC-0356：[Linux CXL memory devices](https://docs.kernel.org/6.15/driver-api/cxl/memory-devices.html)（6.15）
- SRC-0357：[Ceph Reef Architecture](https://docs.ceph.com/en/reef/architecture/)（Reef）
- 已登记 SRC-0010，见 [来源台账](../sources.md)。
