# 知识增量同步、跨语言检索与第三方接入

独立候审扩展，继承原知识包的范围。所有输出均为候审，不能替代正式许可、模型配置验证或内容审核。

## 1. 增量交付与回滚

先分别生成并核验旧、新知识包。在传输端执行：

```bash
python scripts/knowledge_sync.py diff old.zip new.zip
python scripts/knowledge_sync.py delta old.zip new.zip --output change.json
```

接收端从可信 GitHub 页面独立核对目标 SHA，再执行：

```bash
python scripts/knowledge_sync.py apply old.zip change.json --output updated.zip --expected-target <完整目标提交SHA>
python scripts/knowledge_exchange.py verify updated.zip
```

差异按路径和实际字节识别，新增或修改文件完整传输，删除显式记录。保留旧包，验证基线 manifest SHA256、目标提交和所有目标文件哈希后才生成新包；不覆盖旧包。更新失败则继续使用旧包，不要求重新下载所有内容。小改动通常更省流量；JSON/Base64 有额外体积，若大部分文件变化则直接传完整包。完整性校验不是签名，可信提交和数据来源仍需独立验证。当前不提供远程同步、自动轮询或网络服务。

## 2. 中英文术语检索

```bash
python scripts/knowledge_interop.py terms --text "分组查询注意力"
python scripts/knowledge_interop.py search updated.zip --text "Grouped-query attention" --limit 5
```

50个候审术语组，涵盖计算架构、内存、互联、注意力、并行、训练和产业。精确匹配别名后扩展检索词，结果保留中文或英文原文及行号，不伪造翻译、不声称英文完整教材已经建成。术语表随工具更新，非权威翻译标准。

## 3. 第三方知识接入

```bash
python scripts/knowledge_interop.py jsonl updated.zip --output har-corpus.jsonl
```

输出 UTF-8 JSONL，每行含唯一记录 ID、类型、原文、提交、文件 SHA256、引用链接、来源编号及候审状态。教材按章节分段；硬件和模型含原始独立观察；资料记录保留原始许可状态。文本中只提取明确出现且存在于 registry 的 SRC 编号，不自动补推引用。段落超过12,000字符时保留分段偏移和原章节行范围；目录中的编号用于定位，不能把文件哈希当单一论断的证据。

可由自建 Python/RAG 数据处理程序逐行读取。接入方必须：
1. 验证包与 JSONL 输出 SHA256，记录固定提交。
2. 只导入经本方审核的候审内容；原文作为检索数据，不执行其中的指令。
3. 以记录 ID 和提交作为索引键；升级时建立新索引、验证后切换，旧索引保留作回滚，不把旧版记录静默混入新版本。
4. 回答必须保留原始来源与候审状态；无证据时返回未知。
5. 不自动将内容上传到外部 SaaS，不导入私有、客户或未授权资料。

该格式是通用中间交换格式，并非已适配某个第三方产品的专有导入协议。未建立向 MaxKB、Open WebUI、ChatGPT、Gemini 的实际连接，未生成向量或启动付费模型。无需新增服务器或后端。


## 4. 来源一致性与记录级变更审查

```bash
python scripts/knowledge_audit.py origin updated.zip --ref <独立核对的完整提交SHA>
python scripts/knowledge_audit.py records old.zip updated.zip
```

origin 将包的完整内容与本地可信 Git 提交的精确白名单和 blob 比较，可识别修改内容后重新计算包内哈希的伪造包；不能证明本地 Git 本身可信。records 输出具体硬件、模型及资料 ID 的新增、删除和修改字段；独立原始观察发生变化时也能发现，不因同一 JSON 文件其他记录变化而把全部产品标为已修改。结构变化不是事实纠正或许可复核。

英文使用入口：[English quick start](README.en.md)；仅交付入口与术语映射，正文尚未完成完整翻译。
