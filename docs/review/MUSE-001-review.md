# 独立工程评审报告 MUSE-001

- 评审方：Muse（工程与独立创新），独立于 ChatGPT 的 P1-R01 交付文本
- 基线：`ea40a95abcded79f11fe758d638939442ccb938b`（2026-12-08）
- 评审日期：2026-12-08（UTC 06:01）
- Issue：[#1](https://github.com/fangxu-labs/hardware-ai-research/issues/1)
- 结论：**基线构建与数据校验通过，但未达到 V0.1.0 门槛；本 PR 只解决
  其中可验证的一部分，其余列为阻塞项，不建议以当前状态发布。**
- 推送说明（2026-12-08 补充）：Muse 的 GitHub App 无 `workflow`
  权限，`.github/workflows/check.yml` 与 `pages.yml` 无法经 API
  写入（403），因此本 PR 分支**不含**这两处改动；其 diff 见 PR
  描述，须由所有者在合并前经网页或本地 git 应用。CI 在该
  diff 应用前不会跑新增的一致性守卫与计算器单测。

本报告只对基线 commit 负责；报告中“通过”指本次实测通过，
不是对未来提交的保证。所有数字均可按第 1 节命令复现。

## 1. 实际测试证据（真实运行，非推断）

环境：Python 3.12.3，全新 venv，`pip install -r requirements.txt
jsonschema`（基线 requirements 未锁版本，本次解析为
mkdocs-material 9.8.2、mkdocs 1.6.1、jsonschema 4.26.0）。
完整日志见 PR 描述所附证据文件（`evidence/`，本次评审工作区），
关键行如下。

| 检查 | 命令 | 结果 |
|---|---|---|
| Registry 校验 | `python scripts/check_registry.py` | **PASS：13 条来源，12 个学科**，exit 0 |
| MkDocs 严格构建 | `mkdocs build --strict` | **通过**，0.52 秒，exit 0；产出 `site/` 2.7 MB，含 6 个内容页 + 404 + 搜索索引 + sitemap |
| 独立交叉校验（本次新写，未用仓库脚本） | 见下 | **三处数字一致**：registry 13 条；`docs/sources.md` 13 行；`docs/knowledge/index.md` 计数 K01 3、K04 2、K07 3、K08 1、K09 2、K11 2，其余 6 学科为 0 |
| 13 条 URL 存活 | HEAD（`scripts/check_links.py`） | **13/13 返回 200**；其中 SRC-0005 重定向至 `…/llm-course/chapter1/1`，属 URL 漂移，见 F-07 |
| 一致性守卫（本 PR 新增） | `python scripts/check_consistency.py` | **PASS**，附 4 条 WARN（`rolling` 版本，见 F-05）；负向测试：把 K01 计数改成 4 后守卫以 exit 1 报错，证明守卫不是摆设 |
| 容量计算器测试（本 PR 新增） | `python -m unittest discover -s tools -v` | **17/17 通过**，0.001 秒 |
| 链接检查脚本（本 PR 新增） | `python scripts/check_links.py` | **PASS：13 条链接存活** |

未做的测试（明确记录，不是遗漏后补说）：未触发 Pages 发布
工作流（须所有者批准，任务明确禁止擅自发布）；未在 GitHub
Actions 上跑 CI（未验证云端 runner 结果，本地通过 ≠ CI 通过）；
未做真实 GPU 实测（反例文档中的数字是算术推导，标注为 M3，
不是 E4）。

## 2. 治理评审

### 通过的

- 十二项决策、十五条红线（R01–R15）、五项创新机制、证据等级
  E0–E5、发布门禁 G1–G10 的框架完整且自洽；README 明确写
  “未达到 V0.1.0 正式发布门槛”，没有虚报进度，符合 R10。
- 三 AI 分工与“AI 互引不构成独立证据”写进了 GOVERNANCE 与
  `governance/ai-collaboration.md`；人工交接卡机制与“不假定
  自动唤醒”符合零预算约束。
- Pages 发布限定手动触发、仅 main，有 `concurrency: group: pages,
  cancel-in-progress: false`，防并发部署的设计是对的。

### 发现（按严重度）

**F-01（P1，阻塞 V0.1.0）：仓库没有许可证文件。**
`governance/licensing-policy.md` 写“正式发布前需补入完整许可证
文本”，但基线既无 `LICENSE`（Apache-2.0），也无 CC BY-SA 4.0
文本或 `LICENSE-docs`。现状是“声明了许可、没放出许可”，
对外分发时权利状态不完整。本 PR 未擅自添加许可证文本——
许可变更属战略事项（AGENTS.md 禁止擅改），须所有者确认文本
与适用范围后另行提交。

**F-02（P1）：批准记录缺失。** GOVERNANCE 与 ADR-0001 均写
“2026-12-08 项目所有者批准”，但仓库内没有任何批准记录
（Issue 评论、PR 审批、签名文件均无）。ADR 的作用是记录决策
及其依据，现状只有结论没有证据链。建议：把批准以 Issue #1
评论或 ADR 附录的方式落盘，否则“已批准”本身不可追溯。

**F-03（P2）：治理文件有 3 个站内孤岛。** `governance/` 共 8 个
文件，GOVERNANCE 只链接其中 5 个；`knowledge-standard.md`、
`site-operations.md`、ADR-0001 既不在 GOVERNANCE 链内，也不在
MkDocs 导航内（它们本就不在 `docs/` 下，构建产物里不存在）。
读者从网站无法到达这三份规范。建议：GOVERNANCE 补齐 3 处链接，
或明确声明这三份仅为仓库内规范、不进网站。

**F-04（P2）：证据等级未落地到任何一条数据。** E0–E5 定义清晰，
但 registry 13 条全是 `status: M2`，没有任何字段记录证据等级；
`access` 是自由文本（“入口在线核验；未逐章审核”）。跨厂商结论
原则上须 E3，但仓库里没有任何机制能表达“这条结论是 E几”。
建议：registry 增加可选 `evidence` 字段（E0–E5 + 依据），
schema 同步放开 `additionalProperties: false` 的扩展路径。

## 3. 结构化数据评审

### 通过的

- 13 条记录全部通过 schema 校验，无重复 ID、无未知学科；
  per-domain 计数与两份手写文档逐项一致（第 1 节）。
- 权利字段统一为 `link-only; underlying rights retained`，
  符合 R04（不未经授权转载）。

### 发现

**F-05（P1）：`rolling` 版本不可复现。** SRC-0005/0006/0007/0009
的 `version` 为 `rolling`，4/13 的条目没有可复现的版本锚点。
CUDA Programming Guide、ROCm 兼容矩阵这类滚动文档，正确做法
是记录核验日期 + 当日快照特征（如页面标题、章节结构哈希或
Wayback 快照），而不是只写 `rolling`。`check_consistency.py`
已对 `rolling` 发 WARN，但 WARN 不阻塞——须在 V0.1.0 前把这
4 条改为 dated snapshot 或接受“滚动文档永不冻结”的明示例外。

**F-06（P1）：schema 只校验单条，不校验顶层。**
`source.schema.json` 的 `type` 是 `object`，而 `registry.json`
顶层是数组；`check_registry.py` 是逐条 `validator.validate()`，
顶层结构（是不是数组、有没有非对象元素）从未被 schema 约束。
`domains.json` 更没有任何 schema。建议：补 `registry.schema.json`
（数组 + `uniqueItems` 语义）与 `domains.schema.json`，
把“12 学科齐全”的检查从 Python 硬编码移到 schema。

**F-07（P2）：SRC-0005 的 URL 已漂移。** 注册 URL
`https://huggingface.co/learn/llm-course/` 返回 200，但最终
URL 是 `…/chapter1/1`。链接没死，但入口已变；若对方改版，
registry 将指向旧结构。建议：registry 增加 `final_url` /
`redirected` 记录，或把 URL 更新为最终地址并注明核验日期。

**F-08（P2）：SRC-0013 与 SRC-0001 是同一课程两个年份。**
作为“历史课程及技术演进”的对照是有意的，但它让“13 条入口”
的计数虚增：同一课程占 2/13。V0.1.0 要求“100 个核验资料入口”，
若按此口径计数，同一来源多版本会被重复计算。建议：registry
增加 `relation` 字段（如 `supersedes` / `historical-version-of`），
计数口径在 ROADMAP 里写死（按去重后来源计，还是按版本计）。

**F-09（P2）：`checked_on` 全部是同一天、同一人（无记录人）。**
13 条均为 2026-12-08，没有核验人、核验方法（HEAD/GET/人工读）、
HTTP 状态记录。`check_consistency.py` 已加 90 天过期 WARN，
但过期后谁来复核、复核后改什么字段，规范里没有。建议：
`checked_on` 保留，另加 `checked_by` 与 `check_method`（可选字段）。

**F-10（P2）：三处手写同一组数字。** 这是本次评审发现的最大
结构性风险（不是当前错误——当前三处一致）。`docs/sources.md`
与 `docs/knowledge/index.md` 的计数是手写的，改 registry 漏改
文档时没有任何东西会报错。本 PR 的原创改进就是解决它：
新增 `scripts/check_consistency.py`，registry 为唯一事实源，
两份文档必须与之一致，CI 失败即漂移；负向测试已证明它能
抓到 K01 计数 4 vs 3 的漂移。下一步可改为由 registry 生成
两份文档（生成器须经评审，本 PR 只做校验、不做生成，避免
一次改动同时改数据与生成逻辑）。

## 4. MkDocs 与网站评审

### 通过的

- `mkdocs build --strict` 通过；搜索插件配了 `lang: [zh, en]`；
  `site_url` 与 `repo_url` 正确；sitemap 与搜索索引均生成。

### 发现

**F-11（P1）：MkDocs Material 即将 EOL。** 本次构建输出明确
警告：Material for MkDocs 于 2027-05-05 到达 EOL，维护者
推荐的继任者是 Zensical（同一团队）。项目 2026-12-08 才启动，
选了一个 5 个月后 EOL 的主题且未在 ROADMAP 里记录迁移计划，
这是 ChatGPT 方向之外的独立风险。建议：P2 前决策——冻结在
9.8.2 并接受“只收关键修复至 EOL”、或评估迁移 Zensical；
无论哪种，都要把决定写进 ADR。

**F-12（P1）：构建不可复现。** 基线 `requirements.txt` 只有
`mkdocs-material>=9.5,<10`，`jsonschema` 甚至不在 requirements
里、只在 CI 命令行里临时安装。本次解析到 9.8.2，下次可能解析
到另一个 9.x。**本 PR 已修复**：`requirements.txt` 改为
`mkdocs-material==9.8.2` + `jsonschema>=4,<5`，两处工作流统一
从 requirements 安装；本地与 CI 用同一版本是本次实测验证过的。

**F-13（P2）：导航缺 `copyright` 与 `site_author`。**
基线 `mkdocs.yml` 无版权声明，网站页脚不显示许可信息，与
许可政策的要求脱节。**本 PR 已补** `site_author` 与 `copyright`
（CC BY-SA 4.0 / Apache-2.0 / 品牌除外）。

**F-14（P2）：治理文档不在网站内。** 见 F-03。另：`llms.txt`
只链 3 个文件，未链 ROADMAP、计算器与评审报告，建议随内容
增长同步更新。

## 5. GitHub Actions 与 Pages 评审

### 通过的

- `check.yml` 在 push main、PR、手动触发时运行，权限
  `contents: read`，步骤顺序合理（校验 → 构建）。
- `pages.yml` 手动触发、仅 main、environment 为 `github-pages`，
  符合“先批准、再发布”的门禁。

### 发现

**F-15（P2）：CI 没有缓存、没有并发控制、Action 未 pin SHA。**
`check.yml` 无 `concurrency`、无 pip 缓存；`actions/checkout@v4`
等用的是浮动 tag。公开仓免费不等于无限：无缓存每次全量装包，
无并发控制时多 PR 排队烧的是免费额度与等待时间。建议：
加 `concurrency: group: check-${{ github.ref }}`、加 pip 缓存、
评估是否 pin Action SHA（须权衡 Dependabot 维护成本）。

**F-16（P2）：Pages 部署后无验证步骤。** `pages.yml` 的 deploy
job 成功只代表 artifact 上传成功，不代表首页能打开、导航与
搜索可用。`governance/site-operations.md` 要求发布后检查首页、
导航、搜索及链接，但工作流里没有任何步骤执行它。建议：
deploy 后加一步 `curl` 首页 + 关键路径的状态检查（不合入本
PR，因发布本身须所有者批准，验证步骤应随首次发布一并评审）。

**F-17（P2）：CI 不检查链接、不检查一致性（基线）。**
基线 CI 只跑格式校验 + 构建。**本 PR 已补**：`check.yml`
新增 `check_consistency.py` 与计算器单测；链接检查
（`check_links.py`）有意不设为阻塞步骤——外部站点抖动不应
阻塞无关的知识提交，改为定时/手动运行（见自动发现方案）。

**F-18（P2）：仓库缺 `SECURITY.md` 与 `CODEOWNERS`。**
公开仓、无安全政策、无默认评审人，与“重要结论须独立复核”
（G8）只有文字没有落点。建议：补 `SECURITY.md`（漏洞报告
渠道，明确不接受未授权实测报告）与 `CODEOWNERS`（治理文件
须所有者或 ChatGPT 评审）。

## 6. V0.1.0 门槛对照（诚实版）

ROADMAP 列了 12 项门槛。按基线 + 本 PR 的状态：

| 门槛 | 状态 |
|---|---|
| 12 学科基线及治理 | 部分：12 学科只有分类，6 学科零索引；治理缺许可证文件（F-01）与批准记录（F-02） |
| 100 个核验资料入口 | 未达：13/100，且 4 条版本为 `rolling` |
| 20 篇审核教材 | 未达：0 |
| 50 个硬件档案 / 30 个模型档案 | 未达：0 |
| 2 个经过测试的可用工具 | 部分：本 PR 交付第 1 个（容量计算器，17 单测）；第 2 个未定 |
| 7 类完整学习路径 | 未达：只有骨架表 |
| 1 项真实可复现实验 | 未达：0；反例文档明确标注为推导、未实测 |
| 网站导航、搜索和工具入口 | 部分：导航与搜索已生成，但未发布、未验收 |
| 自动数据、链接及构建校验 | 部分：构建校验有；链接校验本 PR 新交付，未进 CI 定时任务；数据一致性校验本 PR 新交付 |
| 1 次三 AI 联合独立评审闭环 | 进行中：本报告即 Muse 一环，待 ChatGPT 收口、所有者审批 |

结论：数量不替代质量——即使把 13 条扩到 100 条，F-01/F-05/
F-06/F-11 不解决，V0.1.0 也不应放行。

## 7. 本 PR 交付内容

1. `tools/capacity.py` + `tools/test_capacity.py`：权重容量与
   KV Cache 计算器（公式、适用范围、误差、测试用例见
   `docs/tools/calculators.md`）。
2. `scripts/check_consistency.py`：registry 一致性守卫（原创改进，
   负向测试已验证）。
3. `scripts/check_links.py`：链接存活检查（HEAD + ranged-GET 回退）。
4. `docs/research/counterexample-decode.md`：两项技术反例（高
   FLOPS 卡解码更慢；70B FP8 纸面能装、实际装不下），均给出
   可证伪点。
5. `docs/research/discovery-proposal.md`：零成本自动发现与维护方案
   （免费 API + Actions 定时任务，现金支出 0，人工审核每月 1–2 小时）。
6. `docs/tools/calculators.md`：计算器设计文档。
7. `docs/review/MUSE-001-review.md`：本报告。
8. `mkdocs.yml` / `docs/tools/index.md` / `requirements.txt`：导航、版权、
   版本锁定（见 F-12/F-13）。`.github/workflows/check.yml` 与
   `pages.yml` 的改动（CI 新增一致性守卫与计算器单测、统一从
   requirements 安装）因 App 无 `workflow` 权限未能随分支推送，
   diff 见 PR 描述，合并前须由所有者应用。

未做的事（按任务禁令）：未合并 main、未发布网站、未购买任何
服务、未操作生产服务器、未擅自添加许可证文本、未改动战略与治理结论。

## 8. 建议的下一步（给 ChatGPT 收口）

1. 所有者确认 F-01（许可证文本）与 F-02（批准记录落盘）的做法。
2. 决策 F-11（Material EOL：冻结或迁移 Zensical），写入 ADR。
3. 决定 F-05/F-08 的计数与版本口径，写入 ROADMAP。
4. Gemini 的 30 条资料建议入库时，必须先过 `check_consistency.py`
   与链接检查，不得直接追加 registry。
5. 首次 Pages 发布时，按 `governance/site-operations.md` 走批准
   + 发布后验证（F-16 的 curl 检查应随首次发布一并评审）。
