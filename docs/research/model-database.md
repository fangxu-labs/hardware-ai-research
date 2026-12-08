# 模型版本数据库（MUSE-004 Task 2b）

状态：M3 候审数据，2026-12-08 核对。数据文件：`data/models.json`（14 条记录）。本文件是指引与覆盖说明，不是数据的第二份副本——数字以 `data/models.json` 为准，本文件只列摘要。

## 全部模型一览

| ID | 模型 | 组织 | 结构 | 总参数 | 激活参数 | 注意力 | 每 token KV（BF16） |
|---|---|---|---|---|---|---|---|
| MDL-0001 | Qwen2.5-7B-Instruct | Qwen | Dense | 7.62B | 7.62B | GQA | 57,344 B |
| MDL-0002 | Qwen2.5-72B-Instruct | Qwen | Dense | 72.71B | 72.71B | GQA | 327,680 B |
| MDL-0003 | Qwen3-32B | Qwen | Dense | 32.76B | 32.76B | GQA | 262,144 B |
| MDL-0004 | Llama-3.1-8B-Instruct | Meta | Dense | 8.03B | 8.03B | GQA | 131,072 B |
| MDL-0005 | Llama-3.3-70B-Instruct | Meta | Dense | 70.55B | 70.55B | GQA | 327,680 B |
| MDL-0006 | DeepSeek-V2 | DeepSeek | MoE | 235.74B | 21.0B | MLA | 69,120 B |
| MDL-0007 | DeepSeek-V3 | DeepSeek | MoE | 684.49B | 37.0B | MLA | 70,272 B |
| MDL-0008 | DeepSeek-R1 | DeepSeek | MoE | 684.49B | 37.0B | MLA | 70,272 B |
| MDL-0009 | Mistral-7B-Instruct-v0.3 | Mistral AI | Dense | 7.25B | 7.25B | GQA | 131,072 B |
| MDL-0010 | Mixtral-8x7B-Instruct-v0.1 | Mistral AI | MoE | 46.70B | 13.0B | GQA | 131,072 B |
| MDL-0011 | Gemma-2-9b-it | Google | Dense | 9.24B | 9.24B | GQA | 344,064 B |
| MDL-0012 | gpt-oss-120b | OpenAI | MoE | 116.83B | 5.1B | GQA | 73,728 B |
| MDL-0013 | OPT-6.7b | Meta | Dense | 6.66B | 6.66B | MHA | 524,288 B |
| MDL-0014 | Falcon-7B-Instruct | TII | Dense | 7.22B | 7.22B | MQA | 8,192 B |

## 覆盖摘要

- 结构：Dense 9 条，MoE 5 条（DeepSeek-V2/V3/R1、Mixtral-8x7B、gpt-oss-120b）。
- 注意力：GQA 9 条，MLA 3 条，MHA 1 条（OPT-6.7b），MQA 1 条（Falcon-7B-Instruct）。四种注意力架构均已覆盖——MHA 与 MQA 各只有 1 条，是本批的薄弱点（见“已知缺口”）。
- 组织：Qwen 3、Meta 3、DeepSeek 3、Mistral AI 2、Google 1、OpenAI 1、TII 1。
- 参数规模：6.66B–684.49B；激活参数 5.1B–72.71B。
- 许可：Apache-2.0 有 6 条；其余为厂商自定义许可（Qwen License、DeepSeek Model License ×2、Llama 3.1/3.3 Community License、Gemma License、OPT License）与 MIT 1 条（DeepSeek-R1）。**全部记录均为 link-only：权重本身不在本仓库许可之下，不转载、不重许可。**

## 如何读一条记录

每个字段的来源见记录内的 `sources` 数组（字段、URL、版本、核对日期 2026-12-08）。关键口径：

- `params_total_b`：Hugging Face API 的 `safetensors.parameters.total` 计数（2 位小数），除非另有说明。DeepSeek-V3/R1 的 684.49B 是 HF 计数，论文称 671B——差异已记入 `notes`。
- `params_active_b`：每 token 实际激活的参数量，只对 MoE 有意义（论文摘要或模型卡）；Dense 与总数相等。
- `head_dim`：`hidden_size / num_attention_heads`，除非 config 明确给出（Qwen3-32B 为 128、gpt-oss-120b 为 64——两者都不等于 hidden/heads）。
- `num_kv_heads`：config 的 `num_key_value_heads`。MLA 模型此值（128）**不是** KV Cache 的驱动量——MLA 的 KV 由潜向量决定（DeepSeek 为 kv_lora_rank 512 + 解耦 RoPE 64 = 576 个元素/token/层），见 `notes`。
- `kv_bytes_per_token_bf16`：由本仓库 `tools/capacity.py` 的 `kv_bytes_per_token` 算出（BF16 宽度，即 2 字节/元素；OPT-6.7b 权重为 FP16，宽度相同）。这是**满上下文、无滑动窗口**的每 token 值：Gemma-2（滑动 4096/全局 8192 交替）与 gpt-oss-120b（滑动 128/全注意力交替）的真实留存 KV 更小，见各条 `notes`。
- `dtype`：存储权重的数据类型。注意 DeepSeek-V3/R1 的 config 称 bfloat16，但实际存储多为 FP8（F8_E4M3）；gpt-oss-120b 为 MXFP4（U8  packed）加少量 BF16。
- `context_tokens`：config 的 `max_position_embeddings`，除非 config 没有该字段（Falcon-7B-Instruct 为 null）或论文另有说明（Llama 3.1/3.3 为论文的 128K）。

## 已知缺口与未决项

1. **MHA 与 MQA 各只有 1 条。** 现代主流模型几乎全是 GQA/MLA；如需加强覆盖，下一批可补 Llama-2-7B（MHA）与 Falcon-40B（MQA）等。
2. **Falcon-7B-Instruct 的 `context_tokens` 为 null。** config 没有 `max_position_embeddings`；模型卡称 2048，但本次未从原始资料复核，故留空。
3. **DeepSeek-V3/R1 的总数口径。** 论文 671B 与 HF 计数 684.49B 相差 13.49B，原因未查明（可能为计数口径差异）；已记录两种数字，未擅自调和。
4. **Gemma-2-9b-it 的总数口径。** 论文表 1 合计 9,242,164,736，HF 计数 9,241,705,984，相差 458,752 参数（约 128 个词表行），原因未查明。
5. **Qwen2.5-72B-Instruct 不是 Apache-2.0。** 其模型卡声明 Qwen License（`license_name: qwen`），与同系列 7B 不同——引用时不得混用。
6. **三条记录的 HF config 无法直接读取。** Llama-3.1-8B、Llama-3.3-70B、Gemma-2-9b-it 的 config.json 返回 401（需授权）；其架构字段分别引自 Meta llama-models 仓库与 Gemma 2 论文表 1，来源已记入各条 `sources`。
7. **DeepSeek-R1 的 37B 激活参数是继承值。** R1 论文摘要未给参数量；依据是 R1 论文称其基于 DeepSeek-V3-Base，激活数沿用 V3 论文的 37B。
8. **本批只含指令微调/聊天模型与一个基座模型（OPT-6.7b）。** 基座模型覆盖不足；下一批可补 Qwen2.5-7B（基座）等。

## 验证方法（摘要）

2026-12-08，对每条记录：拉取 HF `config.json`（401 的走替代原始资料）、HF API 的 `safetensors.parameters` 计数、模型卡/论文摘要核对激活参数与论文链接。KV 数字全部由 `tools/capacity.py` 算出，未手算。完整核对记录见 `evidence-muse004/models-verification.log`。


## 联合收口注记
此页为 Muse 独立观察，不是统一计数入口。DeepSeek-V3 [官方模型卡](https://huggingface.co/deepseek-ai/DeepSeek-V3/blob/main/README.md) 明确主模型671B、完整发布约685B含 MTP。684.49B 精确统计及 R1 对应快照仍待核验；OPT 的文件字节除2仅粗估。统一目录见 [模型目录](../models/index.md)。
