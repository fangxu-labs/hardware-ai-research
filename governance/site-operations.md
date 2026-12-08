# 学习网站运行说明

站点使用 MkDocs Material，源文件 docs/。常规提交运行数据结构校验及严格构建，不触发正式网站发布。Pages 发布工作流只允许手动触发，限 main；先经所有者批准，检查适用发布门禁，再在仓库 Settings → Pages → Build and deployment → Source 选择 GitHub Actions。进入 Actions → Publish approved learning site → Run workflow。发布后检查首页、导航、搜索及链接，记录实际运行结果。若 GitHub 组织策略或连接权限限制 Actions，记录阻塞，不购买额度或绕开授权。

本地临时构建（可选，并非部署知识库）：python -m pip install -r requirements.txt jsonschema；python scripts/check_registry.py；mkdocs build --strict。

本轮未配置外部定时采集、付费 API 或生产设备访问。外链批量有效性检查尚待开发，禁止将格式校验视为全部证据核验。
