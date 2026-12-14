# 软件生态研究（候审）

状态 M3。本页只写 2026-12-09 核对过的事实；版本号是快照，
变化快，采购与部署前须重新核对。未核对的写未知，不编造。

## 版本快照（核查日期 2026-12-09）

| 组件 | 版本 | 发布/核查日期 | 来源性质 |
|---|---|---|---|
| CUDA Toolkit | 13.5（cudart/nvcc 13.5.37） | 2026-12-09 核对 | 第三方核查记录 |
| ROCm | 10.2.0 | 2026-12-02 发布 | 第三方核查记录 |
| PyTorch | 2.15 | 2026-12-09 核对 | 第三方核查记录（ROCm 10.2.0 支持清单） |
| vLLM | v0.34.0 | 2026-11-16 发布 | 第三方核查记录（GitHub 发布） |
| SGLang | 1.0.0 | 2026-12-01/04 发布 | 第三方核查记录（GitHub 发布） |
| llama.cpp | v1.0.0 | 2026-11-13 发布 | 第三方核查记录（GitHub 发布） |
| Ollama | v0.40.19 | 2026-11-26 发布 | 第三方核查记录 |

注意：ROCm 10.2.0 发布时捆绑的 vLLM 是 0.32.0、SGLang 是
0.5.21；vLLM 最新版 0.34.0 与 SGLang 1.0.0 是独立发布的版本，
两者不要混为同一时间点的配套版本。

## CUDA 与 ROCm 栈分层

两家厂商都把“驱动”与“SDK”分开安装；版本号不等于其中每个
组件的版本（第三方栈对照记录，2026-12-09 核对）：

| 层 | NVIDIA（CUDA） | AMD（ROCm） |
|---|---|---|
| 内核驱动 | `nvidia.ko`、`nvidia-uvm.ko` | `amdgpu`（计算部分为 KFD） |
| 用户态驱动 | CUDA 驱动 `libcuda.so`（可 JIT 编译 PTX） | ROCr（HSA 运行时 `libhsa-runtime64`） |
| 运行时 | CUDA 运行时 `cudart` | HIP 运行时 `libamdhip64` |
| 编译器 | `nvcc`（产出 PTX 与 SASS） | LLVM `amdclang++`，常由 `hipcc` 驱动 |
| 数学库 | cuBLAS、cuDNN、cuFFT 等 | rocBLAS、MIOpen、rocFFT 等 |
| 通信库 | NCCL | RCCL |
| 性能分析 | Nsight Compute 等 | rocprofiler-compute、rocminfo、AMD SMI |

CUDA 13.5 的组件版本示例：cudart 与 nvcc 为 13.5.37，
cuBLAS 13.10.0.20、cuFFT 12.5.0.14、cuSOLVER 12.4.1.2、
cuSPARSE 12.9.4.2、cuRAND 10.4.5.25、Nsight Compute
2026.4.0.10；cuDNN 不在 CUDA 13.5 的组件清单内（第三方核查记录）。
ROCm 10.1.0 的组件示例：HIP 7.16.0、LLVM 24.0.0、rocBLAS 5.7.0、
RCCL 2.30.7、AMD SMI 27.1.0（第三方核查记录）。

`nvidia-smi` 显示的 CUDA 版本是驱动支持的最高 CUDA 版本，
不是已安装的 CUDA Toolkit 版本；两者不同时以实际安装为准。

## 推理引擎

| 引擎 | 定位（项目自述） | 许可 | 最新版本（2026-12-09） |
|---|---|---|---|
| vLLM | 多用户 GPU 服务，PagedAttention、连续批处理 | Apache-2.0 | v0.34.0（2026-11-16） |
| SGLang | 共享前缀与 Agent 工作负载，RadixAttention | Apache-2.0 | 1.0.0（2026-12-01/04） |
| llama.cpp | 本地、端侧与嵌入式推理的库 | 未在本轮核对 | v1.0.0（2026-11-13） |
| Ollama | 桌面与服务器本地模型运行器 | MIT | v0.40.19（2026-11-26） |
| TensorRT-LLM | NVIDIA 推理优化库 | 未在本轮核对 | 未在本轮核对 |

版本要点（第三方核查记录）：

- vLLM v0.34.0 默认开启可扩展 KV 缓存，按 CUDA 预热后实际空闲
  显存自动确定 KV 块大小；移除旧版 Model Runner V1；默认
  `--block-size 64`。
- SGLang 1.0.0 是首个稳定主版本；1.x 线内不删除已文档化的标志、
  环境变量、HTTP 路由或 `Engine` API，除非更早的 1.x 版本已先
  发出弃用警告。SGLang 的 CUDA 12 镜像已退役，最后一个 CUDA 12
  镜像标签为 `lmsysorg/sglang:v0.5.19-cu129`。
- vLLM v0.33.0 的 GitHub 标签名为 `v0.33.0rc3`，但发布标题与
  wheel 文件名均为 `v0.33.0`；核对版本时须同时看发布说明与
  产物文件名，不能只看标签。
- llama.cpp b13000 起提供 CUDA 13.5 与 ROCm 10.0 构建。

## 框架与引擎的配套关系

- PyTorch、JAX、TensorFlow 是三大框架；vLLM、SGLang、llama.cpp、
  TensorRT-LLM 是推理引擎；Ollama 是面向桌面的运行器。
  框架版本与引擎版本须成对冻结，不能只冻结其一。
- 配套示例（ROCm 10.2.0 发布清单）：PyTorch 2.15、JAX 0.11.2、
  vLLM 0.32.0、SGLang 0.5.21。该清单是发布时的配套快照，
  不是“最新版本”的同义词。
- 部署前须核对：框架的 CUDA/ROCm 构建变体、引擎的 CUDA/ROCm
  构建变体、驱动最低版本、模型架构支持清单。

## 迁移评估方法

同一模型、权重、精度、输入输出长度与请求负载下，分别评估：

1. 架构与驱动：目标硬件是否在引擎的支持矩阵内；
2. 算子覆盖：模型所用算子在目标栈上是否有实现，缺失算子回退
   CPU 的代价；
3. 量化支持：目标栈支持的量化格式与精度损失；
4. 通信库：多卡/多节点集合通信的可用性与性能；
5. 服务稳定性：长时运行的显存增长、错误恢复、版本升级路径；
6. 维护成本：团队对目标栈的熟悉度、社区响应、上游修复速度。

不能运行的候选保留失败原因；不能只凭峰值指标判定替代可行。
详见 [计算生态](../research/compute-ecosystems.md) 与
[推理引擎](../research/inference-engines.md)。

## 锁定风险

| 锁定点 | 表现 | 缓解方向（定性建议，非保证） |
|---|---|---|
| 驱动与 CUDA 版本 | 旧卡得不到新驱动，见 [生命周期](lifecycle.md) | 冻结版本、规划分支切换 |
| 厂商扩展 | 厂商特有算子与库无跨平台实现 | 优先标准算子、抽象层隔离 |
| 云服务 API | 模型 ID、工具接口、计费口径随厂商变 | 抽象调用层、定期核对价目 |
| 权重格式 | 格式与引擎绑定 | 保留原始权重、可转换格式清单 |
| 许可 | 引擎与模型许可不同 | 逐项登记许可，见来源台账 |

## 原始资料

- CUDA 编程指南（SRC-0006）、ROCm 兼容矩阵（SRC-0007）。
- 新增来源：见 evidence-muse006-t5/sources-to-register.json
  （CUDA/ROCm 栈对照、vLLM/SGLang 版本核查、ROCm 10.2.0
  支持清单）。

## 已知边界

- 版本号快照有效期以周计；本页数字过期后须重新核对，
  不得当作长期有效的版本声明。
- 本页不做引擎性能排名；吞吐与时延对比须在同一硬件、同一模型、
  同一负载下实测，见 [实验 EXP-001](../research/experiment-dgx-spark-001.md)。
- 考核：解释为什么“ROCm 10.2.0 支持 vLLM 0.32.0”不等于
  “vLLM 最新版是 0.32.0”，并说出核对版本时应同时看哪三处。
