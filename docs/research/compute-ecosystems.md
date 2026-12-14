# RES-0014 CUDA、ROCm、CANN计算生态

状态：M3 候审教材，未独立审核、未实测。所有数字要么由本仓库计算器算出（命令见“工程案例”），要么引自下列原始资料；未引用的数字一律不写。

原始资料：

- NVIDIA，《CUDA C++ Programming Guide》，PG-02829-001_v11.0（2020-08，2026-12-08 阅读）：CUDA C++ 以三层抽象为核心——线程组层次、共享内存、屏障同步；kernel 用 `__global__` 定义，以 `<<<...>>>` 执行配置启动；线程层次为 grid → block → thread，threadIdx/blockIdx/blockDim/gridDim 为内置变量，一个 block 最多 1024 线程，block 之间须可独立执行（任意顺序、并行或串行）；内存层次分本地、共享、全局、常量与纹理内存；nvcc 为 CUDA 编译驱动，设备代码编为 PTX 与 SASS，主机代码交系统 C++ 编译器。
- NVIDIA，《NVIDIA HPC SDK Version 25.5 Documentation》，docs.nvidia.com（2026-12-08 阅读）：cuBLAS 为 GPU 加速的 BLAS 实现，提供标准 BLAS API，含批量操作、多 GPU 与混合/低精度执行扩展；NCCL 为多 GPU 与多节点集合通信原语库，针对 NVIDIA GPU 优化；Blackwell 与 Hopper 架构调优指南均说明新架构保留并扩展了同一 CUDA 编程模型。
- NVIDIA，《cuDNN Developer Guide》，PG-06702-001_v8.8.0（2024-04，2026-12-08 阅读）：cuDNN 为深度神经网络的 GPU 加速原语库；cuDNN 8 起增加 Graph API，用户以算子图表达计算而非从固定 API 调用中挑选，引擎（engine）执行图，支持算子融合；FP16 输入的张量运算可在 FP32 中累加；另有 C API 与开源 C++ 前端两层接口。
- AMD，《HIP Programming Manual》，ROCm 5.7.1，rocm.docs.amd.com（2026-12-08 阅读）：`hipHostMalloc` 分配固定（pinned）主机内存，可映射进全部 GPU 地址空间，GPU 可直接访问；相干（coherent）与非相干（non-coherent）两种主机内存：前者支持核内细粒度同步，后者可被 GPU 缓存但只在命令边界同步；`hipMallocManaged` 统一内存（Linux HMM 机制），单指针供 CPU 与 GPU 共享；HIP 支持流内存操作、运行时编译（hipRTC）与图（HIP graph）；Direct Dispatch 自 ROCm 4.4 起在 Linux 默认启用。
- AMD，《What is ROCm?》，ROCm 6.4.2，rocm.docs.amd.com（2025-07-08，2026-12-08 阅读）：ROCm 为主要由开源软件组成的软件栈，提供从底层 kernel 到高层应用的 AMD GPU 编程工具；HIP 为异构计算可移植接口，另支持 OpenCL 与 OpenMP；库组件含 MIOpen（开源深度学习库）、MIGraphX（图推理引擎）、Composable Kernel、RCCL（多 GPU 与多节点集合通信原语独立库）、hipBLAS/rocBLAS、hipCUB/rocPRIM；工具含 HIPIFY（把 CUDA 源码译为可移植 HIP C++）。
- Huawei，《Programming Model》，CANN Community Edition 9.1.X，hiascend.com（2026-12-08 阅读）：Host 为 x86 或 Arm 服务器 CPU，Device（NPU）通过 PCIe 或 HCCS（Huawei Cache Coherence System）连接；Host 与 Device 各有独立内存空间，须显式调用内存拷贝 API；异步并行执行，Host 派发任务后立即返回，任务进流（stream）执行，同一流内按序、不同流并行；典型调用序列为 `aclrtSetDevice`、`aclrtCreateStream`、`aclrtMallocHost`、`aclrtMalloc`、`aclrtMemcpy`、kernel 启动、`aclrtSynchronizeStream`、`aclrtFree`；context 与 device 为 N:1，stream 与 context 为 N:1，线程一次只能关联一个 context。
- Huawei，《Kernel Function》，CANN Commercial Edition 8.0.0，hiascend.com（2026-12-08 阅读）：Ascend C 的 kernel 函数以 `__global__` 与 `__aicore__` 限定，指针参数以 `__gm__` 限定（指向全局内存），以 `<<<blockDim, l2ctrl, stream>>>` 启动；blockDim 取值 1–65535，指定执行 kernel 的核数；算子逻辑为数据从全局内存搬到本地内存、用 Ascend C 计算 API 计算、结果搬回全局内存；AI 处理器含 AI Core、AI CPU、DVPP、随机数发生器等多种加速器。

## 学习目标

能说出 CUDA、ROCm、Ascend C 三种编程模型在 host/device 分工、kernel 定义、流与同步上的对应关系；能把同一份推理工作负载（权重 + KV + batch）映射到三方栈而不重算容量账；能说出三方数学库与集合通信库的对应位置（BLAS、深度学习原语、集合通信）；能判断一段代码从 CUDA 迁到 HIP 或 Ascend C 时哪些要改、哪些不用改。前置：RES-0002（量化）、RES-0003（注意力与 KV）、RES-0012（CPU 指令集与微架构）。

## 底层原理

三个生态解决的是同一个问题：主机 CPU 如何指挥一台带自己内存的加速器算东西。答案的结构也相同，只是拼写不同：

| 概念 | CUDA（NVIDIA） | ROCm / HIP（AMD） | CANN / Ascend C（华为） |
|---|---|---|---|
| 主机与设备 | host CPU + device GPU，内存空间分离 | host + device，内存空间分离；另有统一内存 `hipMallocManaged` | host（x86/Arm CPU）+ device（NPU），内存空间分离；以 PCIe 或 HCCS 连接 |
| kernel 定义 | `__global__` 函数 | `__global__` 函数（HIPIFY 可译 CUDA 源码） | `__global__ __aicore__` 函数，指针加 `__gm__` |
| 启动语法 | `kernel<<<grid, block>>>(args)` | 与 CUDA 相同形态（见 HIP RTC 示例） | `kernel<<<blockDim, l2ctrl, stream>>>(args)` |
| 并行层次 | grid → block（≤1024 线程）→ thread；block 须独立执行 | 与 CUDA 对应的 grid/block/thread 层次 | blockDim 指定核数；同一 kernel 在多核上并行执行同一份代码 |
| 流与同步 | stream；同一流内按序 | stream；每线程默认流；Direct Dispatch 降低启动延迟 | stream；同一流内严格 FIFO，不同流并行；`aclrtSynchronizeStream` 同步 |
| 设备内存分配 | `cudaMalloc` / `cudaMemcpy` / `cudaFree` | `hipMalloc`；固定主机内存 `hipHostMalloc` | `aclrtMalloc` / `aclrtMallocHost` / `aclrtMemcpy` / `aclrtFree` |
| 矩阵乘法库 | cuBLAS（BLAS，含批量与低精度扩展） | hipBLAS（编排层）/ rocBLAS（实现） | 本篇未核对对应 BLAS 库的官方文档，见已知边界 |
| 深度学习原语库 | cuDNN（卷积、注意力、matmul、池化、归一化；Graph API 融合） | MIOpen（开源深度学习库）；MIGraphX（图推理引擎） | Ascend C 自定义算子（全局内存 → 本地内存 → 计算 → 全局内存） |
| 集合通信库 | NCCL（多 GPU/多节点集合通信原语） | RCCL（多 GPU/多节点集合通信原语独立库） | 本篇未核对对应集合通信库的官方文档，见已知边界 |

三条可迁移的结论：其一，host/device 分离内存 + 异步流 + 显式拷贝是三方共有的模型，换生态主要改 API 拼写，不改程序结构；其二，kernel 的并行层次（grid/block/thread 或 blockDim 核数）决定的是“工作如何分”，不决定“数据多大”，容量账与生态无关；其三，数学库与集合通信库是框架之下的承重层：推理引擎的 GEMM 走 BLAS 库、注意力走深度学习原语库、多卡并行走集合通信库，换生态时这三层须逐一对齐版本，框架版本钉住库版本。

## 可验证公式

- 权重体积（前置：RES-0002）：W = P × b × (1 + m)。P 为参数量，b 为每参数字节数，m 为量化元数据占比（本篇取 0）。W 与生态无关：同一模型在 CUDA、ROCm、CANN 上权重字节数相同。
- 解码时延下界（batch=1，只计权重流量）：TPOT ≥ W ÷ B。B 为目标内存层带宽；KV 流量、算子与调度开销未计入，是下界不是实测。
- KV 体积（前置：RES-0003）：按注意力结构分族计算，MHA/GQA/MQA/MLA 各有不同的每 token 字节数；本篇案例用计算器算出，不手写公式。
- 算术强度（Roofline，前置：RES-0001 的思路）：I = FLOPs ÷ 字节数；batch=1 解码时 I = 2P ÷ W = 2 ÷ b（BF16 时 b=2，故为 1 FLOP/字节），远低于加速器的 ridge 点，解码受带宽限制——这一结论在三方硬件上都成立，因为它只依赖 W 与 B，不依赖 API。

## 工程案例

### 案例一：同一工作负载，三方容量账相同（计算器）

```bash
python3 tools/capacity.py weights --params 7000000000 --dtype bf16
# {"bytes": 14000000000, "GB": 14.0, ...}
python3 tools/capacity.py kv --layers 28 --family gqa --kv-heads 4 --q-heads 28 --head-dim 128 --dtype bf16 --batch 16 --seq-len 4096
# {"bytes": 3758096384, "GB": 3.7581, "per_token_bytes": 57344, ...}
python3 tools/capacity.py maxbatch --layers 28 --family gqa --kv-heads 4 --q-heads 28 --head-dim 128 --dtype bf16 --seq-len 4096 --kv-budget-bytes 66000000000
# {"max_batch": 280, ...}
```

7B BF16 权重 14.0 GB；batch=16、序列 4096 时 KV 3.7581 GB，每 token 57,344 字节；KV 预算 66.0 GB（80.0 GB 显存减 14.0 GB 权重）时最大 batch 为 280。手算复核：每序列 KV = 28 × 2 × 4 × 128 × 2 × 4096 = 234,881,024 字节；66,000,000,000 ÷ 234,881,024 = 281.0，向下取整为 280，与计算器一致。结论：容量账只由模型结构与精度决定，与用 CUDA、HIP 还是 Ascend C 写代码无关；生态选型改变的是 API 与库支持，不改变这张表。

### 案例二：同一段逻辑，三种拼写（只写本轮读过的 API）

CUDA（编程指南 v11.0）：主机分配设备内存、拷贝输入、启动 kernel、拷贝回结果、释放；`cudaMalloc`、`cudaMemcpy(…, cudaMemcpyHostToDevice)`、`kernel<<<grid, block>>>`、`cudaMemcpy(…, cudaMemcpyDeviceToHost)`、`cudaFree`。HIP（编程手册 5.7.1）：同一结构，内存 API 拼写为 `hip` 前缀；固定主机内存用 `hipHostMalloc`，统一内存用 `hipMallocManaged`；HIPIFY 可把 CUDA 源码译为可移植 HIP C++，移植的起点是改前缀与编译驱动，不是重写算法。CANN（编程模型 9.1.X）：`aclrtSetDevice(0)` 建默认 context 与默认流，`aclrtMallocHost` 与 `aclrtMalloc` 分配两端内存，`aclrtMemcpy` 同步拷贝，kernel 以 `<<<numBlocks, nullptr, stream1>>>` 派发，`aclrtSynchronizeStream(stream1)` 等待完成，`aclrtFree` / `aclrtFreeHost` 释放。Ascend C 算子（8.0.0）：kernel 内先把数据从全局内存搬到本地内存，再调计算 API，最后搬回全局内存——与 CUDA 的共享内存分块是同一思想的不同拼写。

### 案例三：库的对应位置——框架之下三层

推理引擎调用链（按本轮读过的官方文档描述）：GEMM 走 BLAS 层（CUDA 为 cuBLAS，ROCm 为 hipBLAS/rocBLAS）；注意力、卷积、归一化等深度学习原语走原语层（CUDA 为 cuDNN，含 Graph API 融合；ROCm 为 MIOpen，图推理走 MIGraphX）；多卡并行走集合通信层（CUDA 为 NCCL，ROCm 为 RCCL）。三层缺一不可：只换 kernel 语言、不换库，等于只搬了顶层；框架版本钉住库版本，升级须三层一起核对。CANN 的对应 BLAS 与集合通信库未在本轮核对官方文档，本篇不写其名称与对应关系。

## 适用边界

- 本篇只对照编程模型与库的位置，不做三方性能对比：没有任何可验证的同口径来源支撑“某生态比某生态快 X%”的说法，三方性能数字一律不写；任何此类数字须在同一模型、同一精度、同一 batch、同一硬件代际下实测。
- CUDA 编程指南引文为 v11.0（2020-08），较旧；HPC SDK 25.5 的架构调优指南说明 Blackwell 与 Hopper 保留并扩展了同一 CUDA 编程模型，模型层面的结论仍适用，API 细节须按目标 CUDA 版本核对。
- HIP 的可移植性以 HIPIFY 翻译为桥梁，不等于零改动：设备属性查询、warp 尺寸、库 API 前缀、编译驱动（hipcc 与 nvcc）仍须逐项核对；本篇未核对 HIP 的 kernel 启动 API 全貌。
- CANN 的版本差异须注意：编程模型引文为社区版 9.1.X，Ascend C 算子引文为商业版 8.0.0，两者版本号不同，API 细节须按目标 CANN 版本核对；NPU 的具体加速器种类（AI Core、AI CPU、DVPP 等）因处理器世代而异。

## 考核

1. CUDA、HIP、Ascend C 的 kernel 启动语法各是什么？答：CUDA 为 `kernel<<<grid, block>>>`；HIP 与 CUDA 同形态；Ascend C 为 `kernel<<<blockDim, l2ctrl, stream>>>`，且 kernel 须加 `__global__ __aicore__` 限定。
2. 7B BF16 权重 14.0 GB，batch=16、序列 4096 时 KV 多少？KV 预算 66.0 GB 时最大 batch 多少？答：KV 3.7581 GB；最大 batch 280。换生态后这些数字变吗？答：不变，容量账与生态无关。
3. cuBLAS、cuDNN、NCCL 在推理调用链里各处什么位置？ROCm 的对应库是什么？答：cuBLAS 管 GEMM，cuDNN 管深度学习原语（含 Graph API 融合），NCCL 管多卡集合通信；ROCm 对应为 hipBLAS/rocBLAS、MIOpen（图推理另有 MIGraphX）、RCCL。
4. 为什么本篇不写三方性能对比数字？答：没有可验证的同口径来源；性能对比须在同一模型、精度、batch 与硬件代际下实测。

## 已知边界

本教材不包含任何硬件实测与任何三方性能对比数字。名义 7B 口径：本文权重数学用 params = 7,000,000,000（BF16 14.0 GB）；真实 Qwen2.5-7B 为 7,615,616,512 参数，BF16 权重实为 15.23 GB，高约 8.8%。KV 数学用真实配置（28 层、4 KV 头、128 维）。CANN 的 BLAS 对应库与集合通信库、Ascend NPU 的算子库全貌、HIP 的 kernel 启动 API 全貌、cuBLASLt 与 cuDNN 前端 API 的细节未在本轮核对原始文档，文中未引用。CUDA 编程指南引文 v11.0 较旧，API 细节须按目标 CUDA 版本核对；CANN 引文横跨社区版 9.1.X 与商业版 8.0.0，版本差异须按目标版本核对。框架（PyTorch、vLLM 等）在三方栈上的实际支持矩阵未在本轮核对，不在本篇结论范围内。
