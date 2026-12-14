# RES-0052 CPU、GPU、TPU、FPGA与数据流执行

状态 M3 候审。主学科 K03；先修：[已有基础教材](programmable-accelerators.md)。本章使用原创推导和合成算例，不声称执行真实硬件实验或通过独立审核。

## 基础：关键概念

CPU强调通用控制与低延迟，GPU强调大规模并行，专用矩阵加速器强调数据复用和固定数据路径，FPGA在编译/综合后形成可重构流水线。不能以单一TOPS衡量所有工作负载。

## 进阶：模型、公式与前提

理想S×S矩阵阵列每周期可完成S² MAC，按2 FLOP/MAC计峰值2S²f。对小矩阵、边界tile或低批量，阵列未填满；循环启动和输出排空也带来开销。

## 工程：完整 worked example

16×16阵列、1GHz理想峰值512 GFLOP/s；8×8单tile只填64/256=25%阵列。增加批次可能提高利用率，也可能受访存、调度或时延限制。

## 科研：可证伪练习与验收

选择稀疏分支、矩阵乘、固定视频流水三种任务，分别描述并行粒度、存储路径、部署工具与实际验收指标。

提交计算过程、原始输入、单位、可观察结果、至少一个反例或失效条件，并区分假设与已核验事实。评分：概念20、推导30、工程过程30、证据与限制20。真实设备、数据或部署另行授权。

## 原始阅读入口

- [SRC-0015 RISC-V Instruction Set Manual: Unprivileged Architecture](https://docs.riscv.org/reference/isa/v20240411/unpriv/unpriv-index.html)（登记版本：20240411）
- [SRC-0006 CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/)（登记版本：rolling）
- [SRC-0035 Intel Gaudi 3 announcement](https://www.intel.com/content/www/us/en/newsroom/news/vision-2024-gaudi-3-ai-accelerator.html)（登记版本：2024 announcement）

上述引用为既有注册表记录；本章不是来源全文复现，逐章独立复核仍待完成。
