# Zensical 迁移评估报告（MUSE-002，独立分支实测）

- 评估分支：`muse-002/zensical-eval`（基线 `d6992948`，即 PR #2 头提交）
- 评估日期：2026-12-08；Zensical 0.1.5（`pip install zensical` 当日最新）
- 对照基线：mkdocs-material 9.8.2 + mkdocs 1.6.1，`mkdocs build --strict`
- 结论：**可以迁移，但不建议立即切换。** Zensical 能用现有
  `mkdocs.yml` 零改动构建出 URL 与导航完全相同的站点，且数学
  源码识别优于 Material；但 Zensical 仍是 0.1.x 早期版本，搜索
  交互未在真实浏览器里逐键验证，Pages 发布流程未实际跑通。
  建议：先冻结 Material 9.8.2（ADR-0002 方向），待 V0.1.0 内容
  门槛通过后再切；切换本身是一次可回滚的操作。

## 1. 实测方法

在独立 worktree（与 muse-002 工作分支隔离）中，先后运行：

1. `mkdocs build --strict`（对照基线）
2. `zensical build`（`mkdocs.yml` **零改动**）
3. `zensical build -s`（严格模式）
4. 回滚：`mkdocs build --strict`（验证回滚）

每次构建后统计 HTML 页数、核对 URL 集合、检查导航、页脚版权、
搜索索引内容、数学公式处理、sitemap。未做：真实 GitHub Pages
发布（须所有者批准）、真实浏览器逐键搜索、移动端与无障碍逐项
核查——下文明确标出未验证项，不冒充已验证。

## 2. 实测结果

| 维度 | MkDocs Material 9.8.2 | Zensical 0.1.5 | 结论 |
|---|---|---|---|
| 构建（零改动配置） | 通过，0.54 秒 | 通过，0.48 秒（严格模式 0.22 秒，exit 0） | 通过 |
| HTML 页数 | 11 | 11 | 相同 |
| 页面 URL 集合 | 11 个 | 11 个，逐项相同 | 相同 |
| 导航（9 项） | 9/9 出现在首页 | 9/9 出现在首页 | 相同 |
| `lang="zh"`、标题、页脚 CC BY-SA | 有 | 有 | 相同 |
| 搜索索引 | `search/search_index.json`，48 条，中文在正文内 | `search.json`，48 条，中文短语完整保留 | 条数相同；索引格式不同（见 §3） |
| 数学公式（`$$…$$`） | 6 处 `$$` 原样输出，无 arithmatex | 0 处 `$$` 残留，转为 arithmatex（`\[…\]` / `\(…\)`） | Zensical 结构上更优（见 §3） |
| sitemap | 10 条 URL + `.gz` | 10 条 URL，无 `.gz` | URL 相同；缺 gzip 变体（小） |
| 产物大小 | 2.8 MB | 828 KB | Zensical 更小（无多语言 lunr 包） |
| 回滚 | — | 改回 `mkdocs build --strict`，11 页，worktree 干净 | 回滚可行，零配置改动 |

## 3. 需要诚实说明的三点

**搜索：索引内容对等，交互未逐键验证。** 两个索引都是 48 条，
中文都在正文里。差别在存储形态：Material 的 lunr 索引经中文
分词后不保留“知识体系”这样的完整短语字符串，Zensical 的
`search.json` 保留完整正文。短语是否保留不等于搜索是否好用——
lunr 中文分词（tinyseg）本来就是按切分后的 token 匹配的。
本评估没有在真实浏览器里逐键敲搜索词，因此**不下“Zensical
搜索更好/更差”的结论**，只记录索引对等。切换前应在发布后
人工敲 5–10 个中文词验证。

**数学公式：Zensical 识别了公式，但两边都没排版出来。**
Zensical 把 `$$W = P \times b \times (1+m)$$` 转成了
arithmatex 结构，Material 留了 6 处字面 `$$`。但两边的产物
里都没有 MathJax/KaTeX 库（bundle 中无相关字符串），所以在
浏览器里，Zensical 的公式目前显示的是 LaTeX 源码形态，不是
排版后的数学式。迁移收益是真实的（公式进入了正确的结构，
接 MathJax 即可排版），但**不要向读者宣称“Zensical 已解决
数学公式显示”**。若要排版，需另加 MathJax 配置，两边都一样。

**Pages：配置兼容，发布未验证。** Zensical 产物目录仍是
`site/`，`actions/configure-pages` 与 `upload-pages-artifact`
步骤无需改动；只需把工作流里的 `pip install -r requirements.txt
jsonschema` + `mkdocs build --strict` 换成 `pip install zensical==0.1.5`
+ `zensical build -s`。但这只是纸面兼容——Pages 发布本身
未跑（须所有者批准），首次发布后仍须按 site-operations 检查
首页、导航、搜索与链接。

## 4. 风险与建议

- **版本风险（最大）：** Zensical 0.1.5 是 0.x 早期版本，API
  与行为仍在变；Material 9.8.2 虽 EOL 但行为已知。建议冻结
  Material 至 EOL（2027-05-05）前完成内容门槛，切换时锁定
  `zensical==0.1.5` 并逐版本复评，不要用浮动版本。
- **回滚成本低：** `mkdocs.yml` 零改动，切换与回滚都是“换一
  条构建命令 + 换依赖”，无内容迁移。回滚已实测通过。
- **ADR 建议：** 将本报告作为 ADR-0002 的评估附件；正式切换
  须另立 PR（改工作流 + 固定版本 + 发布后验证），不得与内容
  PR 混在一起；切换后第一件事是补 MathJax 配置与真实浏览器
  搜索验证。

## 5. 原始记录

构建日志（工作区 `evidence-muse002/`）：`zensical-baseline.log`、
`zensical-build.log`、`zensical-compare.log`。评估分支
`muse-002/zensical-eval` 在评估结束时工作区干净、无提交改动。
