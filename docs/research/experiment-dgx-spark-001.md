# EXP-001 DGX Spark 首个标准化模型推理实验

状态：M3 候审实验方案，未执行、未实测。本方案只提供脚本与判定标准，**不操作任何真实设备**；执行人（项目所有者）在设备上运行，结果另行记录。

## 目标

检验 RES-0004 的两条预测（预测值由 273 GB/s 工作带宽算出，待实测核对）：

1. Qwen2.5-7B-Instruct（BF16，权重 15.23 GB）在 DGX Spark 上单序列解码 TPOT 下界约为 55.8 ms/token（15.23 GB ÷ 273 GB/s）。实测 TPOT 必须 ≥ 下界；若实测 < 下界，说明带宽工作值或模型错了，预测作废。
2. batch 放大不降低单序列 TPOT：batch=8 时单序列 TPOT 应与 batch=1 在同一量级（差异来自调度与 KV，不来自权重分摊）；总吞吐应随 batch 上升。

同时测出三台机器的基线数字：有效带宽（由实测 TPOT 反推：B_eff = W / TPOT）、TTFT、功耗。

## 固定条件（可复现的含义）

- 模型：Qwen/Qwen2.5-7B-Instruct，Apache-2.0，BF16 safetensors 文件 15,231,233,024 字节（7,615,616,512 参数）；配置已核对官方 config.json（28 层、28 查询头、4 KV 头、上下文 32768）。模型文件由执行人事先下载到设备，不由脚本下载。
- 引擎：llama.cpp 的 `llama-cli`（只用其内置性能输出，不另装依赖）。vLLM 列为 EXP-002 候选，本实验不用。
- 解码参数：temperature 0、top-k 1、seed 42、生成 128 token；提示词固定 3 条（见脚本内嵌 `PROMPTS`，中英各一加一长提示词），不随机、不联网。
- 重复：每组条件跑 3 次，取中位数；报告全部 3 次原始值，不只报最好的一次。
- 环境记录：每次运行输出 manifest（GPU 型号、驱动、llama.cpp 版本、模型文件 SHA256、提示词、解码参数、时间戳）。

## 只读环境预检

`scripts/experiments/dgx-spark-001/precheck.py`：只读，不写文件、不下载、不加载模型、不改配置。检查 nvidia-smi 是否存在、GPU 型号是否含 GB10、统一内存总量、CPU 型号、磁盘剩余空间（模型 15.23 GB，至少留 20 GB）、`llama-cli` 是否在 PATH、模型文件是否存在及其大小。输出 JSON 报告；有阻塞项时退出码为 2，执行人先解决阻塞项再跑实验。

## 可复现测试脚本

`scripts/experiments/dgx-spark-001/run_decode_bench.py`：

- `--dry-run`：只打印将要执行的命令与配置校验结果，不执行任何命令（供执行人先审后跑）。
- 正常模式：按固定条件依次跑 batch=1 与 batch=8（llama-cli 用 `-p` 提示词、`-n 128`、`--temp 0`、`--top-k 1`、`--seed 42`），解析 `llama-cli` 内置的 `prompt eval time`（TTFT 代理）与 `eval time`（TPOT），写入 JSONL 结果文件与 manifest；解析不到性能行时该次运行记为 FAILED，不估算、不补数。
- 结果文件：`experiments/dgx-spark-001/results/EXP-001-<日期>.jsonl`（执行人本地生成，提交仓库时只交小体积 JSON，不交模型与日志原文）。

## 判定标准

| 判定 | 标准 |
|---|---|
| 预测 1 成立 | 实测 TPOT（中位数）≥ 55.8 ms/token；反推有效带宽 B_eff = 15.23 GB / TPOT 如实记录——B_eff 低于 150 GB/s 时不判实验失败，但必须排查引擎、驱动或功耗墙并记录原因；B_eff 高于 301 GB/s 说明测量错了，该次运行作废 |
| 预测 1 证伪 | 实测 TPOT < 55.8 ms/token（低于理论下界）：带宽工作值、权重体积或测量方法至少其一错了，预测作废，RES-0004 重算 |
| 预测 2 成立 | batch=8 单序列 TPOT 与 batch=1 之比在 0.8–1.5 之间；总吞吐随 batch 上升 |
| 实验无效 | 任一条件 3 次中有 2 次 FAILED；或 manifest 缺失；或模型文件 SHA256 与记录不符 |

## 已知边界

- 本实验只测解码，不测 prefill 吞吐、不测微调、不测双机。
- `llama-cli` 的 `prompt eval time` 包含提示词处理全程，是 TTFT 的代理值，不是严格的“首 token 时间戳”；严格 TTFT 测量是 EXP-002 的内容。
- batch=8 腿用 `--parallel 8`（同一提示词并行跑 8 路）：`llama-cli` 的并行采样语义与性能行计数方式须在设备上对照引擎文档核对后才能采信该腿的 TPOT；若引擎不支持或计数口径不清，该腿记为 SKIPPED，不硬算。
- 功耗取自 `nvidia-smi` 采样，不是功率计实测，精度有限。
- 273 GB/s 是工作值：若实测 B_eff 系统性偏离，RES-0004 的预测表按实测值重算，旧预测作废，不做事后修补。
