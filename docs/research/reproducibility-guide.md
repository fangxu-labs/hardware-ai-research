# 可复现实验规范（reproducibility-guide）

状态：**规范草案（MUSE-006-T4，2026-12-09）。未实测。** 本文件规定一次推理
性能实验如何被另一个人在另一台（或同一台）机器上重放并得到可对照的结果。
它不保证两次运行的数值相同——数值相同需要相同的硬件、固件、引擎与环境，
而 v2 并不冻结全部环境因素；它保证的是：重放的步骤是确定的，每一步的输入
都被冻结记录，任何偏差都能被定位到具体哪一项输入不同。

适用范围：EXP-001 v2（DGX Spark 单序列推理基线）。记录结构与字段见
`docs/research/experiment-standards.md`，manifest schema 见
`data/experiment-manifest.schema.json`。

## 1. 环境冻结清单

一次运行开始前，以下各项必须已记录在预检报告与 manifest 的 `environment`
中；复现时逐项对照，任何一项不同都要在复核报告中写明：

| 项 | 冻结内容 | 来源 |
|---|---|---|
| 硬件 | GPU 型号（须含 GB10 才是 DGX Spark 结果）、统一内存总量、CPU 型号与架构（须为 aarch64） | 预检 `gpu` / `system` |
| 操作系统 | OS 版本与内核 | 预检 `system.os` |
| Python | 解释器版本 | 预检 `system.python`、manifest `environment.python` |
| 引擎 | `llama-bench` 可执行文件路径、`--help` 输出的 SHA256、JSON 输出的 `build_commit` | 预检 `engine`、manifest `environment` / `results.engine` |
| 模型 | 全部 GGUF 分片的文件名、字节数、SHA256、量化标签 | 预检 `models` / `shard_groups`、manifest `model.shards` |
| 冻结命令 | `llama-bench -m <GGUF> -p 512 -n 128 -r 5 -o json -ngl <冻结值>` | manifest `command` / `command_string` |
| 预检报告 | 预检报告文件本身的 SHA256 与 verdict | manifest `precheck` |
| 执行人 | 操作者姓名或代号 | manifest `operator` |

可选冻结（首次真实运行时登记，此后比对）：`--expected-help-sha256`
（预检参数；给出后 `--help` 输出哈希不符即阻塞）。

**未冻结、须在复核报告中声明的因素**（v2 不控制）：CPU/GPU 频率调节与
功耗墙状态、散热与风扇状态、后台进程与系统负载、固件与驱动小版本之外的
驱动配置、文件系统缓存状态。复现时应尽量保持相同条件，但 v2 不把这些
作为通过/失败的判定条件——数值偏差先按第 4 节复核，不直接丢弃。

## 2. 命令复现步骤

在目标机器上，按顺序执行；任何一步失败即停止，不得跳过：

```bash
# 0. 确认工作区与协议版本（以仓库提交为准，当前基线见验收报告）
git rev-parse HEAD

# 1. 阶段 A：只读预检（不写文件、不加载模型）
python scripts/experiments/dgx-spark-001/precheck_v2.py \
  --model-dir <模型目录> \
  [--expected-help-sha256 <首次真实运行登记的冻结值>] \
  [--out-dir <结果目录>]
# 要求：退出码 0（pass）。退出码 1 为 warn、2 为 blocked，均不得进入阶段 B。

# 2. 保存预检报告（标准输出重定向保存；报告本身是 manifest 的一部分）
python scripts/experiments/dgx-spark-001/precheck_v2.py \
  --model-dir <模型目录> > precheck.json

# 3. 阶段 B：包装器运行（冻结命令由包装器构造，执行人不得改参数）
python -c "import sys; sys.path.insert(0, 'scripts/experiments/dgx-spark-001'); \
  from run_bench_v2 import main; raise SystemExit(main())" \
  --model <模型目录>/<GGUF 文件> --precheck precheck.json \
  --ngl <冻结值> --out-dir <结果目录> --operator <执行人>
# 注意：直接执行 run_bench_v2.py 会打印 BLOCKED 并退出 2——真实执行须经
# 协议评审与所有者授权后解除锁定（见协议文档）；本指南不绕过该锁定。

# 4. 校验 manifest（结构 + schema）
python -m json.tool <结果目录>/manifest.json > /dev/null
python -c "import json, jsonschema; m = json.load(open('<结果目录>/manifest.json')); \
  s = json.load(open('data/experiment-manifest.schema.json')); \
  jsonschema.validate(m, s); print('manifest schema OK')"
```

## 3. 随机性控制

- **提示词**：`llama-bench` 使用合成提示词，不取真实文本；`-p 512` 的
  提示词处理与 `-n 128` 的生成均为引擎内部固定流程，执行人不提供文本，
  因此不存在“换了提示词结果不同”的来源。
- **重复**：每项测试重复 5 次（`-r 5`），结果取平均并保留全部逐次样本；
  复现时不得改为其他重复次数——改了就是另一个实验。
- **采样**：`llama-bench` 的 tg 测试测量的是引擎内解码时间，不含分词与
  采样时间；时延数字与采样策略无关（见协议文档的指标术语表）。
- **不稳定判定**：tg 样本标准差/均值 > 0.20 时该次运行无效，须重跑并记录
  原因，不得删除异常值、不得挑好的样本重算。
- **未控制的随机性**：硬件频率调节、后台负载、散热状态（见第 1 节）可能
  导致两次运行的 TPOT 有百分之几的漂移；复核时先看样本统计与稳定性判定，
  再看环境记录，不得只凭“数字不一样”就判定复现失败。

## 4. 结果复核流程

复核人拿到一次运行的结果目录后，按以下顺序独立复核，全部通过才算复核通过：

1. **文件齐全**：`manifest.json`、`llama-bench-raw.json`、
   `llama-bench-stderr.log`、`performance.json`（通过的运行）四份都在；
   manifest 记录的原始输出与日志 SHA256 与文件实测一致。
2. **预检可追溯**：manifest 的 `precheck.sha256` 与保存的预检报告文件
   实测一致；预检 verdict 为 pass；预检中的模型 SHA256 与 manifest 的
   `model.shards` 逐项一致。
3. **命令一致**：manifest 的 `command` 与协议冻结命令逐参数一致
   （`-p 512 -n 128 -r 5 -o json -ngl <冻结值>`）；`--timeout` 是 harness
   参数，不属于冻结命令，不计入比对。
4. **数值复算**：用原始输出逐字复算 TPOT（tg `avg_ns` / 10^6 / 128）、
   表观权重吞吐（`model_size` / TPOT / 10^9）、样本均值与标准差，与
   manifest 的 `results` 与 `performance.json` 对照；差值超过 0.1% 须注明
   原因。
5. **卸载证据**：`ngl_actual` 有值时，检查 stderr 日志中确有对应的加载
   日志行；`ngl_actual` 为 null 时，检查 `ngl_actual_unverified_reason`
   是否写明原因，且复核报告中不得把请求值写成实际值。
6. **稳定性**：tg 样本标准差/均值 ≤ 0.20；`performance.json` 的稳定性
   判定为 `stable`。
7. **schema**：manifest 通过 `data/experiment-manifest.schema.json` 校验。

复核结论只写三种之一：**复核通过**（全部 7 项通过）、**复核不通过**
（写明哪一项失败与证据）、**无法复核**（缺文件、缺预检报告或缺原始输出，
写明缺什么）。三种结论都须附复核人、复核日期与所用仓库提交。

## 5. 失败与异常处理

- 任何一步失败：保留已产出的全部文件，manifest 记为 `failed` + 原因，
  不删除、不改写、不补数。
- 超时、引擎崩溃、输出损坏：按实验标准第 4 节的无效判定表处理。
- 样本不稳定：重跑并记录原因；连续三次不稳定时停止重跑，把三次的
  manifest 与原始输出一并提交评审，不得只交最后一次。
- 协议或脚本本身有疑问：先记录、后评审，不得在运行中擅自改参数或改
  判定阈值；改阈值就是改协议，须走协议评审。

## 来源

- SRC-0031 llama-bench README（测试类型、JSON 字段、测量不含分词与采样）。
- 本仓库协议与标准：`docs/research/experiment-dgx-spark-001.md`、
  `docs/research/experiment-standards.md`、
  `data/experiment-manifest.schema.json`。
