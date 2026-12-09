# RES-0012 CPU指令集与微架构

状态：M3 候审教材，未独立审核、未实测。所有数字要么由本仓库计算器算出（命令见“工程案例”），要么引自下列原始资料；未引用的数字一律不写。

原始资料：

- Intel，《Intel Architecture Instruction Set Extensions Programming Reference》，编号 319433-023（2015-08，2026-12-08 阅读；Intel 官方文档，德州大学奥斯汀分校课程镜像）：AVX-512 为 512 位宽 SIMD 寄存器、32 个 SIMD 寄存器、8 个 opmask 寄存器、EVEX 编码；AVX-512 Foundation 为 AVX/AVX2 的扩展，支持 512 位向量寄存器、64 位模式下最多 32 个向量寄存器、以 opmask 寄存器做条件处理。
- Intel，Daniel Towner 等，《Intel AVX-512 – FP16 Instruction Set for Intel Xeon Processor-Based Products Technology Guide》，修订版 004（2024-03，2026-12-08 阅读）：AVX-512 FP16 指令集加入第 4 代 Intel Xeon 可扩展处理器；支持 16 位半精度 IEEE-754 浮点通用数值运算，补足已有的 32 位与 64 位浮点指令；每元素位数越少，同一指令处理的元素越多，计算吞吐越高，精度与速度可 trade-off。
- Arm，《From Arm Neon to SVE》，learn.arm.com（2026-12-08 阅读）：Neon 为 32 个 128 位寄存器 V0–V31；SVE 为向量长度无关（vector-length agnostic）扩展，向量宽度 128 至 2048 位；SVE 不是 Neon 的扩展，而是 Arm v8-A 的一个独立可选扩展，有全新指令编码；SVE 寄存器 Z0–Z31、谓词寄存器 P0–P15（1 位/字节），有首错寄存器 FFR；`whilelo` 生成谓词做循环控制，余量循环由谓词消除。
- Arm，《Introduction to SVE》，developer.arm.com（发布 2025-02-06，更新 2025-02-11，2026-12-08 阅读）：SVE 逐通道谓词，16 个谓词寄存器 P0–P15，`/M` 合并（非活动元素保留原值）与 `/Z` 置零两种语义；支持 gather-load 与 scatter-store（向量作基址与偏移）；谓词驱动循环控制；首错向量访存（`LDFF1D`）与 FFR 做软件推测访存；水平归约有严格顺序（`FADDA`）与成对树形（`FADDV`）两种，舍入结果可能不同。
- RISC-V International，《"V" Standard Extension for Vector Operations, Version 1.0》，RISC-V 已批准规范库（v20250508 版，2026-12-08 阅读）：向量扩展增加 32 个向量寄存器 v0–v31 与 7 个非特权 CSR（`vstart`、`vxsat`、`vxrm`、`vcsr`、`vtype`、`vl`、`vlenb`）；实现定义参数 ELEN ≥ 8（2 的幂）、VLEN ≥ ELEN（2 的幂，不大于 2^16）；必须支持 LMUL 整数值 1、2、4、8；`vsetvli`/`vsetivli`/`vsetvl` 设置 `vl` 与 `vtype`；同一份二进制可在 VLEN 不同的 hart 上移植执行（在约束条件下）。

## 学习目标

能说出 x86-64、Arm、RISC-V 三种指令集在向量扩展上的结构差别（固定宽度 vs 长度无关）；能算出一条向量寄存器装多少个指定精度的元素；能用 DDR 带宽公式算出 CPU 推理的解码时延下界，并说出为什么 CPU 推理常先撞带宽墙而不是算力墙；能判断一个 CPU 方案是否值得为推理任务选型。前置：RES-0002（量化）、RES-0003（注意力与 KV）、RES-0011（CPU 内存通道与 NUMA）。

## 底层原理

指令集（ISA）是软件与硬件的契约：它规定指令编码、寄存器、寻址与内存模型，不规定微架构如何实现。同一 ISA 可以有乱序、多发射、不同流水线的多种实现；同一微架构思想也可以出现在不同 ISA 上。选型时把 ISA 与微架构分开谈：ISA 决定软件能不能跑、向量代码长什么样；微架构与内存系统决定跑多快。

三家向量路线的根本差别在“向量长度由谁定”：

- **x86-64 / AVX-512：固定 512 位。** 程序员与编译器知道寄存器恰好 512 位宽：一条 ZMM 寄存器装 32 个 FP16、16 个 FP32 或 8 个 FP64；32 个 ZMM 寄存器（ZMM0–ZMM31）；8 个 opmask 寄存器（k0–k7）逐元素谓词，EVEX 编码支持掩码、广播、嵌入式舍入。优点是行为完全确定、编译器好排布；代价是换代加宽就要新指令集（128 位 SSE → 256 位 AVX → 512 位 AVX-512），旧二进制不能自动吃到新宽度。
- **Arm / SVE：长度无关，128 至 2048 位。** 同一份 SVE 二进制在 128 位与 2048 位实现上都能跑，运行时用 `svcntb()` 之类查询实际向量长度；谓词寄存器 P0–P15 逐通道控制，`whilelo` 把循环边界变成谓词，尾部不足一个向量的部分不再需要标量余量循环；gather/scatter 直接支持非连续访存；首错访存（first-fault load）允许推测越界读而不立即 fault。代价是编译器与程序员不能假设宽度，性能随实现宽度变化，同一份代码在不同芯片上速度可能差很多。
- **RISC-V / RVV 1.0：长度无关，运行时配置。** 32 个向量寄存器 v0–v31，寄存器位宽 VLEN 由实现定（2 的幂，不大于 2^16 位）；`vsetvli` 在运行前设置元素宽度 SEW、寄存器分组倍数 LMUL 与本次向量长度 `vl`，硬件返回实际能处理的 `vl`，软件按返回的 `vl` 步进（strip-mining）；LMUL 把多个寄存器编为一组，一条指令处理更长的逻辑向量。RVV 与 SVE 同属长度无关路线，差别在配置方式：RVV 用 `vtype`/`vl` 寄存器显式配置，SVE 用谓词与运行时查询。

三者之外还有一条共性：向量宽度只决定“一次算多少个元素”，不决定“数据来得多快”。CPU 推理的解码阶段每步要把整份权重从内存读一遍，权重流量 W 除以内存带宽 B 就是时延下界（前置：RES-0002 的 TPOT ≥ W / B）。向量单元再宽，也只能在数据到达之后加速计算；数据没到，宽向量空转。这就是 CPU 推理的带宽瓶颈：瓶颈不在 SIMD，而在 DDR 通道数与传输率。

## 可验证公式

- 权重体积（前置：RES-0002）：W = P × b × (1 + m)。P 为参数量，b 为每参数字节数（BF16 为 2，FP8 为 1，INT4 为 0.5），m 为量化元数据占比（本篇取 0）。
- 单通道 DDR 带宽（前置：RES-0011）：B_通道 = MT/s × 8 字节。64 位数据通道，每传输一次传 8 字节；MT/s 是每秒传输次数，不是时钟 MHz。
- 多通道聚合带宽：B = B_通道 × 通道数。只插满一半通道，带宽同比减半；双路总量不等于单任务可获得的带宽（前置：RES-0011）。
- 向量寄存器元素数：N = 向量位宽 ÷ 元素位宽。AVX-512（512 位）：FP16 为 32 个，FP32 为 16 个，FP64 为 8 个；SVE（宽度 V 位）：FP32 为 V ÷ 32 个。
- RVV 逻辑向量长度上限：VLMAX = LMUL × VLEN ÷ SEW。VLEN 为寄存器位宽，SEW 为元素位宽，LMUL 为寄存器分组倍数。
- 解码时延下界（batch=1，只计权重流量）：TPOT ≥ W ÷ B。KV 流量、算子与调度开销未计入，是下界不是实测。

## 工程案例

### 案例一：一条向量寄存器装多少元素（寄存器位宽除法，手算复核见验证日志）

| 扩展 | 向量位宽 | FP16/寄存器 | FP32/寄存器 | FP64/寄存器 |
|---|---|---|---|---|
| AVX-512 | 512 位（固定） | 32 | 16 | 8 |
| SVE（取 512 位实现） | 512 位 | 32 | 16 | 8 |
| SVE（取 2048 位实现） | 2048 位 | 128 | 64 | 32 |
| RVV（VLEN=256，SEW=32，LMUL=1） | 256 位 | — | 8 | — |
| RVV（VLEN=256，SEW=32，LMUL=4） | 256 位 × 4 组 | — | 32 | — |

结论：同样 512 位实现，AVX-512 与 SVE 每寄存器元素数相同；差别不在算术，而在 SVE 的宽度运行时才定、同一份二进制可移植，AVX-512 的宽度编译时已定。RVV 的 VLMAX 随 LMUL 成倍放大，但代价是占用更多寄存器组（LMUL=4 时一组占 4 个寄存器）。

### 案例二：CPU 推理的带宽墙——DDR5-4800，8 通道 vs 4 通道（计算器 + 手算）

```bash
python3 tools/capacity.py weights --params 7000000000 --dtype bf16
# {"bytes": 14000000000, "GB": 14.0, ...}
python3 tools/capacity.py weights --params 7000000000 --dtype fp8
# {"bytes": 7000000000, "GB": 7.0, ...}
python3 tools/capacity.py weights --params 7000000000 --dtype int4
# {"bytes": 3500000000, "GB": 3.5, ...}
```

DDR5-4800 单通道带宽 = 4800 × 8 = 38,400 MB/s = 38.4 GB/s；8 通道聚合 307.2 GB/s，4 通道聚合 153.6 GB/s（手算复核见验证日志）。7B 模型 batch=1 解码时延下界（只计权重流量）：

| 模型精度 | 权重 W | 8 通道 307.2 GB/s | 4 通道 153.6 GB/s |
|---|---|---|---|
| 7B BF16 | 14.0 GB | 45.57 ms/token | 91.15 ms/token |
| 7B FP8 | 7.0 GB | 22.79 ms/token | 45.57 ms/token |
| 7B INT4 | 3.5 GB | 11.39 ms/token | 22.79 ms/token |
| 70B BF16（对照） | 140.0 GB | 455.73 ms/token | 911.46 ms/token |

结论：通道数减半，时延下界翻倍；量化把 W 减半，时延下界也减半。70B BF16 在 8 通道 DDR5 上也要 455.73 ms/token——CPU 跑 70B 解码不是“慢一点”，而是比交互可用线慢一个数量级。同一 7B BF16 在 H100 SXM（3.35 TB/s，前置：RES-0008）上时延下界为 4.18 ms/token，约为 8 通道 DDR5 的 1/11：差距来自带宽，不来自 SIMD 宽度。

### 案例三：选择器实测——7B BF16 在 H100 上能否满足 50 ms SLO（本仓库选择器）

```bash
python3 -c "import sys; sys.path.insert(0, 'tools'); from capacity import WeightSpec, KVSpec; from selector import GPUCandidate, Workload, select; w = Workload(weight=WeightSpec(params=7000000000, dtype='bf16'), kv=KVSpec(layers=28, family='gqa', kv_heads=4, q_heads=28, head_dim=128, dtype='bf16'), batch=1, seq_len=4096, slo_tpot_ms=50.0); c = GPUCandidate(name='H100-SXM', peak_tflops=989.0, bandwidth_tbps=3.35, vram_bytes=80000000000, price_per_hour_usd=0.0); print(select([c], w))"
# verdict SURVIVOR；bottleneck bandwidth；tpot_bound_ms_peak 4.18；tpot_bound_ms_achievable 5.97（可达带宽按峰值 0.7 计）；kv_bytes 234881024；max_batch_at_this_vram 280
```

手算复核：batch=1、序列 4096 时 KV = 28 层 × 2 × 4 头 × 128 维 × 2 字节 × 4096 = 234,881,024 字节，与选择器输出一致；权重 14.0 GB ÷ 3.35 TB/s = 4.18 ms，与 `tpot_bound_ms_peak` 一致。`price_per_hour_usd` 置 0，本轮不评估成本，选择器的成本字段作废。选择器只支持 Dense 同步解码；CPU 推理不在选择器建模范围内，案例二的 CPU 时延下界是手工 Roofline 计算，不可与选择器的 GPU 结论混为同一口径。

## 适用边界

- 本篇的 CPU 推理结论只在“batch=1、每步完整读权重、瓶颈在内存带宽”的简化模型下成立。batch 增大后权重被多序列分摊，瓶颈可能转向计算或 KV；prefill 阶段算术强度高，瓶颈也不同（前置：RES-0003）。
- AVX-512 的具体子集（F、BW、VL、VNNI、BF16、FP16）因处理器世代而异：某台机器支持 AVX-512 不等于支持全部子集，上机前用 CPUID 核对；本篇不列各世代的子集清单。
- SVE/SVE2、RVV 的实际性能取决于实现的向量宽度与内存系统：同一份长度无关二进制在 128 位与 2048 位实现上速度可以差一个数量级，选型必须问清实现宽度，不能只看 ISA 名字。
- NUMA、绑核、内存插槽配置对 CPU 推理的影响见前置：RES-0011；本篇的聚合带宽是理论峰值，可达带宽低于峰值，案例中的时延是下界。

## 考核

1. AVX-512 一条 ZMM 寄存器能装几个 FP16、几个 FP32？答：32 个 FP16，16 个 FP32；另有 32 个 ZMM 寄存器与 8 个 opmask 寄存器。
2. SVE 与 AVX-512 在向量长度上的根本差别是什么？答：AVX-512 固定 512 位，SVE 长度无关（128 至 2048 位），同一份二进制可在不同宽度实现上运行，运行时查询实际宽度。
3. RVV 中 VLEN=256、SEW=32、LMUL=4 时 VLMAX 是多少？答：4 × 256 ÷ 32 = 32 个元素；代价是一组占 4 个寄存器。
4. DDR5-4800、8 通道时 7B BF16（14.0 GB）解码时延下界是多少？只插 4 通道呢？答：45.57 ms/token；91.15 ms/token。为什么？答：带宽减半，TPOT ≥ W ÷ B 翻倍。

## 已知边界

本教材不包含任何硬件实测：全部时延是带宽下界，不是实测 TPOT；选择器案例的 H100 峰值算力输入 989 TFLOPS 取 NVIDIA 官方标称 BF16 含 2:4 稀疏值 1,979 TFLOPS 的一半，本轮未直接打开 NVIDIA 产品页核对该标称值，但结论对该输入不敏感（瓶颈在带宽，算力界 989 TFLOPS 远高于带宽界 3.35 TFLOP/s）。名义 7B 口径：本文权重数学用 params = 7,000,000,000（BF16 14.0 GB）；真实 Qwen2.5-7B 为 7,615,616,512 参数，BF16 权重实为 15.23 GB，高约 8.8%。KV 数学用真实配置（28 层、4 KV 头、128 维）。x86-64 与 Arm 的标量指令编码细节（变长 vs 定长）、各世代 AVX-512 子集清单、SVE2 新增指令、RVV 矩阵扩展的标准化进展未在本轮核对原始规范，文中未引用。CPU 的实测可达带宽、AVX-512 降频行为、具体型号的 DDR 通道数与 NUMA 拓扑须按目标机器实测（前置：RES-0011 的只读核查命令）。
