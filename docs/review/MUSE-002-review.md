# MUSE-002 独立评审与修复报告

- 基线：MUSE-001 分支头 `d6992948`（PR #2 未合并）
- 收口依据：ChatGPT P1-R02 阶段收口，Issue #1 评论 7508291681
- 结论：ChatGPT 指出的计算器问题已全部修复并有测试覆盖；
  Zensical 已在独立分支实测，结论是可迁、不宜立即切换；
  浏览器工具与选型器已交付并与 Python 逻辑对齐。**仍未合并
  main、未发布网站、未新增费用。**

## 1. ChatGPT 收口意见逐项落实

| 收口意见 | 落实 | 证据 |
|---|---|---|
| tied 参数负值/超量 | `weight_bytes` 拒收，测试覆盖 | `test_capacity_boundaries.py` |
| 负 sliding_window 导致负 KV | `KVSpec.__post_init__` 拒收 | 同上 |
| GQA 头数约束（q/kv 整除） | 要求 `q_heads`，且 `kv_heads <= q_heads`、`q_heads % kv_heads == 0` | 同上；原始 4 处测试补真实 `q_heads`，期望值不变 |
| max_batch 与滑动窗口/分页口径 | `kv_bytes` 与 `max_batch_for_kv` 共用 `_per_sequence_kv_bytes` | 跨函数一致性测试：窗口+分页下 batch=7 预算恰好对应 max_batch=7 |
| 负向与跨函数一致性测试 | 新增 23 个测试 | 40 个测试全过（原始 17 个保留） |
| FP8/INT4 标题错误 | 反例 2 标题与正文修正：FP8 70B = 70 GB，INT4 70B = 35 GB | `counterexample-decode.md` |
| GB/GiB 混用 | 全文统一口径：80 GB（十进制）与 80 GiB（85.90 GB）分别列出，结论在两种口径下均成立 | 同上 |
| 上界排序 ≠ 实测排序 | 反例 1 增加“上界与实测的区别”一节：可达带宽 50% 时结论翻转 | 同上 |
| 预填充口径 | 改为“已处理且保留的输入 + 已保留的输出 token”，不再按“已生成长度”计 | `capacity.py`、`calculators.md` |
| Material EOL，冻结并独立评估 Zensical | 独立分支 `muse-002/zensical-eval` 实测，报告见 `docs/review/MUSE-002-zensical-eval.md` | 见 §2 |
| CLI 输入错误 | exit 2 + 一行信息，不打印 traceback；新增 `maxbatch` 子命令与 `--tied-embedding-params` | 测试覆盖 |

另有一处 MUSE-002 自查发现：Python `round()` 是银行家舍入，
JS `Math.round` 是 half-up，两者在 17.15625 GiB 这类边界值上
差 0.0001。已统一为 half-up（`capacity.py::_round4`），
`bytes` 字段仍为精确值，显示值只是展示。

## 2. Zensical 评估（独立分支实测）

- 分支：`muse-002/zensical-eval`（基线 `d6992948`），评估结束
  时工作区干净、无提交改动。
- Zensical 0.1.5，`mkdocs.yml` 零改动：`zensical build` 通过
  （0.48 秒，严格模式 0.22 秒），11 页，URL 与导航与 Material
  构建逐项相同；搜索索引 48 条对等；sitemap 10 条 URL 相同
  （缺 `.gz` 变体）。
- 数学公式：Zensical 把 6 处 `$$` 转为 arithmatex 结构，
  Material 留字面 `$$`；但两边产物里都没有 MathJax/KaTeX 库，
  所以目前都未排版显示——报告中明确写了这一点，不宣称已解决。
- 搜索交互未在真实浏览器逐键验证；Pages 发布未实际跑通。
- 结论：可迁、不宜立即切换；切换是一次可回滚操作（已实测
  回滚到 `mkdocs build --strict`，11 页）。完整报告见
  `docs/review/MUSE-002-zensical-eval.md`。

## 3. 浏览器工具（无后端）

- `docs/tools/browser/capacity.html` + `capacity.js`：无后端、
  无网络请求、离线可用；`mkdocs build` 原样发布到
  `site/tools/browser/`（已验证）。
- 与 Python 的一致性：共享用例 `tools/browser/consistency.json`
 （7 权重 + 6 KV + 3 maxbatch + 5 错误用例，由 Python 生成），
  `node tools/browser/test_consistency.js` 全过；DOM 接线另有
  一次性冒烟验证（权重/KV/组合/错误路径均 OK，见
  `evidence-muse002/browser-dom-smoke.log`）。
- `tools/test_browser_consistency.py` 另校验：用例文件过期即
  失败、页面无 CDN/后端引用、构建产物包含该工具。

## 4. 独立创新：工作负载锚定算力选型器

- `tools/selector.py` + `docs/tools/selector.md`，7 个测试。
- 设计：淘汰优先，不宣布胜者。按工作负载（模型、batch、保留
  序列长、TPOT 目标）淘汰容量不足与上界已慢于 SLO 的卡，把
  幸存者按可达带宽下的每百万 token 成本下限排序，并标注仍须
  实测。成本是下限（上界吞吐算出的成本只会偏低），报告中明示。
- 工作示例即反例 1 的两张卡：SLO 5 ms/token 时 GPU-A 淘汰、
  GPU-B 判 `UNDECIDABLE`（答案取决于实测）；SLO 12 ms 时两张
  幸存，GPU-B 成本更低排第一，但推荐语仍是“先实测再买”。

## 5. 仍未闭合（交 ChatGPT 收口 / 所有者审批）

- PR #2（MUSE-001）与 PR #3（ChatGPT 的 8 条新资料入口，
  分支 `research/p1-r02-source-and-review`，提交 `a043e37`）
  均未合并；本分支基于 PR #2 头提交，与 PR #3 的 registry/
  知识表/roofline 改动存在分支分歧，合并顺序由收口方决定。
  本轮未动 registry，不与 PR #3 的资料内容冲突。
- 两个 workflow 文件仍不在任何分支里（Muse GitHub App 无
  `workflow` 权限，API 写 403；diff 在 PR #2 描述中，合并前须
  所有者应用）。本轮新增的测试因此同样只在本地通过，未跑云端 CI。
- F-01 许可证正文、正式 Pages 发布、云端 CI 仍未闭合。
- Zensical 切换未做：本轮只交付评估报告，不改构建配置。
