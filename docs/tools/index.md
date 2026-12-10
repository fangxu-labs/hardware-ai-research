# 技术工具中心

与知识库同等重要。首批计划：模型权重容量、KV Cache、GPU 对比、硬件适配。计算器需要明确公式、单位、限制、来源及测试。尚未完成正式工具验收。

- [模型权重容量与 KV Cache 计算器](calculators.md)（MUSE-001：已测试，17 个单测全过；MUSE-002：边界修复 + 23 个新增测试）——`tools/capacity.py`
- [浏览器版容量计算器](browser/capacity.html)（MUSE-002：无后端、无网络，与 Python 版共享用例并逐项对齐）——`docs/tools/browser/capacity.js`
- [工作负载锚定算力选型器](selector.md)（候审；仅 Dense 同步解码，P1-R03 修正批次 TPOT）——`tools/selector.py`
- [技术反例：峰值 FLOPS 与权重纸面容量](../research/counterexample-decode.md)（MUSE-001：候审）

研究示例：参数量 P（十亿）× 每参数字节数 B = 理论权重大小（十进制 GB）。70B × 0.5 = 35 GB，不含量化元数据、KV Cache、激活值或运行时开销；不能据此判定部署可行性。完整口径见[计算器文档](calculators.md)：70B INT4 = 35 GB = 32.60 GiB，且须另算 KV 与预留。

- [硬件对比](browser/compare.html)（MUSE-006-T3：2–4 块硬件并排比较内存/带宽/算力/TDP，派生行可复算；空值显示为缺失，不参与比较）——`docs/tools/browser/compare.js`
- [模型硬件适配](browser/fit.html)（MUSE-006-T3：给定模型 + 硬件，判定权重 + KV + 激活 + 预留能否装下，给出 KV 与权重明细与可选 TPOT 下界；共享内存硬件不给“能装下”结论）——`docs/tools/browser/compare.js`
- [能耗、TCO 与链路规划工具](browser/planning.html)（候审，离线JS；情景计算，非报价或真实性能）。

- [硬件、模型与资料检索](browser/catalog.html)（离线可筛选类型、名称、状态，显示原始证据；不是自动选型排名）。

目录快照由 scripts/check_catalog_snapshot.py --write 重建，CI 检查与原始数据一致。证据维护：python scripts/maintenance_report.py 生成待核验清单，不自动修改日期或许可。

- [训练资源、Ring通信及业务收益规划](browser/resources.html)（候审；稠密6PD、状态均分假设、线路情景、收益兑现率；非实际训练或报价）。

集成复核：硬件比较不对混合内存口径排名；模型适配不将标称内存视作实际可用、不将任意滑窗确认为可部署；MoE 不套 Dense TPOT 下界，精度峰值严格对应。目录已补人工别名并由快照校验维护。

- [软硬件兼容、集群网络及部署规划](browser/deployment.html)：三个版本化必要条件规则、端口与链路预算、候审JSON配置记录；不声称全面兼容或生成生产命令。

- [公开性能数据库](browser/benchmarks.html)：MLPerf 5.1固定外部报告，按模型、场景和设备数筛选；支持同协议系统吞吐比及CSV导出。

- 企业采购BOM预检：`python tools/bom_review.py data/examples/bom-dual-fabric.json`，见[采购工作表](../industry/procurement.md)。检查原生端口、链路速率、交换故障域、SKU和报价完整性；不采购、不自动授权。
- 解码时延离线证伪：`python tools/decode_sweep.py data/simulation/decode-affine.json`，见[研究协议](../research/innovation-measurement-gap.md)，训练与留出分离，保留非线性反例。

- 能耗与质量练习：`python tools/energy_lesson.py data/simulation/energy-lesson.json`，见[测量工程教材](../research/energy-quality-lab.md)。
- 带宽感知准入对照：`python tools/admission_probe.py data/simulation/admission-probe.json`，见[研究课题](../research/innovation-unified-memory-scheduling.md)。

- 分块Attention练习：`python tools/attention_blocking.py`，见[算法教材](../research/attention-blocking.md)。

- [逐rank容量和副本故障域工作表](../solutions/rank-placement-workbook.md)：`python tools/rank_budget.py data/examples/rank-placement.json`。
- 公开基准CSV导出及同协议系统比较：`python tools/benchmark_export.py --benchmark llama2-70b-99 --scenario Server`；`python tools/benchmark_export.py --compare BENCH-0003 BENCH-0005`。导出保留全部原始证据字段，比较复用现有协议约束，非单卡性能排名。

2026-12-10：硬件对比支持关键词筛选、保留已选项、动态数量及原始来源。TDP、TBP和最大功率不是统一测量口径，显示标称数字与派生比值但取消功率优胜排名。
