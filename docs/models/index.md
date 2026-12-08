# 模型版本档案（M3 候审）

模型配置以冻结 revision 为准。模型卡的许可标签不是完整法律审核；未知字段保留 null。上下文位置配置值不保证实际引擎上下文能力。

| 模型 | 结构 | 注意力 | 层数 | 查询头 | KV 头（配置） | BF16 理想 KV 字节/token |
|---|---|---|---:|---:|---:|---:|
| Qwen2.5-7B-Instruct | dense | gqa | 28 | 28 | 4 | 57344 |
| Qwen2.5-72B-Instruct | dense | gqa | 80 | 64 | 8 | 327680 |
| DeepSeek-V2 | moe | mla | 60 | 128 | 128 | 69120 |

- Qwen2.5-7B-Instruct：配置启用 YaRN factor 4；原始上下文 32768 与配置位置上限 131072 分开，不承诺引擎可达。总参数待独立核对，不能由模型文件大小反推。 配置/来源：[SRC-0029](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/d1e200fcf95ef0d4326873ddf63e5562d5f1fdbb/config.json)、[SRC-0038](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)。
- Qwen2.5-72B-Instruct：许可证非 Apache-2.0；模型卡标签与具体冻结版本许可义务需分别核验。 配置/来源：[SRC-0036](https://huggingface.co/Qwen/Qwen2.5-72B-Instruct/blob/f073433cb484002b27d7a84e8bce1c7435e14a1c/config.json)、[SRC-0039](https://huggingface.co/Qwen/Qwen2.5-72B-Instruct)。
- DeepSeek-V2：236B/21B 为论文报告近似值；配置 KV 头字段不用于 GQA 公式。论文公布 128K 上下文与配置位置上限不等同；缓存压缩实现需确认。 配置/来源：[SRC-0037](https://huggingface.co/deepseek-ai/DeepSeek-V2/blob/d7341000df4bf20ca2b0935b29c929305e7ece6e/config.json)、[SRC-0027](https://arxiv.org/abs/2405.04434v5)。

GQA 公式：2×层数×KV头×头维×每元素字节；MLA 情景：层数×(压缩潜向量+RoPE键维)×每元素字节，要求运行时确实以压缩形式保存。数字不包含分页、元数据、额外缓存，不是实测。结构化数据：data/models/catalog.json。
