# RES-0054 存储写放大、耐久与容量故障域

状态 M3 候审。主学科 K04；先修：[已有基础教材](storage-observability.md)。本章使用原创推导和合成算例，不声称执行真实硬件实验或通过独立审核。

## 基础：关键概念

主机写入、文件系统写入、SSD内部NAND写入和分布式复制是不同层次。RAID或副本不能替代独立备份。吞吐预算同时考虑容量、IOPS、尾延迟和故障重建。

## 进阶：模型、公式与前提

若主机每日写入W，设备容量C，主机DWPD=W/C；物理写放大WA=内部介质写入/主机写入。设备额定TBW或DWPD通常按厂商指定工作负载和保修条件，不能再无依据乘WA改变额定口径。

## 工程：完整 worked example

3.84TB盘每日主机写入1.92TB，主机DWPD=0.5；若内部WA=2，介质写入3.84TB/日。三副本集群逻辑写100GB在理想不压缩情况下副本负载300GB，额外日志另算。

## 科研：可证伪练习与验收

制定模型仓库、向量索引、推理日志的写入分布及故障重建测试，保留主机和设备计量边界，避免用顺序读峰值推断混合写寿命。

提交计算过程、原始输入、单位、可观察结果、至少一个反例或失效条件，并区分假设与已核验事实。评分：概念20、推导30、工程过程30、证据与限制20。真实设备、数据或部署另行授权。

## 原始阅读入口

- [SRC-0009 NVM Express Specifications](https://nvmexpress.org/specifications/)（登记版本：rolling）
- [SRC-0345 Linux kernel I/O statistics fields](https://docs.kernel.org/admin-guide/iostats.html)（登记版本：rolling; observed 2026-12-10）
- [SRC-0357 Ceph Reef Architecture](https://docs.ceph.com/en/reef/architecture/)（登记版本：Reef）

上述引用为既有注册表记录；本章不是来源全文复现，逐章独立复核仍待完成。
