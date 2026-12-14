# EXP-001 v2 剩余技术缺口清单（MUSE-006-T4，2026-12-09，基线 bcbe883）

通读 docs/research/experiment-dgx-spark-001.md、precheck_v2.py、run_bench_v2.py、
mock_llama_bench.py、fixtures/、tools/test_exp001_v2.py 后逐项列出。
“可闭合”指不碰真实设备、仅凭模拟验证即可闭合；“仍需真实设备”指结构已备好、
但经验证据只能在真实 DGX Spark + 真实 llama-bench 上取得。

## G1 真实 GPU 卸载证据
- 现状：包装器只记录 llama-bench JSON 的 n_gpu_layers（协议已说明这是请求值），
  从不读取加载日志；manifest 无实际卸载层数字段，请求值与实际值无法区分。
- 闭合（结构）：manifest v2 增加 ngl_requested / ngl_actual / ngl_actual_source /
  ngl_actual_unverified_reason；包装器解析 stderr 加载日志（模式见协议，
  未经真实日志核对，模式本身仍待实跑确认）；mock 增加 offload-log 场景。
- 仍需真实设备：真实加载日志的行格式确认；真实 -ngl 下实际卸载层数。

## G2 完整分片核对
- 现状：预检逐个列出 .gguf 文件但不分组；包装器只校验 -m 指定的单个文件；
  多分片模型缺一片也能进入阶段 B，manifest 只有单文件 SHA256。
- 闭合（结构）：预检按 `-00001-of-00002.gguf` 命名分组，报告 shard_groups 与
  complete/missing；包装器运行前核对组内全部分片的字节数与 SHA256，缺片或
  哈希变化即 FAILED；manifest 记录全部 shard。
- 仍需真实设备：真实多分片 GGUF 模型上的一次完整跑通。

## G3 manifest 不完整
- 现状：无预检报告引用（文件 SHA256）、无环境冻结信息、无引擎退出码、
  无原始输出/ stderr 文件 SHA256、无执行人、无运行时长、无分片清单、
  无请求/实际卸载区分；无 machine-readable 的 schema，字段全靠文档约法。
- 闭合（结构）：manifest v2 补齐上述字段；新增 data/experiment-manifest.schema.json
  （draft 2020-12）；包装器写 manifest 前做必填字段自检；测试用 jsonschema
  对照 schema 文件校验真实产物。
- 仍需真实设备：无（schema 与字段均为结构性工作，已用模拟产物验证）。

## G4 冻结参数校验不完整
- 现状：包装器不校验输出的 n_gpu_layers 是否等于请求的 --ngl；不校验 pp/tg
  两行是否属于同一模型/同一引擎提交；不校验模型文件 GGUF 魔数；
  不校验预检报告的 tool 名称与版本。
- 闭合（结构）：parse_bench_output 增加 expected_ngl 校验与 pp/tg 一致性校验；
  包装器检查模型魔数（前 4 字节须为 GGUF）与预检 tool/version；--timeout
  明确为 harness 参数，不属于冻结命令。
- 仍需真实设备：无（校验逻辑已用模拟夹具验证）。

## G5 性能记录导出缺失
- 现状：只有 manifest.json 与原始输出文件；无独立的性能记录导出，派生指标
  只存在于 manifest.results 内，无 wall-clock 时长。
- 闭合（结构）：通过的运行写 performance.json（派生指标、逐次样本统计、
  稳定性判定、wall-clock 时长）；失败的运行不写 performance.json（不估算、
  不补数），只写 manifest。
- 仍需真实设备：无。

## G6 预检项补齐
- 现状：不校验 GGUF 魔数；不检查多分片完整性；--help SHA256 只记录不比对；
  磁盘检查只看模型目录，不看结果输出目录。
- 闭合（结构）：魔数检查、shard_groups、--expected-help-sha256 可选比对、
  --out-dir 磁盘检查；预检报告 version 升为 2。
- 仍需真实设备：--expected-help-sha256 的冻结值须在首次真实 run 时登记。

## G7 模拟覆盖不足
- 现状：只有 ok / missing-fields / empty / fail 四种场景；无超时、无样本不稳定、
  无 ngl 不一致、无加载日志证据场景。
- 闭合（结构）：mock 增加 timeout / unstable / ngl-mismatch / offload-log；
  新增 fixtures llama-bench-unstable.json、llama-bench-ngl-mismatch.json；
  测试覆盖全部场景与分片/魔数路径。
- 仍需真实设备：模拟值来自 llama-bench README 示例，非 DGX Spark 实测，
  不得引用为实测结果（mock 文档与协议均已声明）。

## 不在本轮闭合（协议 v2 范围外）
- 阶段 C 并发请求（llama-server，另立协议）。
- 实测内存带宽探针（不在 v2 中）。
- TTFT 测量（需要请求级工具，不在 v2 中）。
- 功耗记录（需独立测量工具，不在 v2 中）。
