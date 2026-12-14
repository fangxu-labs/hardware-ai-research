# RES-0006 GPU 微架构及计算单元

状态：M3 候审教材，未独立审核、未实测。所有数字要么由本仓库计算器算出（命令见“计算案例”），要么引自下列原始资料；未引用的数字一律不写。

原始资料：

- NVIDIA，《CUDA Programming Guide》第 1.2 章 Programming Model（docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/programming-model.html，2026-12-08 阅读）：warp 为 32 线程，SIMT 执行，分歧分支掩码（masked off），线程块以 32 的倍数指定，线程块运行在单个 SM 上，SM 组成 GPC，计算能力 9.0 及以上支持线程块簇（cluster）。
- NVIDIA，《NVIDIA Hopper Architecture In-Depth》（developer.nvidia.com/blog/nvidia-hopper-architecture-in-depth/，2022-03-22）：完整 GH100 为 144 SM、每 SM 128 FP32 CUDA Core、共 18,432 FP32 Core、每 SM 4 个第四代 Tensor Core、共 576 个、60 MB L2；H100 SXM5 为 132 SM、16,896 FP32 Core、528 Tensor Core、80 GB HBM3、50 MB L2；H100 PCIe 为 114 SM、14,592 FP32 Core、456 Tensor Core、80 GB HBM2e、50 MB L2。
- NVIDIA，H100 产品页（nvidia.com/en-us/data-center/h100/，2026-12-08 阅读）：H100 SXM：FP64 34 TFLOPS、FP32 67、TF32 Tensor Core* 989、BF16/FP16 Tensor Core* 1,979、FP8 Tensor Core* 3,958、80 GB、3.35 TB/s、TDP 最高 700 W；H100 NVL：FP8* 3,341、94 GB、3.9 TB/s、TDP 350–400 W。*表示含稀疏（with sparsity），稠密值为其一半。
- AMD，Instinct MI300X 数据表（amd.com，MI300X data sheet，2026-12-08 阅读）：CDNA 3，304 CU、19,456 流处理器、1,216 矩阵核心、192 GB HBM3、5.3 TB/s（峰值理论值）、256 MB Infinity Cache、8192 位显存接口、5.2 GT/s、750 W；FP8 峰值 5,229.8 TFLOPS（含稀疏）/ 2,614.9（稠密），FP16/BF16 2,614.9 / 1,307.4，TF32 1,307.4 / 653.7，FP64 向量 81.7、FP32 向量 163.4 TFLOPS；Infinity Fabric 卡间每链路 128 GB/s 双向，每卡 7 条链路、单卡聚合 896 GB/s。
- AMD，ROCm Compute Profiler 文档，Pipeline metrics（rocm.docs.amd.com，docs-6.3.3，2026-12-08 阅读）：“On AMD Instinct™ CDNA™ accelerators and GCN™ GPUs, the wavefront size is always 64 work-items.”（CDNA 与 GCN 上 wavefront 恒为 64 个 work-item。）
- Intel/Habana，《Intel Gaudi2 AI Accelerators》白皮书 v2.0（2023-10，cdrdv2-public.intel.com）及 Habana 架构文档（docs.habana.ai，v1.20.0）：24 个 Tensor Processor Core（TPC）、2 个 Matrix Multiplication Engine（MME）、96 GB HBM2e、2.45 TB/s、48 MB 片上 SRAM、24 个 100 Gb/s RoCE v2 网口（合计 2.4 Tbps）、PCIe Gen4 x16、600 W；支持 FP32/TF32/BF16/FP16/FP8（E4M3 与 E5M2）。
- NVIDIA，DGX B200 规格页（nvidia.com/en-us/data-center/dgx-b200/，2026-12-08 阅读）：8 块 Blackwell GPU、共 1,440 GB（每卡 180 GB）、共 64 TB/s HBM3e（每卡 8 TB/s）、FP4 Tensor Core 144 PFLOPS | 72 PFLOPS*（8 卡合计，稀疏 | 稠密）、FP8 Tensor Core 72 PFLOPS**（稀疏，稠密为一半）、NVLink 合计 14.4 TB/s、整机功耗约 14.3 kW。
- NVIDIA，GB200 NVL72 产品页（nvidia.com/en-in/data-center/gb200-nvl72/，2026-12-08 阅读）：36 个 Grace CPU + 72 块 Blackwell GPU，NVLink Switch System 提供 130 TB/s 的 GPU 间通信带宽。

## 学习目标

能画出 GPU 的执行层次（grid → block → warp/wavefront → lane）并说出每一层落在什么硬件上；能区分 CUDA Core、Tensor Core / 矩阵核心、TPC/MME 这三类计算单元的用途；能用 SM/CU 数量与每 SM 单元数验算厂商的峰值算力表；能说出 warp 分歧与 wavefront 宽度不同对核函数编写的实际影响。前置：RES-0001（Roofline）。

## 原理

GPU 是吞吐处理器：它不优化单个线程的延迟，而是用海量并发线程掩盖延迟。CUDA 编程模型把执行组织成三层：grid 是全部线程块，block 是共享片上内存、可同步的一组线程，warp 是 32 个线程的调度单位。硬件上，一个 block 的全部线程跑在**同一个 SM**（Streaming Multiprocessor）上；SM 内 warp 按 SIMT（单指令多线程）执行——32 个 lane 发同一条指令，各自处理不同数据。分支分歧时，不走某条分支的 lane 被掩码（masked off），该分支指令只以部分 lane 生效，利用率随之下降；因此 warp 内控制流一致是性能前提，不是风格建议。

一个 SM 内部的计算单元分工不同：CUDA Core 做标量 FP32/INT32 运算；Tensor Core（NVIDIA）/ 矩阵核心（AMD，MFMA 指令）做矩阵乘加，一条指令完成一小块矩阵运算，是 Transformer 中 GEMM 的算力来源；特殊函数单元（SFU）处理超越函数。峰值算力表上的 FP8/BF16 数字几乎全是矩阵单元的贡献，不是 CUDA Core 的。H100 SXM 的 FP32 峰值 67 TFLOPS 来自 16,896 个 FP32 CUDA Core，而 FP8 的 3,958 TFLOPS（含稀疏）来自 528 个第四代 Tensor Core——两个数字差近 60 倍，量的是不同的硬件。

AMD 的对应结构叫 CU（Compute Unit），执行单位叫 wavefront：CDNA 上恒为 64 个 work-item，是 NVIDIA warp 的两倍宽；一个 CU 有 4 个 16 宽 SIMD，64 宽 wavefront 的一条向量指令要占满 4 个周期。Intel Gaudi 2 则不用 SM/CU 结构：计算由 2 个 MME（矩阵乘法引擎）与 24 个可编程 TPC（张量处理核心，VLIW）分担，MME 跑 GEMM，TPC 跑其余算子。三家结构的名称不同，但问题相同：矩阵运算走专用矩阵单元，逐元素运算走向量/标量单元，访存走独立的访存管线。

厂商峰值算力默认含 2:4 结构化稀疏（sparse），稠密值为其一半。H100 产品页脚注明确标注“*With sparsity”，B200 页同样以“稀疏 | 稠密”双列标出。不区分两者，算力会被高估恰好一倍——RES-0002 已记录 FP8/INT4 混淆的同类错误。

## 计算案例

### 案例一：用 SM 数验算 H100 的核心数（算术，输入引自 Hopper 架构文章）

H100 SXM：132 SM × 128 FP32 CUDA Core/SM = 16,896 个 FP32 Core；132 SM × 4 Tensor Core/SM = 528 个 Tensor Core。与产品页一致。完整 GH100：144 × 128 = 18,432；144 × 4 = 576。PCIe 版：114 × 128 = 14,592；114 × 4 = 456。

### 案例二：warp 分歧的利用率代价（算术，规则引自 CUDA 编程指南）

一个 warp 32 个 lane。若一半线程走 `if` 分支、一半走 `else`，两条分支各以 16/32 = 50% 的 lane 利用率串行执行，该段代码的有效吞吐减半。若线程块大小不是 32 的倍数，例如 33 个线程，占 2 个 warp 槽位，第二个 warp 只有 1/32 的 lane 在工作——指南原文的结论是“很可能导致功能单元利用率次优”。

### 案例三：三块卡跑同一解码负载（由本仓库选择器算出，非硬件实测）

工作负载：7B 模型 FP8 权重，batch=1，保留序列 4096，Qwen2.5-7B 式 GQA KV（BF16），激活预留 3 GB，TPOT SLO 5 ms/token。三块卡的峰值均取**稠密**值（H100 1,979、MI300X 2,614.9、B200 4,500 TFLOPS——B200 由 DGX B200 页 8 卡 FP8 稀疏 72 PFLOPS 折算：72 ÷ 8 = 9 稀疏，稠密 4.5 PFLOPS），带宽取厂商标称（3.35、5.3、8.0 TB/s），单价 2.00 美元/小时为**假设的场景输入**（仅用于演示排序逻辑，不是市场报价）。

```bash
python3 -c "import sys; sys.path.insert(0, 'tools'); from capacity import WeightSpec, KVSpec; from selector import GPUCandidate, Workload, select; w = Workload(weight=WeightSpec(params=7_000_000_000, dtype='fp8'), kv=KVSpec(layers=28, family='gqa', kv_heads=4, q_heads=28, head_dim=128, dtype='bf16'), batch=1, seq_len=4096, slo_tpot_ms=5.0, activations_bytes=3_000_000_000); cands = [GPUCandidate(name='H100-SXM', peak_tflops=1979.0, bandwidth_tbps=3.35, vram_bytes=80_000_000_000, price_per_hour_usd=2.0), GPUCandidate(name='MI300X', peak_tflops=2614.9, bandwidth_tbps=5.3, vram_bytes=192_000_000_000, price_per_hour_usd=2.0), GPUCandidate(name='B200', peak_tflops=4500.0, bandwidth_tbps=8.0, vram_bytes=180_000_000_000, price_per_hour_usd=2.0)]; print(select(cands, w))"
# 三卡均为 SURVIVOR：H100-SXM 2.09/2.99 ms、MI300X 1.32/1.89 ms、B200 0.88/1.25 ms（峰值/0.7 可达 TPOT 下界）；情景成本 1.6584/1.0482/0.6944 美元/百万 token
```

结果（选择器 `select()` 输出）：

| 卡 | TPOT 时延下界（峰值 / 0.7 可达带宽） | 瓶颈 | 结论 |
|---|---|---|---|
| H100 SXM | 2.09 / 2.99 ms | 带宽 | SURVIVOR |
| MI300X | 1.32 / 1.89 ms | 带宽 | SURVIVOR |
| B200 | 0.88 / 1.25 ms | 带宽 | SURVIVOR |

三者排序 B200 > MI300X > H100，场景成本 0.6944 / 1.0482 / 1.6584 美元/百万 token（假设单价下的场景估算）。教训：峰值算力差 2.3 倍（1,979 对 4,500），TPOT 时延下界只差 2.4 倍且完全由带宽决定——batch=1 解码的算术强度只有 2 FLOP/字节（`tools/selector.py` 的 Roofline 模型），三块卡全是带宽瓶颈，矩阵单元的算力差距在这里不起作用。结论仍是“幸存、待实测”，不是“买 B200”。

### 案例四：B200 单卡 FP4/FP8 稠密算力折算（算术，输入引自 DGX B200 页）

FP4：144 PFLOPS（稀疏，8 卡）÷ 8 = 18 PFLOPS 稀疏/卡，稠密 9 PFLOPS/卡。FP8：72 ÷ 8 = 9 稀疏，稠密 4.5 PFLOPS/卡。折半依据是 NVIDIA 产品页的稀疏标注惯例（H100 页脚注 “*With sparsity”）。

## 工程价值

- 读算力表先问三件事：含不含稀疏、是哪个精度、是哪个单元。FP8 峰值与 FP32 峰值不是同一硬件的两种说法，混用会把选型算错一个数量级。
- 写核函数先问 warp/wavefront 宽度：NVIDIA 上块大小取 32 的倍数，CDNA 上取 64 的倍数；跨平台代码读 `warpSize` 而不是 hardcode 32。分歧分支与非合并访存是同一类错误：lane 空转。
- 选型时先判断瓶颈再比算力：解码 batch 小时带宽定胜负（案例三），prefill 或大 batch 时才轮到矩阵单元算力出场。RES-0010 会展开这个分界。
- 非 NVIDIA 路线要单独建模：Gaudi 的 MME/TPC 分工、CDNA 的 wave64 与 MFMA、以及各自的软件栈成熟度，都不在 CUDA 编程指南的适用范围内。

## 考核

1. H100 SXM 有多少 SM、多少 FP32 CUDA Core、多少 Tensor Core？答：132 SM、16,896 FP32 Core、528 个第四代 Tensor Core。
2. 一个 warp 中一半线程走 `if`、一半走 `else`，执行效率如何变化？答：两条分支串行执行，各以 16/32 = 50% lane 利用率运行，该段有效吞吐减半。
3. H100 产品页的 FP8 3,958 TFLOPS 是稠密值吗？稠密值是多少？答：不是，是含 2:4 稀疏的值；稠密为 1,979 TFLOPS。
4. 案例三中三块卡峰值算力差 2.3 倍，为什么 TPOT 时延下界的差距完全由带宽决定？答：batch=1 解码算术强度仅 2 FLOP/字节，Roofline 上界取 `min(峰值算力, 带宽 × 强度)`，带宽项更小，三块卡全是带宽瓶颈。

## 已知边界

本教材不包含任何硬件实测：全部峰值算力是厂商理论值，含稀疏标注按产品页脚注折半，未在真机上验证；选择器结论是“在简化 Dense 同步解码模型下的上界”，不是实测 TPOT，购买前仍需实测。Gaudi 2 的 TPC/MME 内部细节（如 MME 的具体矩阵分块）未展开，引用的只是白皮书的架构级数字。CDNA wavefront 宽度引自 ROCm Profiler 文档，RDNA 消费级 GPU 的 wavefront 宽度（32）不在本篇范围内。国内加速器（如华为 Ascend 910B）未纳入正文：华为未发布完整数据表，二手资料对带宽的说法在 1.2–1.6 TB/s 之间冲突，无法采信单一数字，见验证日志。

资料索引：SRC-0006（CUDA 编程指南）、SRC-0007（ROCm 兼容性矩阵，本文另引 ROCm Profiler 文档）、SRC-0028（DGX Spark 硬件概览，GB10 数据见 RES-0004）。
