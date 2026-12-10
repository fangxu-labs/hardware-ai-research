# 全球技术资料自动发现与维护方案（MUSE-001，零新增成本）

状态：方案（未实施）。约束：零新增预算、不买 API、不部署本地
知识库、不自动入库、不操作生产。所有新增来源先进入人工待审
队列，审核通过才进 `sources/registry.json`。

## 1. 原则

1. 只用免费、公开、无需密钥的接口与订阅源；有密钥的源一律不接。
2. 发现 ≠ 采集 ≠ 掌握。自动流程只产出“候选 + 元数据”，M2
   状态仍须人工点开入口核验后才能给。
3. 去重先于入库：URL 规范化（去 tracking 参数、统一末尾斜杠、
   跟随一次重定向取最终 URL）+ 标题归一化双重去重。
4. 任何自动写入 registry 的行为都是禁止的；自动流程只写
   `sources/candidates.json`（待审队列，git 可见、可审计）。

## 2. 免费来源（按学科缺口优先）

| 来源 | 免费接口 | 覆盖缺口 | 限额/注意 |
|---|---|---|---|
| arXiv API | `export.arxiv.org/api/query`，无需密钥 | K08/K09/K11 论文 | 每次 ≤ 200 条，礼貌间隔 3 秒；只取元数据，不下载 PDF 全文镜像 |
| OpenAlex API | `api.openalex.org`，无需密钥 | K02–K12 跨学科论文、引用关系 | 每日 10 万次（无密钥礼貌池），须带 `mailto` 联系邮箱参数 |
| Hugging Face Hub API | `huggingface.co/api/models` 等，无需密钥 | K09 模型卡、数据集卡 | 匿名限额较低；只读公开元数据，不下载权重 |
| GitHub 公开搜索/Release RSS | `api.github.com/search/repositories`（匿名 60 次/小时）+ 各仓库 releases atom | K07 工具、框架版本 | 匿名限额是硬约束：只查白名单仓库的 releases atom，不做全网搜索 |
| 厂商文档 sitemap / RSS | NVIDIA、AMD、Intel、JEDEC、PCI-SIG、MLCommons 等官方 sitemap.xml | K02/K03/K04/K05/K06/K07 官方资料 | 只跟随官方域名；CXL 等需接受条款的全文不下载，只索引入口 |
| 大学课程 RSS / sitemap | MIT OCW、Stanford、Berkeley 等 | K01/K07/K08/K09 课程 | 课程更新慢，月频即可 |
| 标准组织公开页 | NVMe、CXL、PCI-SIG、IEEE 公开摘要页 | K04/K05 标准 | 付费标准只索引公开摘要页，不绕付费墙 |

不在此表里的来源（付费数据库、需登录的平台、爬取反爬站点）
一律不接；新增来源须在 PR 里写明免费依据与限额。

## 3. 流程（全部跑在 GitHub Actions 免费额度内）

公开仓库的 Actions 对公开仓免费；私有仓才计费，本项目是
公开仓，因此以下流程零新增成本——但须遵守：不跑常驻服务，
只跑定时任务；单次运行控制在 10 分钟内。

```
每月 1 日 02:00 UTC，workflow_dispatch + schedule 双触发：
  1. 拉取各源的增量元数据（按“上次检查日期”过滤，只取新增/更新）
  2. 规范化 URL、去重（对 registry.json + candidates.json）
  3. 粗筛：标题/摘要含学科关键词、语言 en/zh、权利状态可链接
     （link-only；凡是要求转载全文的直接丢弃）
  4. 写 sources/candidates.json（字段与 registry 一致 + 发现日期
     + 来源渠道 + 建议学科 + 自动评分理由，不写 M 状态）
  5. CI 只校验 candidates.json 的 JSON 格式与 URL 格式，不校验内容
  6. 人工每月审一次队列：接受 → 手动写 registry（走正常 PR）；
     拒绝 → 记拒绝理由，30 天内同一 URL 不再进入队列
```

维护（链接腐烂）与发现共用一条流水线：

- 每周一次 `scripts/check_links.py`（已实现，HEAD + ranged-GET
  回退），结果写进 `sources/link-report.md`（日期、状态码、
  最终 URL），失败项进待审队列，不自动删 registry 条目——删
  除须人工确认（可能是对方站点临时故障）。
- `checked_on` 超过 90 天的条目由 `check_consistency.py`
  发出 WARN（已实现），不自动改日期——改日期等于谎称已核验。

## 4. 防劣化守卫

- 配额守卫：每个源单次请求数写死上限；任一源返回 429/403
  时当次任务立即停止该源，不重试、不换端点绕过（R13/R15）。
- 质量守卫：候选队列每月上限 50 条，超了先审旧的，不堆积；
  同一域名单月不超过 10 条，防止某一家厂商刷屏。
- 版权守卫：只存 URL + 独立写的一句话 focus，不存摘要全文、
  不存 PDF；`rights` 字段必填 `link-only`。
- 证据守卫：自动评分只是排序依据，永远不写进 registry 的
  `status` 或 `access` 字段；M 状态只能由人工核验后写。

## 5. 实施顺序（建议，不自动执行）

1. 先合入 `scripts/check_links.py` + `check_consistency.py`
  （本 PR 已含），跑一个月人工维护，验证误报率。
2. 再加 `sources/candidates.json` 空队列 + 格式校验。
3. 最后加定时发现工作流，先只接 arXiv + OpenAlex 两个源，
   跑两个月看候选质量，再决定是否扩源。

## 6. 成本表（供所有者核对）

| 项 | 费用 |
|---|---|
| GitHub Actions（公开仓） | 0 |
| arXiv / OpenAlex / HF 公开 API | 0（匿名/礼貌池） |
| 厂商 sitemap / 大学 RSS | 0 |
| 人工审核 | 每月约 1–2 小时（人力，非费用） |
| 合计新增现金支出 | 0 |


## 已实现的第一阶段（2026-12-09）
`python scripts/discover_releases.py --live` 仅访问四个固定上游项目的公开 Releases API，每项目最多一次请求、最多三条候选、单次响应上限4MiB；去重、不保存正文、不下载资产、不写registry、不授予M2。403/429停止后续请求，错误保留。接口依据：https://docs.github.com/en/rest/releases/releases 。`discovery.yml` 只允许人工触发、公有仓库标准 runner，输出到日志，不上传收费存储产物；未开启定时运行，尚未在真实网络运行该新工作流。现有CI仅运行模拟测试。其余资料渠道仍待开发。

## 第二阶段已实现（候审）
新增 scripts/discover_research.py：arXiv 3类检索主题、HF 5个固定发布组织，每次仅一个匿名公开元数据请求，最多8条、2MiB，不下载论文/权重，不跟随重定向，不重试403/429，不读取任何凭证，不写 registry。用户应遵守 arXiv 跨客户端至少3秒间隔与单连接限制；候选工作流只允许手动选择一个渠道且串行执行，未启用定时。arXiv只保留标题、版本化摘要入口、更新时间；HF只保留模型ID、可用 revision 和访问状态，门控只发现元数据，不能绕过授权。已登记URL去重；同一模型不同revision需人工核对，不能自动合并。输出仅候选待审 JSON。已做模拟测试，未真实执行新的远程发现工作流。

接口及政策入口（仅链接）：https://info.arxiv.org/help/api/user-manual.html 、https://info.arxiv.org/help/api/tou.html 、https://huggingface.co/docs/hub/api 、https://huggingface.co/docs/hub/rate-limits 。arXiv的描述性元数据许可不覆盖论文正文。OpenAlex、大学、厂商与标准组织渠道仍待核对接口政策及实际运行验证。
