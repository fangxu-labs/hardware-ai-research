# MUSE-003 独立复验报告：PR #5 集成版本（固定提交 03daf64）

状态：候审复验报告。复验对象为 ChatGPT 统一集成 PR #5 的固定提交 `03daf640bec366c09a4a8b224643eb8692468b6d`；本报告的全部本地结果都在该提交的独立 worktree 上跑出，不是对云端日志的转述。

## 云端运行核验

- 运行：https://github.com/fangxu-labs/hardware-ai-research/actions/runs/48012147216，工作流 `Knowledge and site checks`，事件 `pull_request`，头提交 `03daf64`，状态 completed，结论 **success**。
- 作业 147292396086（`check`）：14 个步骤全部 success，包括 `check_registry.py`、`check_consistency.py`、`unittest discover -s tools -v`、`node tools/browser/test_consistency.js`、`mkdocs build --strict`。两个 workflow 文件（`check.yml`、`pages.yml`）均已实际写入并回读，与 MUSE-001/002 时的 403 情况不同——本轮工作流权限问题确实已解决，不再是阻塞项。

## 本地独立复验（2026-12-08，Python 3.12.3，全新 venv）

| 检查 | 结果 |
|---|---|
| Registry | PASS：21 条来源，12 个学科 |
| 一致性守卫 | PASS（21 条与 `sources.md`、知识表一致；4 条 `rolling` 版本 WARN 未变：SRC-0005/0006/0007/0009） |
| Python 测试 | **54/54 通过**（与云端声称一致；相对 MUSE-002 的 51 个新增 3 个：batch TPOT、UNDECIDABLE 推荐、MoE 拒绝） |
| JS↔Python 一致性 | PASS：21 个共享用例 |
| 链接存活 | 19/21 直接通过；SRC-0019 与 SRC-0020（semiconductors.org）对自动化请求返回 403，但经浏览器实读确认页面真实存在且内容正确（2026/2025 年 SIA 报告页）——属于反爬墙导致的误报，不是死链 |
| `mkdocs build --strict` | 通过，0.49 秒，15 个 HTML 页；浏览器工具已发布到 `site/tools/browser/` |
| 冲突标记扫描 | 无 `<<<<<<<` / `>>>>>>>`；合并提交 d703cf1 保留 PR #2/#4 与 PR #3 双方历史 |

完整日志：`evidence-muse003/part1-verification.log`；独立 TPOT 脚本与日志：`evidence-muse003/part1-tpot-independent.py`、`.log`。

## Batch=16 TPOT 修正：独立复验通过，且确认旧口径确实错了

MUSE-002 的选型器有一个真实缺陷：`tpot = 1000 / bound_tok_s`，其中 `bound_tok_s` 是**全 batch 总吞吐**，而 TPOT 是**单序列**每 token 时间。batch=1 时两者相等，测试全过；batch=16 时旧口径把 TPOT 低估 16 倍。

独立手算（7B BF16，W=14 GB，2P=14 GFLOP/token）：

- GPU-A（100 TFLOP/s，2 TB/s），batch=16：强度 I=16 FLOP/B，上界算力 min(100, 2×16)=32 TFLOP/s，总吞吐 2285.71 token/s，单序列 TPOT = 1000×16/2285.71 = **7.00 ms**。旧口径给出 0.44 ms（错 16 倍）。
- GPU-B（60 TFLOP/s，3 TB/s），batch=16：上界算力 min(60, 3×16)=48 TFLOP/s，总吞吐 3428.57 token/s，TPOT = **4.67 ms**；可达带宽 0.7 时 TPOT = **6.67 ms**。

仓库在 03daf64 的输出与手算逐项一致：GPU-A batch=16 SLO=5ms 时 TPOT 7.00 ms，判 INFEASIBLE -- bound；GPU-B 峰值 4.67 ms 通过、可达 6.67 ms 不通过，判 UNDECIDABLE。修正正确。

## Dense 适用边界、成本情景与 UNDECIDABLE 逻辑：通过

- `model_family` 非 `dense` 时构造即报错（"selector supports dense synchronous decode only; MoE requires a separate active-parameter and traffic model"）——MoE 被明确拒绝，不再静默误用。
- 成本字段由 `cost_per_million_tokens_usd_lower_bound` 改为 `cost_per_million_tokens_usd_scenario`，注释改为“Scenario estimate at assumed bandwidth, not an unconditional cost lower bound”。手算核对：GPU-B batch=1 可达 150 token/s、$1.5/h 时为 $2.7778/百万 token，与仓库输出一致。
- 无幸存者时推荐语改为“先实测 UNDECIDABLE 候选再改需求”，并点名 GPU-B；INFEASIBLE -- bound 的理由改为“在简化假设下”，不再宣称“任何实测都救不了”。

## 浏览器组合计算：真实浏览器复验通过

2026-12-08 16:40–16:41（CST），云端真实浏览器（Chromium）实测通过，共 6 步，全部与预期值逐字节一致。说明：任务原给的 jsDelivr 链接在本浏览器中以纯文本返回、无法交互，因此改用同一仓库、同一提交 `03daf64`、同一文件 `capacity.html` 的 raw.githack 渲染镜像测试，`capacity.js` 从同一位置相对加载；未登录、未修改任何文件。

| 步骤 | 操作 | 结果 |
|---|---|---|
| 1 | 权重 7B BF16 | 14,000,000,000 字节（14 GB）✓ |
| 2 | KV MHA 32 层、32 头、d128、BF16、seq 4096、batch 1 | 2,147,483,648 字节；每 token 每层 16,384 B ✓ |
| 3 | 组合：权重 + KV + 激活 3 GB，预算 80 GB | 19,147,483,648 字节，fits=true ✓ |
| 4（关键回归） | **只改权重为 70B，不点权重/KV 按钮，只点组合计算** | 145,147,483,648 字节（= 140 GB + KV + 3 GB），反映新权重，fits=false ✓ |
| 5（关键回归） | **只改 KV 为 GQA-8，不点 KV 按钮，只点组合计算** | 143,536,870,912 字节（KV 部分同步更新为 536,870,912）✓ |
| 6 | 清空权重参数，只点组合计算 | 显示“错误：请修正权重或 KV Cache 输入”，不返回旧数字 ✓ |

结论：03daf64 对 MUSE-002 旧结果复用缺陷的修复有效；改参数后直接点组合计算能正确刷新。完整记录：`evidence-muse003/browser-combined-test.log`。

## 完整集成与双许可证

- 集成提交 d703cf1 为合并提交（8ac0cd7 + a043e37），保留双方历史；03daf64 在其上修正选型器、浏览器输入与 CI。PR #5 的 diff 相对基线共 35 个文件、3468 行新增——与 PR 描述一致。
- `LICENSE-CODE` 与 SPDX Apache-2.0 标准文本逐字节一致（10280 字节），`LICENSE-DOCS` 与 SPDX CC BY-SA 4.0 标准文本逐字节一致（18375 字节）；`governance/licensing-policy.md` 已更新指向两份文本。
- 第三方材料边界：仓库内未发现第三方全文镜像（SIA、IEEE IRDS 等只出现在 `sources.md` 的链接中）；但 **registry 的 21 条来源均无 license 字段**（逐项检查结果见 `evidence-muse003/`），“第三方材料仍须逐项检查”仍是未闭合项——许可文本齐了，逐源许可台账还没建。

## 工程验收结论

**结论：有条件通过（CONDITIONAL PASS），建议所有者批准合并 PR #5，但须先处理下列两项。**

通过的部分：固定提交 03daf64 与云端运行头提交一致；云端 54 Python 测试、21 共享用例、严格构建全部通过，本地独立复验逐项复现；batch=16 TPOT 修正经独立手算验证正确；Dense 边界、成本情景标签、UNDECIDABLE 推荐逻辑均已落实；双许可文本与 SPDX 标准文本逐字节一致；无冲突标记、无新增费用、无 main 合并、无网站发布。

条件（两项，均为验收前须闭合）：

1. 浏览器组合计算的真实浏览器复验——本报告发出时浏览器任务正在进行，结果以回执为准；若复验失败，PR #5 不得合并。
2. registry 逐源许可字段缺失——21 条来源均无 license 记录；建议在合并前或合并后首个任务中补齐（至少区分“可链接引用 / 需授权 / 未知”三档），否则“第三方材料遵从原许可”无法被检查。

未闭合（不阻塞本次合并，但须记录）：Zensical 暂不切换（公式显示、Pages 正式部署未验收）；4 条 `rolling` 版本不可复现；SIA 两条链接对自动化检查返回 403（浏览器实读存活，建议在链接检查中标注为“浏览器核验通过”）；PR #2/#3/#4 不得分别合并（会造成重复集成）；Gemini 已暂停，后续全盘通读；本轮新增的 3 篇候审教材、EXP-001 实验方案与创新课题见 MUSE-003 第二部分，候审中，未实测。

## 第二部分交付（本轮新增，全部候审）

- RES-0002 模型量化（`docs/research/quantization.md`）：FP8 E4M3/E5M2、MXFP8、NF4；全部数字由计算器算出或引自原始论文。
- RES-0003 注意力变体与 KV Cache（`docs/research/attention-kv.md`）：MHA/MQA/GQA/MLA；GQA 与 MLA 数字已从论文 PDF 原文核对。
- RES-0004 统一内存推理（`docs/research/unified-memory-inference.md`）：DGX Spark 预测账本，全部性能数字标注为预测。
- EXP-001 DGX Spark 首个标准化推理实验（`docs/research/experiment-dgx-spark-001.md` + `scripts/experiments/dgx-spark-001/precheck.py` 与 `run_decode_bench.py`）：只读预检（本机实测：无 GPU 时正确报 blocked，退出码 2）与可复现脚本（`--dry-run` 与解析器已本地验证）；**未操作任何真实设备**。
- 创新课题：统一内存设备的实测带宽感知批处理准入（`docs/research/innovation-unified-memory-scheduling.md`），含 H1–H3 与证伪标准。
