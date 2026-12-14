# RES-0030 网络传输协议、RDMA 与集群通信预算

M3 候审。依据 RFC 与原厂版本化文档的公开入口；所有性能案例为推导。补充 K05 网络学科薄弱资料。

## TCP、QUIC 与 RDMA 的层级差别

TCP 是可靠有序字节流传输，应用需自行区分消息边界。QUIC 建立在 UDP 上，提供安全连接和复用流，不等于“无可靠性 UDP”；协议自身处理可靠交付及拥塞控制等机制。参考 SRC-0340、SRC-0341。

RDMA 提供面向远端内存的数据传输机制，不能只凭网口速率或支持 UDP 推断可用。RoCEv1 位于以太网二层；RoCEv2 将相关传输封装于 UDP/IP，从而支持 IP 路由。参考 SRC-0342。是否能实现预期时延、吞吐，需同时核对网卡、交换机、驱动、MTU、拥塞管理、缓冲、路由及应用通信库。不得把“使用 RoCE”当作实测低延迟证据。

## 速率、消息大小与通信时间

线路速率400Gb/s 对应50GB/s 十进制单方向名义速率。在单链路完整传输 8GB 的情景中，理想时间0.16s；假设有效传输比例80%，则0.2s。固定延迟、协议开销及排队应另外记录。对小消息，固定时延的相对影响更大。

对于 N 个节点的均匀 ring all-reduce，每个 rank 输入 S 字节的向量，经典 reduce-scatter + all-gather 中每个 rank 的发送数据为 2(N-1)S/N。若 N=4、S=8GB，则12GB，假设每 rank 有效发送40GB/s，数据发送时间情景0.3s。不等于实际集群通信时间，需验证实现、全双工、拓扑与重叠。

## 星型交换网络的部署边界

每个节点连接400G交换机并不说明其网卡实际协商400G；实际每口能力由两端设备、端口、模块/线缆及协商决定。节点数量乘速率只给出端口总量，不能作为某节点间传输带宽。应建立每节点实际端口速率、交换容量、分流拓扑、超售、流量矩阵和故障域清单。

以太网路线图 SRC-0343 为行业发展方向入口，不能视为每个速度等级均已量产或兼容现有设备。

## 考核与实验设计

1. 200Gb/s、80%有效率发送4GB，需要约0.2s。
2. 四节点 ring all-reduce 若每 rank 数据量16GB，则每 rank 发送24GB；上述40GB/s情景为0.6s。
3. 两节点均有400G交换机端口但各自网卡仅100G，单流端到端上界不超过较慢端口的12.5GB/s（还未计开销）。

设计实验时冻结连接方式、协议、报文大小、并发、消息方向及网络负载；分开记录应用吞吐与线路速率。未经授权不在实际设备运行测试。

## 原始入口
- SRC-0340：[RFC 9293 TCP](https://www.rfc-editor.org/info/rfc9293/)
- SRC-0341：[RFC 9000 QUIC](https://www.rfc-editor.org/info/rfc9000/)
- SRC-0342：[NVIDIA MLNX_OFED RoCE](https://networking-docs.nvidia.com/mlnxofedswum/24.10-5.1.6.1lts/rdma-over-converged-ethernet-roce)
- SRC-0343：[Ethernet Alliance 2025 roadmap](https://ethernetalliance.org/2025-ethernet-alliance-roadmap/)
