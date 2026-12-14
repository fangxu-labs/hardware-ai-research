# RES-0056 拥塞、Incast与RDMA流量工程

状态 M3 候审。主学科 K05；先修：[已有基础教材](fabric-congestion-optics.md)。本章使用原创推导和合成算例，不声称执行真实硬件实验或通过独立审核。

## 基础：关键概念

多个发送端同时向一个接收端发送时，接收端出口可能成为瓶颈。RoCE部署需按设备版本确认ECN、PFC、队列与拥塞控制；不能仅凭链路UP断言RDMA稳定。

## 进阶：模型、公式与前提

简化流体队列：积压增长率 max(Σr_in−r_out,0)，填满时间 Q/(Σr_in−r_out)。缓冲是有限资源；突发长度、调度和反馈时延决定是否丢包或反压。

## 工程：完整 worked example

4个发送端各100Gb/s汇聚到100Gb/s出口，净积压300Gb/s=37.5GB/s。假设可用队列4MB，忽略控制响应，约0.107ms填满。实际共享缓冲和端口配置未知。

## 科研：可证伪练习与验收

设计多对一、小消息、大消息和双向负载对照，记录ECN标记、重传、PFC暂停与吞吐。PFC不是增加出口带宽的手段。

提交计算过程、原始输入、单位、可观察结果、至少一个反例或失效条件，并区分假设与已核验事实。评分：概念20、推导30、工程过程30、证据与限制20。真实设备、数据或部署另行授权。

## 原始阅读入口

- [SRC-0342 NVIDIA MLNX_OFED RoCE](https://networking-docs.nvidia.com/mlnxofedswum/24.10-5.1.6.1lts/rdma-over-converged-ethernet-roce)（登记版本：24.10-5.1.6.1 LTS）
- [SRC-0358 NVIDIA Cumulus RoCE](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-53/Layer-1-and-Switch-Ports/Quality-of-Service/RDMA-over-Converged-Ethernet-RoCE/)（登记版本：5.3）
- [SRC-0378 MikroTik NVIDIA DGX Spark cluster guide](https://manual.mikrotik.com/docs/bridging-and-switching/user-guides/nvidia-dgx-spark/)（登记版本：dated web observation 2026-12-10; content not frozen）

上述引用为既有注册表记录；本章不是来源全文复现，逐章独立复核仍待完成。
