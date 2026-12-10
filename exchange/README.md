# AI 知识交换与离线交付

独立于网站及 Muse 的五路工作。本模块解决跨 AI、跨会话、离线工具读取同一研究快照的问题。使用 Git 已提交文件，不读取未提交工作区、不访问网络，不需要 API 密钥或后端。知识包明确标为候审，不是发布物；不能自动写入 AI 的长期记忆，也不是 MCP 服务。

## 实际使用
在已获取该候选分支的仓库中运行（Python 3.10+、Git）：

```bash
python scripts/knowledge_exchange.py export --ref HEAD --output /tmp/har-candidate.zip --accept-candidate
python scripts/knowledge_exchange.py verify /tmp/har-candidate.zip
python scripts/knowledge_exchange.py query /tmp/har-candidate.zip --text "KV Cache" --limit 5 --max-chars 12000
python scripts/knowledge_exchange.py lookup /tmp/har-candidate.zip --id HW-NVIDIA-DGX-SPARK
python scripts/knowledge_exchange.py lookup /tmp/har-candidate.zip --id SRC-0028
```

Windows 可用任意不存在的输出路径，例如 `.\har-candidate.zip`；同一提交与同一工具版本的输出确定性一致，不覆盖已有文件。查询结果 JSON 含固定提交、文件路径、章节行号、SHA256 和原文，适合人工复制给 ChatGPT、Muse、Gemini 或本地模型。先核验包，后检索；不把候审内容作为已验证事实。关键词匹配不是语义检索；找不到内容就返回空结果。

## 数据边界
- 精确文件清单见 allowlist.json，清单本身也从指定 Git 提交读取。没有通配符自动扩大范围。仅允许指定公开教材/课程/产业/方案目录和结构化数据路径。新教材须人工审核后更新清单。
- 排除治理内部记录、工作树、日志、附件、密钥、客户文件和任意私有路径。路径限制不是内容脱敏或版权审核；公开分支本身也不能存放敏感资料。导出前仍需检查具体内容。包内第三方来源仍是链接索引，保留原许可，禁止擅自转载。
- 只读导出，不自动上传或部署、不生成公开 Release、不新建私有仓库。不允许用导出工具跨越私有仓库访问权限。
- SHA256 校验可检测文件意外变化，不提供签名或来源身份认证。可信提交号必须从 GitHub 独立确认。验证不解压文件到磁盘。
- 当前基线：候审知识，不宣称全部 M4 或 E5。来源未核验、配置受限、无实测等状态保留。AI 使用时引用具体章节及原始来源，不把 AI 生成文本视为一手证据。

## 后续集成
Muse 完成交付后仅需扩充人工审核清单，重建同一提交的知识包并验收；不要求改变 Muse 教材或数据库结构。公开发布须由项目所有者单独批准，届时应建立经审核的发布清单（本模块不提供自动将候审升为正式的功能）。

结构化 lookup 以统一目录 ID 返回原始观察及关联来源记录（保留原始许可状态），不自动解决互相矛盾的规格或推断实际性能。未知 ID 返回 null。当前接口为离线命令行 JSON，不是 HTTP API。

## 扩展目录兼容

固定候选包新增精确白名单的企业基础设施和非纯文本模型数据，以及对应的公开候审阅读材料。原HW/MDL/SRC记录不变；新INF/MOD记录单独计数。lookup 支持 INF-0001、MOD-0001，保留原始观察、文件哈希及来源。JSONL新增 infrastructure 与 modality 类型，schema v1作向后兼容扩展；消费者需允许新增类别，不将其当GPU或LLM容量记录。记录差异工具同样输出新增/修改/删除记录；旧包不含扩展文件时仍可读取。

本次仅扩充候审包能力，不自动发布，不扩展任意路径，不导出实验私有数据，独立版权及正式发布审批仍待进行。
