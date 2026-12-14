# RES-0039 RDMA拥塞、InfiniBand、DPU与光互联

M3 候审。知识点 K05-04、K05-05、K05-06。本篇为原创工程解释、计算情景及验收练习；来源仅核验公开入口及有关摘录，不声称全文独立审核，不引用未测性能。

## RDMA网络不是一个速率数字
RoCE部署涉及队列分类、PFC及ECN等机制；PFC按优先级暂停发送以缓解局部缓冲压力，ECN标记拥塞，接收端/发送端机制可反馈与调整速率。它们不是互相替代的开关。错误阈值、优先级映射或长时间暂停可能放大拥塞。不同厂商及版本支持的无损/有损设计不同，不给出脱离拓扑的生产配置。排查需核对端口协商、PFC/ECN/CNP计数、队列丢弃和应用请求时间线，而非只测ping。

InfiniBand的Subnet Manager负责发现、配置与路由等fabric管理工作，拓扑和路由策略决定有效路径。DPU/SmartNIC可承担特定网络、安全或存储数据通路卸载，支持能力以硬件/软件版本和实际工作负载为准；不把DPU等同GPU算力，也不认为部署DPU自动降低应用时延。

## 端口与线缆选择
核对两端端口形态、协议、每lane信号、总速率、breakout支持、FEC、距离、光纤类型、连接器和固件兼容列表。DAC适合受长度与信号条件约束的直连场景；AOC与光模块/光纤是不同部件组合，不能仅按“400G”采购。电气QSFP/OSFP外形也不保证协议、模块与链路兼容。标称200Gb/s网卡接400Gb/s端口，在兼容且成功协商200Gb/s时名义单向25GB/s；8GB按80%有效率约0.4s。若链路不兼容，结果是未知或不能建立链路，而不是自动降速。

## 工程验收
构建每端口BOM：两端SKU、网卡、端口模式、线缆/模块、长度、固件、已验证速率和证据。4节点每节点2链路需8个接入端口，不含上行、管理及冗余。若两台交换机各4接入，必须验证两独立fabric/聚合方式以及单故障后容量，不能把8口简单视作一条1600G路径。所有压力测试另行批准。

## 原始资料入口

- SRC-0358：[NVIDIA Cumulus RoCE](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-53/Layer-1-and-Switch-Ports/Quality-of-Service/RDMA-over-Converged-Ethernet-RoCE/)（5.3）
- SRC-0359：[NVIDIA MLNX-OS Subnet Manager](https://networking-docs.nvidia.com/mlnxosum/3112006/subnet-manager)（3.11.2006）
- SRC-0360：[NVIDIA LinkX Cables and Transceivers](https://www.nvidia.com/en-us/networking/products/interconnect/)（rolling; observed 2026-12-10）
- SRC-0361：[NVIDIA HGX AI Factory logical network architecture](https://docs.nvidia.com/reference-architectures/hgx-ai-factory-h100-h200-b200/network-logical-architecture)（rolling; observed 2026-12-10）
- 已登记 SRC-0160，见 [来源台账](../sources.md)。
- 已登记 SRC-0342，见 [来源台账](../sources.md)。
