# 模型版本数据库（MUSE-005 Task 2）

状态：M3 候审数据，2026-12-08 核对；2026-12-09 T1 复核：KV 28/28 重算一致，DeepSeek 系 index 成因确定，Kimi 2 倍前提不成立，GLM-4.5 反向异常确认，新增 MDL-0031。数据文件：`data/models.json`（31 条记录：原 14 条 + MUSE-005 新增 16 条 + MUSE-006-T1 新增 1 条 MDL-0031）。本文件是指引与覆盖说明，不是数据的第二份副本——数字以 `data/models.json` 为准，本文件只列摘要。

## 全部模型一览

| ID | 模型 | 组织 | 结构 | 总参数 | 激活参数 | 注意力 | 每 token KV（BF16） | 冻结 |
|---|---|---|---|---|---|---|---|---|
| MDL-0001 | Qwen2.5-7B-Instruct | Qwen | Dense | 7.62B | 7.62B | GQA | 57,344 B | — |
| MDL-0002 | Qwen2.5-72B-Instruct | Qwen | Dense | 72.71B | 72.71B | GQA | 327,680 B | — |
| MDL-0003 | Qwen3-32B | Qwen | Dense | 32.76B | 32.76B | GQA | 262,144 B | 是 |
| MDL-0004 | Llama-3.1-8B-Instruct | Meta | Dense | 8.03B | 8.03B | GQA | 131,072 B | 是 |
| MDL-0005 | Llama-3.3-70B-Instruct | Meta | Dense | 70.55B | 70.55B | GQA | 327,680 B | 是 |
| MDL-0006 | DeepSeek-V2 | DeepSeek | MoE | 235.74B | 21.0B | MLA | 69,120 B | — |
| MDL-0007 | DeepSeek-V3 | DeepSeek | MoE | 684.49B | 37.0B | MLA | 70,272 B | 是 |
| MDL-0008 | DeepSeek-R1 | DeepSeek | MoE | 684.49B | 37.0B | MLA | 70,272 B | 是 |
| MDL-0009 | Mistral-7B-Instruct-v0.3 | Mistral AI | Dense | 7.25B | 7.25B | GQA | 131,072 B | 是 |
| MDL-0010 | Mixtral-8x7B-Instruct-v0.1 | Mistral AI | MoE | 46.7B | 13.0B | GQA | 131,072 B | 是 |
| MDL-0011 | Gemma-2-9b-it | Google | Dense | 9.24B | 9.24B | GQA | 344,064 B | 是 |
| MDL-0012 | gpt-oss-120b | OpenAI | MoE | 116.83B | 5.1B | GQA | 73,728 B | 是 |
| MDL-0013 | OPT-6.7b | Meta | Dense | 6.66B | 6.66B | MHA | 524,288 B | 是 |
| MDL-0014 | Falcon-7B-Instruct | TII | Dense | 7.22B | 7.22B | MQA | 8,192 B | 是 |
| MDL-0015 | Qwen3-8B | Qwen | Dense | 8.19B | 8.19B | GQA | 147,456 B | — |
| MDL-0016 | Qwen2.5-Coder-32B-Instruct | Qwen | Dense | 32.76B | 32.76B | GQA | 262,144 B | — |
| MDL-0017 | Qwen2.5-VL-72B-Instruct | Qwen | Dense | 73.41B | 73.41B | GQA | 327,680 B | — |
| MDL-0018 | Llama-3.2-1B-Instruct | Meta | Dense | 1.24B | 1.24B | GQA | 32,768 B | — |
| MDL-0019 | Llama-3.2-3B-Instruct | Meta | Dense | 3.21B | 3.21B | GQA | 114,688 B | — |
| MDL-0020 | Llama-3.2-11B-Vision-Instruct | Meta | Dense | 10.67B | 10.67B | GQA | 131,072 B | — |
| MDL-0021 | Llama-4-Scout-17B-16E-Instruct | Meta | MoE | 108.64B | 17.0B | — | — | — |
| MDL-0022 | Llama-4-Maverick-17B-128E-Instruct | Meta | MoE | 401.58B | 17.0B | — | — | — |
| MDL-0023 | DeepSeek-V3.1 | DeepSeek | MoE | 684.49B | 37.0B | MLA | 70,272 B | — |
| MDL-0024 | DeepSeek-V3.2 | DeepSeek | MoE | 685.36B | 37.0B | MLA | 70,272 B | — |
| MDL-0025 | Kimi-K2-Instruct | Moonshot AI | MoE | 1026.41B | 32.0B | MLA | 70,272 B | — |
| MDL-0026 | GLM-4.5 | Zhipu AI | MoE | 358.34B | 32.0B | GQA | 376,832 B | — |
| MDL-0027 | Mistral-Large-Instruct-2407 | Mistral AI | Dense | 122.61B | 122.61B | — | — | — |
| MDL-0028 | Mixtral-8x22B-Instruct-v0.1 | Mistral AI | MoE | 140.63B | 39.0B | GQA | 229,376 B | — |
| MDL-0029 | Gemma-3-27b-it | Google | Dense | 27.43B | 27.43B | GQA | 507,904 B | — |
| MDL-0030 | Phi-4 | Microsoft | Dense | 14.66B | 14.66B | GQA | 204,800 B | — |
| MDL-0031 | Qwen3-235B-A22B-Instruct-2507 | Qwen | MoE | — | 22.0B | GQA | 192,512 B | — |

## 覆盖摘要

- 结构：Dense 18 条，MoE 13 条（DeepSeek-V2/V3/R1/V3.1/V3.2、Mixtral-8x7B/8x22B、gpt-oss-120b、Llama-4-Scout/Maverick、Kimi-K2、GLM-4.5、Qwen3-235B-A22B-Instruct-2507）。
- 注意力：GQA 20 条，MLA 6 条，MHA 1 条（OPT-6.7b），MQA 1 条（Falcon-7B-Instruct），未确认 3 条（Llama-4-Scout/Maverick、Mistral-Large-Instruct-2407，config 门控 401）。
- 组织：Meta 8、Qwen 7、DeepSeek 5、Mistral AI 4、Google 2、OpenAI 1、TII 1、Moonshot AI 1、Zhipu AI 1、Microsoft 1。
- 参数规模：总参数 1.24B–1026.41B；激活参数 1.24B–122.61B。
- 类别覆盖：代码模型（Qwen2.5-Coder-32B）、推理模型（DeepSeek-R1、DeepSeek-V3.2）、多模态（Qwen2.5-VL-72B、Llama-3.2-11B-Vision、Gemma-3-27b-it）、端侧模型（Llama-3.2-1B/3B、Phi-4）。
- 许可：Apache-2.0 有 11 条；其余为厂商自定义许可（Qwen License、DeepSeek Model License、Llama 3.1/3.2/3.3/4 Community License、Gemma License、OPT License、Mistral Research License、Modified MIT License）与 MIT 6 条。**全部记录均为 link-only：权重本身不在本仓库许可之下，不转载、不重许可。**

## 冻结状态（MUSE-005 Task 2B）

11 条已冻结（表中有“是”标记）：MDL-0003、MDL-0004、MDL-0005、MDL-0007、MDL-0008、MDL-0009、MDL-0010、MDL-0011、MDL-0012、MDL-0013、MDL-0014。每条补充了配置提交（HF revision/main 的 40 位小写十六进制 oid，完整值见记录内 `sources` 的 `config_commit` 条目；Llama×2 与 Gemma-2 因 401 改用替代版本依据，见下）与检查点字节数（index `metadata.total_size` 与分片字节求和，双记），并在 `notes` 中区分了四类数字：主模型参数、激活参数（MoE）、辅助模块参数（embedding、MoE 路由器/共享专家）、检查点统计与实际文件字节数。冻结时除 `sources` 与 `notes` 外其余 21 个字段逐值未动（已逐条比对）。

冻结 config commit（前 12 位，完整值见各记录）：Qwen3-32B `9216db5781bf`、Llama-3.1-8B `0e9e39f249a1`、Llama-3.3-70B `6f6073b42301`、DeepSeek-V3 `e815299b0bcb`、DeepSeek-R1 `56d4cbbb4d29`、Mistral-7B-v0.3 `c170c708c41d`、Mixtral-8x7B `602298b38fe3`、Gemma-2-9b-it `11c9b309abf7`、gpt-oss-120b `b5c939de8f75`、OPT-6.7b `a45aa65bbeb7`、Falcon-7B `8782b5c5d8c9`。

## 如何读一条记录

每个字段的来源见记录内的 `sources` 数组（字段、URL、版本、核对日期 2026-12-08）。关键口径：

- `params_total_b`：Hugging Face API 的 `safetensors.parameters` 计数（2 位小数），除非另有说明。HF API 的 `total` 字段在部分新仓库上返回 null，此时取分 dtype 计数的和（Kimi-K2、GLM-4.5、DeepSeek-V3.1/V3.2 均如此，算式见各条 `notes`）。DeepSeek-V3/R1/V3.1 的 684.49B 是 HF 计数，论文称 671B——差异已记入 `notes`。
- `params_active_b`：每 token 实际激活的参数量，只对 MoE 有意义（论文摘要或模型卡）；Dense 与总数相等。DeepSeek-V3.2 的 37.0B 是谱系推导值（MoE 配置与 V3.1 完全相同，论文称除 DSA 外架构不变），已在记录中明确标注推导依据。
- `head_dim`：`hidden_size / num_attention_heads`，除非 config 明确给出（Qwen3-32B 为 128、gpt-oss-120b 为 64、Gemma-3-27b-it 为 128——三者都不等于 hidden/heads）。
- `num_kv_heads`：config 的 `num_key_value_heads`。MLA 模型此值（DeepSeek 系 128、Kimi-K2 64）**不是** KV Cache 的驱动量——MLA 的 KV 由潜向量决定（DeepSeek/Kimi 为 kv_lora_rank 512 + 解耦 RoPE 64 = 576 个元素/token/层），见 `notes`。
- `kv_bytes_per_token_bf16`：由本仓库 `tools/capacity.py` 的 `kv_bytes_per_token` 算出（BF16 宽度，即 2 字节/元素；OPT-6.7b 权重为 FP16，宽度相同）。2026-12-09 T1 复核：全部 28 条非空值逐条重算，28/28 一致（新增 MDL-0031 的 192,512 B 已验算）。这是**满上下文、无滑动窗口**的每 token 值：Gemma-2（滑动 4096/全局 8192 交替）、Gemma-3（滑动 1024，5:1 交错）与 gpt-oss-120b（滑动 128/全注意力交替）的真实留存 KV 更小，见各条 `notes`。Llama-4 两款与 Mistral-Large 的 KV 为 null（config 未核实）。
- `dtype`：存储权重的数据类型。注意 DeepSeek-V3/R1/V3.1/V3.2 与 Kimi-K2 的 config 称 bfloat16，但实际存储多为 FP8（F8_E4M3）；gpt-oss-120b 为 MXFP4（U8 packed）加少量 BF16；GLM-4.5 为 BF16。
- `context_tokens`：config 的 `max_position_embeddings`，除非 config 没有该字段（Falcon-7B-Instruct 为 null）或论文另有说明（Llama 3.1/3.3 为论文的 128K）。Llama-4-Scout/Maverick 的 10,485,760 / 1,048,576 是按项目既有惯例（128K = 131072）对模型卡 "10M"/"1M" 的换算假设，已在记录中明确标注，config 未验证。Qwen2.5-VL-72B 的 128000 取 config 值，README 称按 32768 设定、超长用 YaRN 外推，两种说法均已记录。
- 检查点字节数：`model.safetensors.index.json` 的 `metadata.total_size` 与分片文件字节求和**两者都记，不调和**。系统性现象：index 值常恰等于参数数×2 字节（BF16 载荷），而实际文件字节 = 该值 + 分片头开销（BF16 模型，差值 23,456–225,128 B）；FP8 模型 DeepSeek 系的 index 值约为实际文件字节的 2 倍，成因已确定（index 按 BF16 宽度计入 FP8 参数，见各条 `notes`）；Kimi-K2 不存在 2 倍异常（index/分片和 = 0.999983，2026-12-09 复核更正）；GLM-4.5 的 index 值恰等于参数数本身（358,337,791,296），反向异常已确认，属错填。分片字节求和是实际文件字节数的权威值。HF API 的 siblings 字段不含 size，分片大小均取自同一 HF API 的 tree 端点。

## 已知缺口与未决项

1. **MHA 与 MQA 各只有 1 条。** 现代主流模型几乎全是 GQA/MLA；如需加强覆盖，下一批可补 Llama-2-7B（MHA）与 Falcon-40B（MQA）等。
2. **Falcon-7B-Instruct 的 `context_tokens` 为 null。** config 没有 `max_position_embeddings`；模型卡称 2048，但本次未从原始资料复核，故留空。
3. **DeepSeek-V3/R1/V3.1 的总数口径。** 论文 671B 与 HF 计数 684.49B 相差 13.49B，原因未查明（可能为计数口径差异）；已记录两种数字，未擅自调和。
4. **Gemma-2-9b-it 的总数口径。** 论文表 1 合计 9,242,164,736，HF 计数 9,241,705,984，相差 458,752 参数（约 128 个词表行），原因未查明。Gemma-3-27b-it 同样存在论文表 1 合计 27,433M 与 HF 计数 27,432,406,640 相差 593,360 参数。
5. **Qwen2.5-72B-Instruct 不是 Apache-2.0。** 其模型卡声明 Qwen License（`license_name: qwen`），与同系列 7B 不同——引用时不得混用。
6. **Llama-4-Scout/Maverick 的架构字段为空。** layers、hidden、heads、kv-heads、head_dim、attention、KV 均为 null：Meta llama-models 仓库中 Llama 4 的 `arch_args={}` 为空，无 Meta 论文，HF config 401 门控。身份、参数、上下文、license 已由官方模型卡 + HF API 核实；补齐需有授权的 HF config 拉取。
7. **Mistral-Large-Instruct-2407 的架构字段为空。** 同上，config/index 401 门控；身份、参数（HF 计数 122.61B，官方称 123B）、上下文、license 已核实。另发现该仓库以两种布局重复存放权重（51 个 consolidated-* + 51 个 model-*，合计 490,440,459,448 B）。
8. **Qwen3-235B-A22B-Instruct 未收录；已改用公开替代 2507 入库（MDL-0031，2026-12-09）。** 原仓库 gated，config/API/revision/index 均 401/429 未取回。替代仓库 `Qwen/Qwen3-235B-A22B-Instruct-2507`：94 层、4096、64/4 头、128 专家、每 token 8 专家、262144 上下文、Apache-2.0（Qwen3 技术报告称全部 Qwen3 模型均以 Apache 2.0 公开）；config 值经搜索索引缓存的 config_1m.json 全文与 FP8/1M 模型卡三方交叉印证；params_total_b 与 revision 仍留 null（HF 429 未取回），模型卡本身未直接复核。
9. **DeepSeek-V3.2 的激活参数 37.0B 为谱系推导值**（见上文“如何读一条记录”），非 V3.2 论文直接陈述。
10. **OPT-6.7b 无 safetensors 文件。** 权重为 2 个 .bin 文件，共 13,317,111,142 B；无 index 文件。Falcon-7B-Instruct 并非单文件模型（确有 index 与 2 个分片）。
11. **Llama-3.2-11B-Vision 的视觉编码器参数数无法核实**（仓库无编码器维度、模型卡无数字、HF params.json gated），记录中未写该数字；卡片 "11B (10.6)" 与 HF 计数 10.67B 的出入已并列记录。
12. **检查点 index `metadata.total_size` 不可直接当作文件字节数**（见上文口径说明）；分片求和为准。


MDL-0031补证：2026-12-10 已核对固定配置与LICENSE（SRC-0375、SRC-0376），默认262144上下文、94层64/4头、128维、128专家/8激活；实际总张量参数与文件字节数仍未知，不以名义235B冒充计数。

## Meta模型版本补证（2026-12-10）

- MDL-0018：`9213176726f574b556790deb65791e0c5aa438b6`（SRC-0190，公开API实际复核）。
- MDL-0019：`0cb88a4f764b7a12671c53f0838cd831a0843b95`（SRC-0194，公开API实际复核）。
- MDL-0020：`9eb2daaa8597bf192a8b0e73f848f3a102794df5`（SRC-0197，公开API实际复核）。
- MDL-0022：`73d14711bcc77c16df3470856949c3764056b617`（SRC-0206，公开API实际复核）。

四条均为门控模型，revision定位不代表取得配置、权重或固定许可。Scout（MDL-0021）公开API本轮未能读取，历史登记的提交号保留在原证据，不填充本轮统一索引。已有模型卡许可标签为滚动观察，不升级为固定许可证据。

## 2026-12-14 模型族扩展

MDL-0032/33/34分别为Qwen3-4B、Qwen3-14B、Qwen2.5-1.5B-Instruct，滚动配置可见（满上下文BF16 KV每Token分别147456、163840、28672字节），完整revision与实际参数计数未取得，不从名称猜测。MDL-0035 GPT-2身份的公开API给出revision与137022720 safetensors计数，固定配置未取得，KV留空。专用任务目录补入BERT、BGE-M3、MiniLM、CLIP、FLAN-T5、RoBERTa，按任务单独评估。详见[统一目录](../models/index.md)与[专用任务模型](../models/modalities.md)。未确认组件和商用许可。

### 2026-12-14 固定版本补证

Qwen3-4B与14B直接读取固定config，主要字段与前次滚动观察一致；Qwen2.5-1.5B通过发布者提交历史定位完整版本，固定配置仍不可读。新增SRC-0434–0437，44/45模型身份定位完整revision（包含历史固定版本，不称最新）。Scout仍门控，配置及完整revision未取回；三款Qwen固定许可文件未取得，组件许可另审。
