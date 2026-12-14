# RES-0051 GPU执行资源、占用率与访存合并

状态 M3 候审。主学科 K03；先修：[已有基础教材](gpu-microarchitecture.md)。本章使用原创推导和合成算例，不声称执行真实硬件实验或通过独立审核。

## 基础：关键概念

GPU线程以硬件调度组执行，CUDA warp与AMD wave的大小及资源规则须按目标架构核对。占用率表示驻留并行度，不是ALU利用率或吞吐。寄存器、共享内存、线程和块数共同限制驻留。

## 进阶：模型、公式与前提

教学SM有65536个32位寄存器、最多2048线程、64 warp；每block 256线程且64寄存器/线程，则寄存器允许4块、线程允许8块，若其他约束不更严，驻留1024线程，50%占用率。真实分配粒度、warp大小和共享内存另核。

## 工程：完整 worked example

连续32个FP32地址在简化32B sector模型中覆盖128B即4 sectors；stride=32B时覆盖32 sectors，实际交易还受对齐、缓存和架构影响。

## 科研：可证伪练习与验收

修改block大小和寄存器占用绘制驻留上限曲线；用同样算子设计连续与跨步负载，真实GPU测量须另行授权。

提交计算过程、原始输入、单位、可观察结果、至少一个反例或失效条件，并区分假设与已核验事实。评分：概念20、推导30、工程过程30、证据与限制20。真实设备、数据或部署另行授权。

## 原始阅读入口

- [SRC-0006 CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/)（登记版本：rolling）
- [SRC-0033 AMD Instinct MI300X specifications](https://www.amd.com/en/products/accelerators/instinct/mi300/mi300x.html)（登记版本：MI300X product page observed 2026-12-08）

上述引用为既有注册表记录；本章不是来源全文复现，逐章独立复核仍待完成。
