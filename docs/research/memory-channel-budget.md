# RES-0053 DDR、HBM带宽、内存控制器与NUMA预算

状态 M3 候审。主学科 K04；先修：[已有基础教材](memory-technologies.md)。本章使用原创推导和合成算例，不声称执行真实硬件实验或通过独立审核。

## 基础：关键概念

带宽由有效数据位宽、传输率及并行通道决定；GB/s与GiB/s不同，缓存等效带宽不同于DRAM物理带宽。HBM堆叠容量与整机总容量不同。

## 进阶：模型、公式与前提

十进制理论带宽 GB/s = MT/s×有效位宽/8×通道数/1000。例8通道DDR5-5600、每通道64有效数据位，带宽358.4GB/s。实际由通道填充、访问模式、控制器、NUMA和读写比例决定。

## 工程：完整 worked example

若模型每decode步读取28GB且应用有效带宽180GB/s，纯权重读取时间下界约155.6ms；若批8共享权重读，一步最多产8 Token，仍需考虑KV与计算。

## 科研：可证伪练习与验收

比较同样内存总量在4通道与8通道下的理论带宽，设计NUMA本地/远端与顺序/随机读对照。不能把标称带宽作为测量值。

提交计算过程、原始输入、单位、可观察结果、至少一个反例或失效条件，并区分假设与已核验事实。评分：概念20、推导30、工程过程30、证据与限制20。真实设备、数据或部署另行授权。

## 原始阅读入口

- [SRC-0033 AMD Instinct MI300X specifications](https://www.amd.com/en/products/accelerators/instinct/mi300/mi300x.html)（登记版本：MI300X product page observed 2026-12-08）
- [SRC-0125 Linux kernel NUMA Memory Policy](https://www.kernel.org/doc/html/latest/admin-guide/mm/numa_memory_policy.html)（登记版本：rolling; observed 2026-12-08）
- [SRC-0416 Micron HBM4 volume production announcement](https://investors.micron.com/news/press-release/2026/Micron-in-High-Volume-Production-of-HBM4-Designed-for-NVIDIA-Vera-Rubin-PCIe-Gen6-SSD-and-SOCAMM2-03-16-2026/default.aspx)（登记版本：2026-03-16 press release）

上述引用为既有注册表记录；本章不是来源全文复现，逐章独立复核仍待完成。
