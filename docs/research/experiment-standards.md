# 实验记录标准（experiment-standards）

状态：**标准草案（MUSE-006-T4，2026-12-09）。未实测。** 本文件规定 Fangxu
硬件 AI 研究项目中一切推理性能实验的记录结构、必填字段、单位口径与无效
数据判定。EXP-001 v2（DGX Spark 单序列推理基线，见
`docs/research/experiment-dgx-spark-001.md`）是第一份执行本标准的协议；
后续实验（阶段 C 并发、带宽探针、功耗测量）须在各自协议中声明与本标准的
符合程度，不得自造记录格式。

## 1. 记录结构：一次运行，四份产物

一次实验运行（run）必须产出以下文件，缺一不可，全部放在同一个结果目录：

| 文件 | 内容 | 失败时 |
|---|---|---|
| `manifest.json` | 本次运行的完整记录（结构见第 2 节，schema 见 `data/experiment-manifest.schema.json`） | 必须写，状态 `failed` + 原因 |
| `llama-bench-raw.json` 或等价原始输出 | 引擎原始输出，原样存档，不得只存摘要 | 引擎产出即存；未产出时记为缺失，不补 |
| `llama-bench-stderr.log` 或等价日志 | 引擎标准错误输出原样存档（含加载日志） | 同上 |
| `performance.json` | 派生指标与逐次样本统计（仅通过的运行） | 不写：失败的运行没有可记录的性能数字 |

四份产物通过 SHA256 互相锚定：manifest 记录原始输出与日志文件的 SHA256，
记录预检报告文件的 SHA256，记录模型每个分片的 SHA256。任何一份文件被改动
后都能被发现；改动后不得声称是同一次运行的结果。

## 2. 必填字段

`manifest.json` 的字段以 `data/experiment-manifest.schema.json` 为准，机器
可校验。以下按含义分组，括号内为本标准对取值的规定：

- **身份**：`tool`（写 manifest 的程序名）、`manifest_version`（整数，
  当前为 2）、`protocol`（协议名与版本，如 `EXP-001 v2`）、`operator`
  （执行人姓名或代号；未知时记 `unknown`，不得编造）。
- **时间**：`started_utc` / `finished_utc`（UTC，`YYYY-MM-DDTHH:MM:SSZ`）、
  `duration_seconds`（墙钟时长，秒，含引擎等待时间）。
- **结论**：`status`（`passed` 或 `failed`）；`failed` 时 `reason` 必填且
  须说明失败点（例：`tg samples unstable: stddev/mean = 0.494 > 0.20`），
  `results` 为 null；`passed` 时 `results` 必填，`exit_code` 为 0。
- **命令**：`command`（实际执行的命令，逐参数列表）与 `command_string`
  （同一命令的单行形式）。冻结命令的参数不得在记录之外另行修改；改参数
  就是另一个实验，须另立协议或另立运行并在记录中说明。
- **预检引用**：`precheck`（预检报告文件名、SHA256、verdict、version）。
  预检未通过的运行不得开始；开始了的运行，其 manifest 必须能追溯到那份
  预检报告。
- **环境**：`environment`（操作系统、机器架构、Python 版本、引擎可执行文件
  路径、引擎 `--help` 输出的 SHA256）。环境中任何一项在复现时不同，都须在
  复核报告中注明。
- **模型**：`model`（文件名、字节数、SHA256、量化标签、GGUF 魔数是否通过、
  `shards`：全部拆分分片各列文件名、字节数、SHA256、量化标签）。单文件模型
  的 `shards` 只有一项。分片缺一不可：缺片的模型不得运行。
- **卸载**：`ngl_requested`（冻结命令的 `-ngl` 值）、`ngl_actual`（从引擎
  加载日志解析出的实际卸载层数）、`ngl_actual_source`（证据来源，如
  `stderr-log`）、`ngl_actual_unverified_reason`（无证据时必填，说明实际
  卸载层数未验证）。请求值与实际值是两个不同的数，不得互相代替。
- **引擎**：`exit_code`（引擎进程退出码；引擎未启动时为 null）、`results`
  内 `engine`（build_commit、build_number、cpu_info、gpu_info、backends、
  n_gpu_layers_requested、model_type、model_n_params）。
- **结果**：`results.pp` / `results.tg`（各含 avg_ts、avg_ns、逐次样本
  `samples_ns`、样本统计 `samples_stats`）、`tpot_ms_per_token`、
  `total_throughput_tokens_per_s`、`apparent_weight_throughput_gb_s` 与
  `apparent_note`（必须注明“表观，非实测带宽”）。
- **存档**：`raw_output` / `stderr_log`（文件名与 SHA256；引擎未产出时为
  null）、`performance_file`（通过时为 `performance.json`，失败时为 null）。

## 3. 单位口径

| 量 | 单位 | 口径 |
|---|---|---|
| 字节数 | B（字节） | 文件字节数、模型大小一律用字节整数；GB 一律指 10^9 字节，GiB 一律指 2^30 字节，永不混用；换算须注明 |
| 时间 | ns / ms / s | 引擎原始 `avg_ns` 为纳秒；TPOT 用毫秒/token；墙钟时长用秒；三者换算须写明 |
| 吞吐 | tokens/s | 总吞吐与提示词处理吞吐分开记；单序列时总吞吐 = 1 / TPOT（数值关系，不是定义） |
| 带宽 | GB/s | 只有“表观权重吞吐”与“实测内存带宽”两种，前者是 model_size / TPOT 的导出比值，后者须独立探针；两者不得混称 |
| 温度 / 功耗 | °C / W | 功耗与温度不在 v2 中；后续协议引入时须注明采样点与采样间隔，不得用 W/TPOT 推导带宽 |
| 样本统计 | 无量纲比值 | 稳定性用标准差/均值（stddev/mean），阈值 0.20（见第 4 节） |

## 4. 无效数据判定

出现以下任一情况，该次运行的结果无效，manifest 记为 `failed`，原始数据
保留、不得删除、不得用默认值填充、不得事后改写为通过：

| 判定 | 依据 |
|---|---|
| 引擎未启动 | 进程无法执行或超时（timeout）；`exit_code` 为 null |
| 引擎非零退出 | `exit_code != 0`；原因见 stderr 日志 |
| 输出为空 | 标准输出为空 |
| 输出非 JSON / 非列表 | 无法解析为行列表 |
| 缺必需行 | 无 pp 行（p=512, n=0）或无 tg 行（p=0, n=128） |
| 缺必需字段 | 任一行缺 build_commit、model_filename、model_size、model_n_params、n_gpu_layers、test_time、avg_ns、avg_ts、samples_ns 之一 |
| 样本不合格 | `samples_ns` 不是长度 5 的列表，或含非正数/非数值 |
| 模型不一致 | 输出的 model_filename / model_size 与预检记录不符；pp/tg 两行在 build_commit、model_filename、model_size 上不一致 |
| 冻结参数不一致 | 输出的 n_gpu_layers 与请求的 --ngl 不一致 |
| 样本不稳定 | tg 样本标准差/均值 > 0.20（须重跑并记录原因，不得删除异常值） |
| 分片不完整 | 运行前任一分片缺失、字节数或 SHA256 与预检不符 |
| 模型文件无效 | 文件不以 GGUF 魔数开头，或预检报告 magic_ok 为 false |
| 预检未通过 | 预检 verdict 不是 pass |
| manifest 不完整 | 写出的 manifest 通不过 `data/experiment-manifest.schema.json` 校验 |

判定为无效的运行仍是一次有效的记录：它证明了“这次没跑通”，其 manifest
与原始输出须与通过的运行同等保存。

## 5. 数值复算规则

派生指标必须能从原始输出逐字复算，不得引用二手数字：

- TPOT（ms/token）= tg 行 `avg_ns` / 10^6 / 128。`avg_ns` 是单次测试总耗时
  （纳秒），不是每 token 时间——核对依据为 llama-bench README 自身的 CSV
  示例：tg 128、119.92 tokens/s 时 avg_ns 为 1,067,431,600（= 128 / 119.92 秒）。
- 表观权重吞吐（GB/s）= `model_size`（字节）/ TPOT（秒）/ 10^9，并标注表观。
- 总吞吐 = tg 行 `avg_ts`；提示词处理吞吐 = pp 行 `avg_ts`；两者不得互换。
- 样本统计：均值、样本标准差（分母 n−1）、最小值、最大值均由 `samples_ns`
  直接算出；`stddev_ns` 是引擎报告值时须与复算值对照，差值超过 1% 须在
  复核报告中注明。

格式示例（模拟值，来自 llama-bench README 的 CSV 示例，非实测）：
tg 行 avg_ns 1,067,431,600、n_gen 128 → TPOT 8.339309375 ms/token；
model_size 4,677,120,000 B → 表观权重吞吐约 560.85 GB/s。

## 6. 版本与变更

- manifest v1（MUSE-004）：只有模型单文件、请求卸载值、基础结果字段。
- manifest v2（MUSE-006-T4）：补齐预检引用、环境、分片清单、请求/实际卸载
  区分、退出码、原始文件 SHA256、执行人、墙钟时长；`manifest_version` 字段
  区分版本，旧版 manifest 不得冒充新版。
- 本标准本身的变更须走协议评审：改字段、改阈值、改口径，都是新版本，不得
  静默修改已有运行的记录。

## 7. 已知边界（本标准不覆盖）

- 并发请求（阶段 C）、TTFT、实测内存带宽、功耗与温度测量：均不在 v2 中，
  须另立协议与记录字段，不得把 v2 的字段挪用。
- 引擎加载日志的实际卸载行格式：解析模式未经真实 llama.cpp 日志核对，
  首次真实运行须确认或修正模式（见 EXP-001 v2 协议）。
- 复现性：本标准保证记录完整可追溯，不保证两次运行数值相同；数值复现
  的条件与流程见 `docs/research/reproducibility-guide.md`。

## 来源

- SRC-0030 llama.cpp 模型格式文档（GGUF 要求）；SRC-0031 llama-bench
  README（测试类型、JSON 字段、测量不含分词与采样）。
- 本仓库协议：`docs/research/experiment-dgx-spark-001.md`；
  schema：`data/experiment-manifest.schema.json`。
