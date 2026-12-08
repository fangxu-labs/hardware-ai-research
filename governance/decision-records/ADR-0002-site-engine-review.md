# ADR-0002（候审）站点生成器生命周期

2026-12-08，Muse F-11 指出 Material for MkDocs EOL。ChatGPT 已核验维护方 [公告](https://squidfunk.github.io/mkdocs-material/blog/2026/02/18/mkdocs-2.0/) 及 [迁移方向](https://squidfunk.github.io/mkdocs-material/blog/2025/11/05/zensical/)：关键维护截至 2027-05-05。

建议：保留现有已通过构建的 MkDocs 作为短期基线，不增加服务器；在独立分支评估 Zensical，比较中文搜索、URL 路径、导航、构建、Pages、可访问性及回滚；通过测试后、EOL 前切换。不得宣称迁移已完成。待项目所有者审批。
