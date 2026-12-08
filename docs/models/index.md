# 模型统一目录（M3 候审）

14 个发布版本名称；3 个配置已冻结，11 个待冻结。三组重叠保留独立观察，不重复计数；Muse 滚动版本不能自动证明与冻结快照相同。

| ID | 模型 | 架构 | 注意力 | 版本核验 | 来源 |
|---|---|---|---|---|---|
| MDL-QWEN2.5-7B-INSTRUCT-D1E200F | Qwen2.5-7B-Instruct | dense | gqa | 配置已冻结 | SRC-0029、SRC-0038、SRC-0085、SRC-0086、SRC-0087 |
| MDL-QWEN2.5-72B-INSTRUCT-F073433 | Qwen2.5-72B-Instruct | dense | gqa | 配置已冻结 | SRC-0036、SRC-0039、SRC-0088、SRC-0089、SRC-0087、SRC-0090 |
| MDL-0003 | Qwen3-32B | dense | gqa | 待冻结 | SRC-0091、SRC-0092、SRC-0093 |
| MDL-0004 | Llama-3.1-8B-Instruct | dense | gqa | 待冻结 | SRC-0094、SRC-0095、SRC-0096 |
| MDL-0005 | Llama-3.3-70B-Instruct | dense | gqa | 待冻结 | SRC-0094、SRC-0097、SRC-0096 |
| MDL-DEEPSEEK-V2-D734100 | DeepSeek-V2 | moe | mla | 配置已冻结 | SRC-0037、SRC-0027、SRC-0098、SRC-0099、SRC-0100 |
| MDL-0007 | DeepSeek-V3 | moe | mla | 待冻结 | SRC-0101、SRC-0102、SRC-0103、SRC-0104、SRC-0126 |
| MDL-0008 | DeepSeek-R1 | moe | mla | 待冻结 | SRC-0105、SRC-0106、SRC-0103 |
| MDL-0009 | Mistral-7B-Instruct-v0.3 | dense | gqa | 待冻结 | SRC-0107、SRC-0108、SRC-0109 |
| MDL-0010 | Mixtral-8x7B-Instruct-v0.1 | moe | gqa | 待冻结 | SRC-0110、SRC-0111、SRC-0112 |
| MDL-0011 | Gemma-2-9b-it | dense | gqa | 待冻结 | SRC-0113、SRC-0114 |
| MDL-0012 | gpt-oss-120b | moe | gqa | 待冻结 | SRC-0115、SRC-0116、SRC-0117 |
| MDL-0013 | OPT-6.7b | dense | mha | 待冻结 | SRC-0118、SRC-0119、SRC-0120、SRC-0121 |
| MDL-0014 | Falcon-7B-Instruct | dense | mqa | 待冻结 | SRC-0122、SRC-0123、SRC-0124 |

DeepSeek-V3 官方主模型671B，完整发布约685B含MTP；684.49B仍为待核验统计值，不替代主模型参数。OPT 文件大小除2不是精确参数计数。混合滑窗 KV 全上下文估算并非实际缓存。[Muse 原始观察](../research/model-database.md)。
