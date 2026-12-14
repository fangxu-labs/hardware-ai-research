# 整体建设有限验收矩阵 V1（候审执行口径）

所有者于2026-12-10要求持续完成全部建设工作，审批集中在最后。为防止无限扩张或倒算完成率，本矩阵把原八个能力域细分为40个明确工作包，保留原建议权重但不擅自批准。最终100%是约定能力的实际交付和证据闭合，不是知识库记录数量或全球知识穷尽。

唯一机器可读入口：`data/construction-gates.json`。每包有 criterion、evidence、construction、verification、approval、next、dependency；追加或变更验收分母必须保留理由与版本，不因阻塞降低门槛。

- implemented：候选实现存在，仍可有独立复核、真实用户试用或审批要求。
- partial：有实际未完建设或证据闭环，后续执行者应优先完成 next，不止写计划。
- external-blocked：剩余真实设备、人员、客户或正式发布依赖；记录阻塞后推进其他工作。若尚有独立可做的准备包，仍应实际完成。
- verification：CI通过只证明覆盖的自动检查；documented-review只覆盖固定报告中的核对范围；pending/external均不是完成。
- approval：原批准基线不变，新增能力统一 deferred。自动化不得推断最终批准。

```bash
python tools/construction_status.py
python tools/construction_status.py --queue implementation
python tools/construction_status.py --queue external
python -m unittest discover -s tools -p 'test_construction_status.py' -v
```

程序只验证矩阵结构、文件存在、路径边界和状态约束，不能验证科学事实、真实授权或评审人身份。每次迭代从最新提交读取矩阵，先检查上轮CI，再做实质缺口，附固定提交、真实运行及独立证据更新对应工作包。不能把所有外部阻塞从分母剔除后宣称100%；独立可实施工作完成与整体证据闭合分账。全部可独立建设工作完成后，集中提交用户审批和真实外部执行清单；不擅自合并、发布、修改许可或操作生产。
