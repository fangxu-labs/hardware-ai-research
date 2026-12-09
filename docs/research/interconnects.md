# RES-0009 PCIe、NVLink、RDMA 与多设备通信

状态：M3 候审教材，未独立审核、未实测。所有数字要么由本仓库计算器算出（命令见“计算案例”），要么引自下列原始资料；未引用的数字一律不写。

原始资料：

- PCI-SIG，PCIe 6.0 规范页（pcisig.com，2026-12-08 阅读）：64.0 GT/s，x16 双向最高 256.0 GB/s；PAM4 信令、低延迟 FEC、基于 FLIT 的编码（256 字节 Flit）；相对 PCIe 5.0（32.0 GT/s、128.0 GB/s）翻倍；最终规范 2022 年 1 月发布。各代 x16 双向带宽：1.x 2.5 GT/s → 8 GB/s；2.x 5.0 → 16；3.x 8.0 → 32；4.x 16.0 → 64；5.x 32.0 → 128；6.x 64.0 → 256；7.x 128.0 → 512 GB/s。
- NVIDIA，H100 产品页（nvidia.com/en-us/data-center/h100/，2026-12-08 阅读）：第四代 NVLink 900 GB/s GPU 间带宽（SXM 版；H100 NVL 为 600 GB/s）；PCIe Gen5 128 GB/s；Grace Hopper C2C 900 GB/s（为 PCIe Gen5 的 7 倍）；NDR Quantum-2 InfiniBand。
- NVIDIA，DGX B200 规格页（nvidia.com/en-us/data-center/dgx-b200/，2026-12-08 阅读）：第五代 NVLink，8 卡合计 14.4 TB/s；4 个 OSFP 口接 8 个单口 ConnectX-7 VPI，InfiniBand/Ethernet 最高 400 Gb/s；另有 2 个双口 BlueField-3 DPU，最高 400 Gb/s。
- NVIDIA，GB200 NVL72 产品页（nvidia.com/en-in/data-center/gb200-nvl72/，2026-12-08 阅读）：72 块 Blackwell GPU 的 NVLink 域，NVLink Switch System 提供 130 TB/s 的 GPU 间通信带宽；GB200 Grace Blackwell 超级芯片以 NVLink-C2C 连接 2 块 Blackwell GPU 与 1 个 Grace CPU。
- NVIDIA，《NVIDIA Quantum-2 InfiniBand Platform》数据表（NVIDIA 官方数据表，2026-12-08 阅读）：每端口 400 Gb/s，为上一代的 2 倍；交换 ASIC 提供 64 个 400 Gb/s 端口或 128 个 200 Gb/s 端口；交换机合计双向吞吐 51.2 Tb/s、每秒逾 665 亿包；ConnectX-7 HCA 400 Gb/s，支持 32 通道 PCIe Gen5/Gen4；第三代 SHARP 网内聚合；3 跳 Dragonfly+ 拓扑可连逾一百万节点。
- NVIDIA，NCCL 仓库 README（github.com/NVIDIA/nccl，master 提交 351f33f，2026-12-08 阅读）：“NCCL is a stand-alone library of standard communication routines for GPUs, implementing all-reduce, all-gather, reduce, broadcast, reduce-scatter, as well as any send/receive based communication pattern. It has been optimized to achieve high bandwidth on platforms using PCIe, NVLink, NVswitch, as well as networking using InfiniBand Verbs or TCP/IP sockets.”（实现 all-reduce、all-gather、reduce、broadcast、reduce-scatter 及任意 send/receive 模式；在 PCIe、NVLink、NVSwitch、InfiniBand Verbs、TCP/IP 上优化带宽；支持单节点任意数量 GPU 与多节点。）
- CXL 联盟，CXL 3.0 概览（Hot Chips 2022 教程，hc34.hotchips.org；及 CXL 董事会技术工作组联合主席文章，design-reuse.com，2026-12-08 阅读）：CXL 1.0/2.0 对齐 32 GT/s PCIe 5.0；CXL 3.0 对齐 64 GT/s PCIe 6.0，x16 聚合原始带宽最高 256 GB/s，256B Flit、PAM-4、FEC/CRC，相对 CXL 2.0 延迟不增加；新增 fabric 能力、多级交换、内存池化与共享。CXL 4.0 评估版规范见 computeexpresslink.org/cxl-specification/（协议接受页，2026-02-12 版，2026-12-08 阅读）；4.0 发布于 2025-11-18、速率 128 GT/s 的说法引自公开资料汇编，规范全文需接受协议后下载，本轮未逐条核对。
- Intel/Habana，《Intel Gaudi2 AI Accelerators》白皮书 v2.0（2023-10）：24 个 100 Gb/s RoCE v2 网口原生集成（合计 2.4 Tbps）；其中 21 个口用于 8 卡服务器内全互联（all-to-all、无阻塞），3 个口用于扩展——该 21+3 分配为 HL-225B 板卡形态，芯片本身 24 口。
- AMD，Instinct MI300X 数据表（amd.com，2026-12-08 阅读）：Infinity Fabric 卡间每链路 128 GB/s 双向，每卡 7 条链路、单卡聚合 896 GB/s（8 卡环聚合 896 GB/s）。

## 学习目标

能按带宽把互联分三档（卡内、节点内、节点间）并说出每档的典型技术与数量级；能算出一次 all-reduce 在不同互联上的耗时，判断通信是否成为瓶颈；能区分 NVLink、PCIe、CXL、InfiniBand/RoCE 各自解决的问题（显存直连、主机 I/O、内存池化、跨节点 RDMA）；能说出 NCCL 在其中的位置：它不是硬件，是按拓扑选算法的集合通信库。前置：RES-0006（GPU 微架构）、RES-0007（内存带宽）。

## 原理

一台 AI 服务器的通信分三层，每层带宽差一个数量级，瓶颈也各不相同：

- **卡内/芯片内**：同一 package 内的 die 间互联。GB200 的 NVLink-C2C 把 2 块 Blackwell GPU 与 1 个 Grace CPU 连在同一超级芯片上；MI300X 的 8 个 XCD 与 HBM 用 Infinity Fabric 互联。这是封装级的事，用户一般不直接编程。
- **节点内（scale-up）**：8 卡之间的互联。NVLink 是主角：H100 SXM 上 900 GB/s（NVL 版 600 GB/s），B200 上每卡 1.8 TB/s（DGX B200 合计 14.4 TB/s ÷ 8 卡），GB200 NVL72 上 72 卡共享 130 TB/s 的 NVLink Switch 域。NVLink 与 PCIe 的关键区别不是协议，而是路径：NVLink 是 GPU 直连 GPU，绕过 CPU 与主机内存；PCIe Gen5 x16 只有 128 GB/s，且 GPU 间流量常要经 CPU 中转。8 卡全互联时，NVLink 的优势是 7 倍（900 ÷ 128），不是 7%。
- **节点间（scale-out）**：机柜与机柜之间。InfiniBand NDR 每端口 400 Gb/s（= 50 GB/s），Quantum-2 交换机 64 端口合计双向 51.2 Tb/s；以太网侧的对应技术是 RoCE（RDMA over Converged Ethernet），Gaudi 2 把 24 个 100 Gb/s RoCE 口直接做进芯片，合计 2.4 Tbps。RDMA 的要点是网卡直接读写对端内存，不经过对端 CPU——做集合通信时，CPU 只负责发命令，不搬数据。

NCCL 坐在三层之上：它在初始化时探测拓扑（哪两块卡有 NVLink、哪条路是 InfiniBand），再为每次集合操作选算法与协议。环（ring）算法把 all-reduce 拆成 reduce-scatter + all-gather，每个 GPU 在每步只与邻居交换一块数据，总流量 2(N−1)/N × D（D 为数据量），带宽最优但步数随 N 线性增长；树（tree）算法用二叉树做 reduce 再 broadcast，步数是 log₂N，延迟低但每条链路流量大。小消息选树、大消息选环，是 NCCL 按消息大小与拓扑自动切换的依据。SHARP（Quantum-2 的第三代）更进一步：把规约运算做到交换机里，数据不必先聚到某个 GPU 再算。

CXL 是另一条线：它不解决 GPU 间通信，解决的是**内存的归属**。CXL 跑在 PCIe 物理层上（3.0 用 PCIe 6.0 的 64 GT/s），在 PCIe 的 I/O 协议之外加了两类内存语义：设备可以缓存一致地访问主机内存，主机也可以直接访问设备上的内存池。用途是内存扩展与池化（如给主机挂 CXL 内存条、多个主机共享内存池），不是替代 NVLink 做 GPU 互联。CXL 3.0 的 fabric 能力把点对点扩展成多级交换网络，最多支持 4,096 个节点（CXL 联盟公开材料）。

## 计算案例

### 案例一：NVLink 相对 PCIe 的倍数（算术，输入引自 H100 产品页）

900 GB/s ÷ 128 GB/s = 7.03 倍。Grace Hopper C2C 的 900 GB/s 与之相同，产品页原文即写“7× PCIe Gen5”。

### 案例二：一次 all-reduce 在不同互联上的耗时（推导算术，集合操作定义引自 NCCL README）

环 all-reduce 每 GPU 流量为 2(N−1)/N × D。N=8、D=1 GB（例如一次梯度同步的数据量）时，每 GPU 发送 1.75 GB、接收 1.75 GB；链路单向传输量为 1.75 GB，耗时按 1.75 GB ÷ 带宽计算：

- NVLink 900 GB/s：1.75 GB ÷ 900 GB/s ≈ 1.94 ms。
- PCIe Gen5 x16 128 GB/s：1.75 GB ÷ 128 GB/s ≈ 13.67 ms。
- NDR 400 Gb/s（= 50 GB/s）单端口：1.75 GB ÷ 50 GB/s = 35 ms。

同一操作换互联差 18 倍。推导假设链路跑满、忽略延迟项 2(N−1)α；小消息时延迟项主导，结论会反过来——这正是树算法存在的理由。

### 案例三：Quantum-2 交换机的聚合带宽（算术，输入引自 NVIDIA 数据表）

64 端口 × 400 Gb/s = 25,600 Gb/s = 25.6 Tb/s（单向）；双向 51.2 Tb/s，与数据表一致。单端口 400 Gb/s = 50 GB/s；8 端口节点合计 400 GB/s 跨节点带宽。

### 案例四：NVLink 域的每卡带宽（算术，输入引自 NVIDIA 产品页）

DGX B200：14.4 TB/s ÷ 8 卡 = 1.8 TB/s/卡。GB200 NVL72：130 TB/s ÷ 72 卡 ≈ 1.81 TB/s/卡。两者一致，互相印证了 NVLink 5 每卡 1.8 TB/s 的量级。

### 案例五：Gaudi 2 的 RoCE 总量（算术，输入引自 Intel 白皮书）

24 口 × 100 Gb/s = 2,400 Gb/s = 2.4 Tbps = 300 GB/s/卡；其中 21 口用于 8 卡内全互联，3 口用于扩展——该 21+3 分配是 HL-225B 板卡形态（21×100Gbps = 2.1 Tbps），芯片本身为 24 口（HL-225H 为 24×100Gbps = 2.4 Tbps）。同口径比较：MI300X 的 Infinity Fabric 为每链路 128 GB/s 双向、每卡 7 条链路、单卡聚合 896 GB/s（8 卡环聚合 896 GB/s），高于 Gaudi 2 整卡 300 GB/s；Gaudi 2 的卡间网络走的是标准以太网 RDMA，不是私有链路，但聚合带宽低于 MI300X 的私有链路聚合。

## 工程价值

- 通信瓶颈先算量级：梯度同步、张量并行、专家并行的流量先换算成 GB，再除以链路带宽——毫秒级的答案直接决定并行策略是否成立。
- 拓扑决定算法：同机 8 卡优先 NVLink 环；跨节点优先 NDR + SHARP；小消息优先树。NCCL 默认自动选，手动 override（`NCCL_ALGO`）只在实测确认病理后使用。
- 别把 CXL 当 GPU 互联：CXL 解决内存池化与扩展，NVLink/InfiniBand 解决 GPU 间数据移动；两者叠加使用，不是互相替代。
- 买互联先看端口数与拓扑：Quantum-2 的 64 端口是双向 51.2 Tb/s 的来源；只看“400G”不看端口数与组网方式，带宽账算不全。

## 考核

1. NVLink 900 GB/s 相对 PCIe Gen5 x16 快多少倍？答：900 ÷ 128 ≈ 7.03 倍。
2. 8 卡环 all-reduce、数据量 1 GB 时每 GPU 流量多少？在 NVLink 上约耗时多少？答：2×7/8×1 = 1.75 GB；1.75 ÷ 900 ≈ 1.94 ms（忽略延迟项）。
3. NCCL 是硬件还是软件？它做什么决策？答：软件库；探测拓扑后为每次集合操作选算法（环/树等）与协议。
4. CXL 3.0 的 64 GT/s 与 PCIe 6.0 的 64 GT/s 是什么关系？答：CXL 3.0 用 PCIe 6.0 物理层，速率相同；CXL 在此之上加内存语义（缓存一致访问与内存池化），用途不同。

## 已知边界

本教材不包含任何硬件实测：全部带宽是厂商峰值理论值；all-reduce 耗时是忽略延迟项的推导值，不是 nccl-tests 的实测结果；NCCL 的环/树切换阈值、协议细节（Simple/LL/LL128）未在本轮重读 NCCL 文档原文，文中只写了算法层面的定性结论。CXL 4.0 的 128 GT/s 未逐条核对规范全文（全文需接受协议后下载）。NVLink-C2C 在 Grace Hopper 上的 900 GB/s 为产品页数字，CPU↔GPU 方向的实际可达带宽未测。RoCE 的拥塞控制与无损以太网前提（PFC/ECN）未展开。

资料索引：SRC-0010（CXL 规范）、SRC-0016（NCCL 组网排障文档，本文另引 NCCL 仓库 README）。
