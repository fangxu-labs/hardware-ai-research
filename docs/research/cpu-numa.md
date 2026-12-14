# RES-0011 CPU 内存通道、NUMA 与 AI 推理

M3 候审，无实测。前置 RES-0001、RES-0007。来源 SRC-0125：[Linux NUMA 内存策略](https://www.kernel.org/doc/html/latest/admin-guide/mm/numa_memory_policy.html)。

CPU 核心不是独立带宽资源。内存控制器、通道、DIMM 配置、时钟和跨插槽互联共同决定吞吐。DDR 传输率 MT/s 与时钟 MHz 不同；64 位数据通道的理论带宽为 MT/s×8 字节。ECC 校验位不计入有效数据宽度；DDR5 子通道不能在总数据宽度已为64位时重复乘2。

NUMA 中 CPU 与内存页存在归属关系。Linux 默认在适当条件下优先本地分配，内存压力可能造成跨节点分配；绑核并不保证内存页同时本地。远端流量受互联和远端控制器约束。CPU offload、预处理、主机到 GPU 传输可能受影响。

## 计算案例（假设规格）
双路服务器每路8个 DDR5-4800 数据通道：单通道38.4 GB/s，单路307.2 GB/s，双路聚合614.4 GB/s。只填4通道则单路153.6 GB/s。双路总量不等于单任务可获得614.4 GB/s。
假设 CPU 驻留 Dense 权重14 GB、每步完整读取、单路307.2 GB/s，时延下界45.57 ms/token；4通道则91.15 ms/token。忽略 KV、计算和其他流量，不是性能承诺。

## 工程实践设计
记录 CPU 型号、DIMM 插槽与速度、NUMA 节点、GPU PCIe 拓扑；只读命令 lscpu、numactl --hardware、/sys/devices/system/node。在获授权的非生产实验环境分别比较本地和远端策略，固定线程、模型、权重、并发，记录吞吐、时延、内存分配和温度。当前未运行任何命令或测试。

## 考核
1. 6通道 DDR5-5600 理论带宽？268.8 GB/s。2. 双路能否自动为单任务提供两倍带宽？不能。3. 只升级核数能否保证 decode 加速？不能，须核查计算、内存、通信瓶颈。
