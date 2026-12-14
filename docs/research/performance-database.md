# RES-0044 性能数据库与公开基准比较

M3候审；外部发布者报告，非方序实测。固定MLPerf Inference v5.1提交 5ea4f62ef62536e6bf4d78a9b440fb9035ddfb4a，直接核对四套系统原始结果表，仅登记必要事实数值及证据链接。Llama2-70B-99、Closed，Server/Offline分别存储。

| 提交者 | 系统加速器 | 数量 | Server tokens/s | Offline tokens/s |
|---|---|---:|---:|---:|
| Cisco | NVIDIA H100 SXM 80GB | 32 | 122274 | 124879 |
| AMD | AMD MI300X 192GB | 8 | 24593.8 | 27803.9 |
| AMD | AMD MI325X 256GB | 8 | 32027.6 | 34520.4 |
| NVIDIA | NVIDIA B200 SXM 180GB | 8 | 99123 | 101527 |

## 比较边界
同一benchmark、版本、division、scenario、unit才允许比较报告系统吞吐；仍需核对数量、主机、精度、引擎、拓扑及服务约束。即使同为8卡，也不是受控硬件因果实验。禁止将总吞吐倒数当单请求TPOT，不用TDP估算实测功耗。实际完整日志及规则仍待独立审核。

## 研究和验收
本地实验单独存储模型权重哈希、软件、硬件、负载、原始输出、授权和失败证据。外部报告不升级为本项目E4/E5。公开结果8条四个系统，本项目真实设备记录0。运行 `python tools/benchmark_catalog.py` 校验来源。K11-05已具备外部数据库候选产品，但真实跨设备验证仍未闭合；K11-06功耗和质量未获本地实测。

[查询固定版本原始报告](../tools/browser/benchmarks.html)。来源 SRC-0371、SRC-0372、SRC-0373、SRC-0374，见[资料索引](../sources.md)。

## 本地性能与能耗数据候审验收 V1

新增离线入口 `python tools/measurement_acceptance.py /path/to/private-run`。仅校验本地已有证据，不连接设备、不启动实验、不上传数据，不改变外部基准目录。真实设备实验须事先获得所有者授权，原始日志及可能敏感的配置留在私有目录。

每个目录使用 `measurement.json`（version=1），以下字段必须齐全：

| 字段 | 约束 |
|---|---|
| kind | local-measurement-candidate 或 synthetic-fixture |
| run_id / authorization_ref / operator / system | 非空；授权引用由人工核验，程序不能证明授权真实性 |
| configuration | model_sha256、engine_revision、precision、workload_sha256、protocol、input_tokens、output_tokens、concurrency、quality_rule、measurement_boundary、meter_method |
| artifacts | raw、environment、samples，各为 path 与 sha256；路径相对运行目录，禁止逃逸及符号链接 |
| status / reason | passed 时 reason=null；failed 时非空原因且 samples=null |

V1 仅支持固定长度、固定并发的一波请求：每次重复的已完成输出 token 数必须等于 output_tokens × concurrency。至少五次重复；每行样本为 elapsed_s、completed_output_tokens、ttft_ms、tpot_ms、energy_j、quality_pass。TTFT/TPOT 是依协议定义的每轮汇总量，不能当作跨请求尾延迟；energy_j 为同一固定工作负载在规定边界内实际积分的总能量（不能由TDP替代），meter_method 必须说明仪表及采样方法。测试前固定质量规则、测量边界和暖机/采样方案。归一化样本到原始日志的映射仍须人工独立复算，程序不自动证明样本是真实测量。

程序复算每轮输出 tokens/s、各指标均值及样本标准差、CV；任一 CV>20% 标为 unstable（V1候审稳定性门槛，不是通用科学标准）。不丢弃失败记录。没有能耗计量时本协议不通过，纯推理实验仍按 EXP-001 原协议保存，不补零。

跨设备候选比较：`python tools/measurement_acceptance.py /path/to/run-a --compare /path/to/run-b`。仅接收不同 run_id、相同配置和计量边界的结构通过记录，禁止合成记录混入；比较结果只表示系统报告比值，不支持硬件单因果推论。所有返回均为 approved=false；真实性、仪器校准、权限、原始样本复算和独立审核需另行验收。本入口是候审校验器，不会自动把数据发布到公开数据库。

当前本项目真实实测记录仍为 0；K11-05/K11-06 保持开放。测试通过仅说明软件验证逻辑，不证明硬件性能。

## K11-05 学习任务（无需真实设备）

从固定报告选择BENCH-0003与BENCH-0005，核对同为v5.1、Closed、Llama2-70B-99、Server和8卡，计算报告系统吞吐比32027.6/24593.8≈1.302。再比较BENCH-0003与BENCH-0004，解释为什么场景不同不能直接排名。与BENCH-0001的32卡系统比较时不得把系统吞吐比解释为单卡性能。交付证据表包含版本、场景、质量门槛名称、源文件链接、设备数、原始单位与未知功率；需要真实设备的复现放入R01-04/R01-05门禁，不以教学练习冒充实测。

能耗采样与质量独立门禁参见[能耗、性能与质量的测量工程](energy-quality-lab.md)。2026-12-10：两个K11知识点均有阅读及练习，真实跨设备和能耗实验仍开放。

## 多模型固定报告扩展（2026-12-10）

直接读取SRC-0374固定提交同一B200 8卡系统报告，新增11条tokens/s观察；总计19条、5个benchmark身份。报告结果列含Server、Interactive与Offline，三者独立。Llama3.1-8B Interactive为Queries/s，本轮不入tokens/s目录；其他样本/查询单位也不混入。

| Benchmark | Server | Interactive | Offline |
|---|---:|---:|---:|
| llama2-70b-99 | 99123 | 59545.4 | 101527 |
| llama2-70b-99.9 | 99123 | 59545.4 | 101527 |
| deepseek-r1 | 18592.2 | 未报告 | 33379 |
| llama3.1-405b | 1240.42 | 751.37 | 1624.11 |
| llama3.1-8b | 128541 | 非同单位 | 136752 |

以上均为NVIDIA提交者系统报告，非真实本地测量；同为tokens/s不代表模型、输入分布、质量与延迟约束一致。禁止用不同benchmark比较GPU性能。功耗未知，未填充。浏览器增加模型筛选，保持原始来源链接。
