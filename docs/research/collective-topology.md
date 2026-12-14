# RES-0055 集合通信、链路瓶颈与拓扑层次

状态 M3 候审。主学科 K05；先修：[已有基础教材](parallelism-communication.md)。本章使用原创推导和合成算例，不声称执行真实硬件实验或通过独立审核。

## 基础：关键概念

All-reduce是规约后分发结果；all-gather、reduce-scatter、all-to-all具有不同数据流。拓扑中机内、机间、交换上行和多轨链路不能简单求和。

## 进阶：模型、公式与前提

理想ring all-reduce每rank发送2(N−1)/N×S字节，2(N−1)阶段；T≈2(N−1)α+2(N−1)S/(NB_eff)。这是均匀同速链路假设，不覆盖真实NCCL算法选择和流水重叠。

## 工程：完整 worked example

N=8、每rank逻辑缓冲8GB、有效带宽40GB/s，单rank发送14GB；不计延迟约0.35s。跨节点慢链路可能主导，不能拿机内NVLink标称值代替整个环。

## 科研：可证伪练习与验收

画出4节点双端口星型与分层集合通信拓扑，分开注记每端口速率、方向、单流和聚合；拟定故障及实际通信测试。

提交计算过程、原始输入、单位、可观察结果、至少一个反例或失效条件，并区分假设与已核验事实。评分：概念20、推导30、工程过程30、证据与限制20。真实设备、数据或部署另行授权。

## 原始阅读入口

- [SRC-0016 NVIDIA NCCL Networking Troubleshooting](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2326/user-guide/docs/troubleshooting/networking_troubleshooting.html)（登记版本：archive nccl_2326; page heading 2.32.3）
- [SRC-0361 NVIDIA HGX AI Factory logical network architecture](https://docs.nvidia.com/reference-architectures/hgx-ai-factory-h100-h200-b200/network-logical-architecture)（登记版本：rolling; observed 2026-12-10）

上述引用为既有注册表记录；本章不是来源全文复现，逐章独立复核仍待完成。
