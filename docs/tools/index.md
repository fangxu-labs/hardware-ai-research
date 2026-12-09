# 技术工具中心

与知识库同等重要。首批计划：模型权重容量、KV Cache、GPU 对比、硬件适配。计算器需要明确公式、单位、限制、来源及测试。尚未完成正式工具验收。

- [模型权重容量与 KV Cache 计算器](calculators.md)（MUSE-001：已测试，17 个单测全过；MUSE-002：边界修复 + 23 个新增测试）——`tools/capacity.py`
- [浏览器版容量计算器](browser/capacity.html)（MUSE-002：无后端、无网络，与 Python 版共享用例并逐项对齐）——`docs/tools/browser/capacity.js`
- [工作负载锚定算力选型器](selector.md)（候审；仅 Dense 同步解码，P1-R03 修正批次 TPOT）——`tools/selector.py`
- [技术反例：峰值 FLOPS 与权重纸面容量](../research/counterexample-decode.md)（MUSE-001：候审）

研究示例：参数量 P（十亿）× 每参数字节数 B = 理论权重大小（十进制 GB）。70B × 0.5 = 35 GB，不含量化元数据、KV Cache、激活值或运行时开销；不能据此判定部署可行性。完整口径见[计算器文档](calculators.md)：70B INT4 = 35 GB = 32.60 GiB，且须另算 KV 与预留。

- [能耗、TCO 与链路规划工具](browser/planning.html)（候审，离线JS；情景计算，非报价或真实性能）。

- [硬件、模型与资料检索](browser/catalog.html)（离线可筛选类型、名称、状态，显示原始证据；不是自动选型排名）。

目录快照由 scripts/check_catalog_snapshot.py --write 重建，CI 检查与原始数据一致。证据维护：python scripts/maintenance_report.py 生成待核验清单，不自动修改日期或许可。
