# RES-0060 算子融合、内存流量与精度边界

状态 M3 候审。主学科 K07；先修：[已有基础教材](attention-blocking.md)。本章使用原创推导和合成算例，不声称执行真实硬件实验或通过独立审核。

## 基础：关键概念

融合将相邻算子放在同一计算过程，可能避免中间张量落地，降低启动与访存开销。融合会改变计算次序、寄存器压力和并行策略，不保证所有形状更快。

## 进阶：模型、公式与前提

对y=ReLU(a+b)，若a,b及中间结果均为长度N、每元素s字节，未融合简化全局传输=5Ns（读a,b写tmp，读tmp写y）；融合为3Ns。假设无缓存复用、输入输出不同且中间不共享。

## 工程：完整 worked example

N=10⁶、FP16 s=2，未融合10MB、融合6MB，减少40%理论流量。若中间值另被其他消费者使用，不能省略其存储。

## 科研：可证伪练习与验收

实现小向量融合/未融合参考，检查边界值、NaN策略和误差；GPU性能对照需固定精度、形状、编译版本和同步方法。

提交计算过程、原始输入、单位、可观察结果、至少一个反例或失效条件，并区分假设与已核验事实。评分：概念20、推导30、工程过程30、证据与限制20。真实设备、数据或部署另行授权。

## 原始阅读入口

- [SRC-0405 FlashAttention-2 version 1 full paper](https://arxiv.org/html/2307.08691v1)（登记版本：arXiv:2307.08691v1）
- [SRC-0006 CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/)（登记版本：rolling）
- [SRC-0352 LLVM Language Reference Manual](https://llvm.org/docs/LangRef.html)（登记版本：rolling; observed 2026-12-10）

上述引用为既有注册表记录；本章不是来源全文复现，逐章独立复核仍待完成。
