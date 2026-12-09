# EXP-001 DGX Spark 单序列推理基线（协议 v2）

状态：**BLOCKED / 未执行 / 未实测。** 本文件是协议 v2，取代 MUSE-003 的原始方案（历史见固定提交 b744ab52；原始方案的问题见下）。执行入口 `run_decode_bench.py` 已锁定为拒绝执行（回归测试 `tools/test_experiment_guard.py`），在 v2 协议被评审、夹具通过、所有者授权之前不得解除。

## 为什么重构：原始方案的四处缺陷

1. **格式不匹配**：原始脚本把 BF16 safetensors 模型路径（15.23 GB）直接传给 llama.cpp 的 `llama-cli`，而 llama.cpp 只接受 GGUF 格式（llama.cpp `docs/models.md`，SRC-0030：“llama.cpp requires the model to be stored in the GGUF file format”）。safetensors 模型必须用兼容引擎（另立配置），或先转换为 GGUF——转换本身是另一个需要冻结记录的步骤，v2 不做。
2. **GPU 卸载未确认**：原始脚本没有设置或记录 GPU 卸载层数。`llama-bench` 的 `-ngl` 默认 -1，请求值记录在输出的 `n_gpu_layers` 字段中，但实际卸载到 GPU 的层数要以加载日志为准；只记请求值不等于确认卸载。
3. **并发指标不明确**：原始脚本用 `llama-cli --parallel 8` 冒充 batch=8，但 `--parallel` 的请求语义与性能行计数口径未经核对。首轮只做单序列解码基线；批量独立请求另立实验协议（阶段 C），不在 v2 中。
4. **Manifest 不完整**：原始 manifest 缺引擎版本/提交、缺每分片哈希、缺功耗记录、缺原始输出存档。v2 的 manifest 以 `llama-bench` 自身的 JSON 输出为基础（它已包含 build_commit、model_size、model_n_params、n_gpu_layers、test_time 与逐次样本），再补充分片 SHA256 与原始输出文件。

## 指标术语（本协议的全部定义，先定义再测量）

| 指标 | 定义 | v2 是否测量 | 说明 |
|---|---|---|---|
| TTFT（首 token 时延） | 从请求到达至第一个 token 可用为止的端到端时间 | **不测量** | 需要请求级工具（阶段 C 的 llama-server）；`llama-bench` 不含分词与采样时间，不能用来算 TTFT |
| TPOT（每 token 时延） | 解码阶段每生成一个 token 的平均时间，单序列 | 测量（引擎内） | 由 `llama-bench` 的 tg 测试导出：TPOT = avg_ns / n_gen；是引擎内时间，不含分词/采样 |
| 总吞吐 | 单位时间生成的 token 总数 | 测量（引擎内） | `llama-bench` 输出的 avg_ts（tokens/s）；单序列时总吞吐 = 1 / TPOT |
| 提示词处理吞吐 | pp 测试的 tokens/s | 测量（引擎内） | `llama-bench` 的 pp 测试结果；与解码 TPOT 是两个不同的数 |
| 表观权重吞吐 | 模型文件字节数 ÷ TPOT | 导出（**不是实测**） | 假设每步完整读取一次模型文件算出的比值；只用于与标称带宽对照的数量级比较，**不得称为实测内存带宽** |
| 实测内存带宽 | 由独立带宽探针测得的 DRAM 有效带宽 | **不在 v2 中** | 需要独立的内存带宽测量工具；v2 不提供、不声称 |

下界说明：原厂标称 273 GB/s 只是标称值；W/B 是时延下界**仅在**“每步完整读取全部权重、且读取发生在同一内存层级”的假设下成立。原始 BF16 15.23 GB 文件算出的约 55.8 ms/token 是情景示例，不是实验合格线。实测偏离预测时保留原始结果、检查假设与计数，不因超过预测而丢弃数据。

## 阶段 A：只读预检（v2）

脚本：`scripts/experiments/dgx-spark-001/precheck_v2.py`。只读：不写文件、不下载、不安装、不加载权重、不改配置。输出 JSON 报告到标准输出；阻塞项存在时退出码为 2。

预检内容：

1. GPU：`nvidia-smi` 是否可用、GPU 型号是否含 GB10、驱动版本、统一内存总量。
2. CPU 与系统：CPU 型号、架构（须为 aarch64 才是 DGX Spark）、操作系统、Python 版本。
3. 引擎：`llama-bench` 是否在 PATH；`llama-bench --list-devices` 是否列出设备（该命令只列设备、不加载模型）；记录 `--help` 输出的 SHA256（用于事后核对命令语义的版本）。
4. 模型目录（由执行人以 `--model-dir` 指定）：枚举其中全部 `.gguf` 文件，逐个记录文件名、字节数、SHA256，以及从文件名解析的量化标签（如 `Q4_K_M`；文件名无标签时记为 `unknown`，须执行人确认）；同时枚举 `.safetensors` 文件并明确标注“llama.cpp 不可加载，需另立协议”，不将其计入本实验的模型清单。
5. 磁盘：模型目录所在分区的剩余空间（结果输出至少留 1 GB）。

预检不通过（任一阻塞项）时，阶段 B 不得开始。预检报告本身是 manifest 的一部分。

## 阶段 B：单序列合成解码基线（v2）

脚本：`scripts/experiments/dgx-spark-001/run_bench_v2.py`。它是对 `llama-bench` 的薄包装：构造固定命令、运行、校验输出、写 manifest；不实现任何基准逻辑。

冻结命令（执行人不得改参数；改参数就是另一个实验）：

```bash
llama-bench -m <GGUF 文件> -p 512 -n 128 -r 5 -o json -ngl <冻结值>
```

- `-p 512`：提示词处理 512 个 token（合成提示词，`llama-bench` 不取真实文本）。
- `-n 128`：生成 128 个 token。
- `-r 5`：每项测试重复 5 次（`llama-bench` 默认值），结果取平均并保留逐次样本。
- `-o json`：JSON 输出到标准输出；原始 JSON 原样存档，不得只存摘要。
- `-ngl <冻结值>`：由预检报告确定并写入 manifest（例如全量卸载时记为请求值与加载日志中的实际值，两者都要存）。

包装器校验（任一失败则该次运行记为 FAILED，不估算、不补数）：

1. `llama-bench` 退出码为 0；
2. 标准输出是合法 JSON，且包含以下字段：`build_commit`、`model_filename`、`model_size`、`model_n_params`、`n_gpu_layers`、`test_time`、`avg_ns`、`avg_ts`、`samples_ns`；
3. `model_filename` 与预检记录的 GGUF 文件名一致；`model_size` 与预检记录的字节数一致；
4. 派生指标：TPOT（ms/token）= `avg_ns` / 1e6 / `n_gen`；表观权重吞吐（GB/s）= `model_size` / TPOT（秒），并标注“表观，非实测带宽”。

Manifest（每次运行一个 JSON 文件，含以下全部字段）：预检报告引用、冻结命令全文、引擎 build_commit、模型文件名/字节数/每分片 SHA256/量化标签、请求与实际 GPU 卸载层数、原始 `llama-bench` JSON 输出文件路径、派生指标与逐次样本、执行人、时间戳、退出码。缺任一字段的 manifest 视为无效。

**真实设备验收标准**（执行人在设备上核对，Muse 不操作设备）：预检退出码为 0；`llama-bench` 退出码为 0；JSON 校验通过；5 次重复的 `samples_ns` 全部存在且标准差不超过均值的 20%（超过时重跑并记录原因，不删除异常值）；manifest 字段齐全；原始输出文件已存档。任一不满足，实验结果无效。

## 阶段 C：并发独立请求（另立协议，不在 v2 中）

并发请求用 `llama-server` 或其他支持并发的工具另行验证：记录每请求 token 时间戳与总吞吐，严格区分 TPOT（单请求）与总 tokens/s（全部请求）；在指标语义被证明之前不执行 batch=8。功耗与 DRAM 带宽需独立测量，不能将 W/TPOT 当作实测带宽。本阶段不在 v2 的脚本与夹具覆盖范围内。

## 测试夹具与异常处理

`scripts/experiments/dgx-spark-001/` 下的 `mock_llama_bench.py` 与 `fixtures/` 提供模拟夹具：模拟的 `llama-bench` 可按参数输出成功 JSON、缺字段 JSON、空输出或非零退出；包装器对以上情况必须分别产生“通过”“FAILED（缺字段）”“FAILED（空输出）”“FAILED（退出码）”的结果，不得崩溃、不得用默认值填充。测试：`tools/test_exp001_v2.py`（模拟夹具全路径 + 预检在无 GPU 机器上的行为）。旧执行入口 `run_decode_bench.py` 保持锁定状态，回归测试 `tools/test_experiment_guard.py` 必须继续通过。

## 来源

- SRC-0028 NVIDIA DGX Spark 硬件概览；SRC-0029 Qwen2.5-7B-Instruct config.json；SRC-0030 llama.cpp 模型格式文档（GGUF 要求）；SRC-0031 llama-bench README（测试类型、JSON 字段、测量不含分词与采样）。
- llama-bench CSV 示例的自洽性核对（README 原文）：pp 512、7285.68 tokens/s 时 avg_ns 为 70,285,660（= 512 / 7285.68 秒），tg 128、119.92 tokens/s 时 avg_ns 为 1,067,431,600（= 128 / 119.92 秒）——avg_ns 是单次测试总耗时（纳秒），不是每 token 时间；TPOT 须由 avg_ns / n_gen 导出。


## 联合收口限制
官方 llama-bench 的 `-p 512 -n 128` 分别输出 pp (512,0) 与 tg (0,128)；修复解析器及模拟夹具。`-pg 512,128` 是组合测试，组合耗时不能直接除128当纯解码 TPOT。v2 CLI 继续锁定，仅测试导入包装函数并运行模拟程序。当前仍未实现全部分片、实际 GPU 卸载证据及完整 manifest，不允许设备实跑。
