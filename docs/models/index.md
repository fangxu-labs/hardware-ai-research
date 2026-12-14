# 模型统一目录（M3 候审）

31个发布名称，30个已定位 revision；取得提交号不代表读取对应配置。版本证据保留分级，未知不填充。主模型参数、张量计数、文件字节必须分开。

| ID | 模型 | 架构 | 注意力 | 配置证据状态 | 来源 |
|---|---|---|---|---|---|
| MDL-QWEN2.5-7B-INSTRUCT-D1E200F | Qwen2.5-7B-Instruct | dense | gqa | frozen-config-recorded | SRC-0029、SRC-0038、SRC-0085、SRC-0086、SRC-0087 |
| MDL-QWEN2.5-72B-INSTRUCT-F073433 | Qwen2.5-72B-Instruct | dense | gqa | frozen-config-recorded | SRC-0036、SRC-0039、SRC-0088、SRC-0089、SRC-0087、SRC-0090 |
| MDL-0003 | Qwen3-32B | dense | gqa | reported-config-observation | SRC-0091、SRC-0092、SRC-0093、SRC-0256、SRC-0255、SRC-0257 |
| MDL-0004 | Llama-3.1-8B-Instruct | dense | gqa | restricted-config | SRC-0094、SRC-0095、SRC-0096、SRC-0258、SRC-0260、SRC-0259 |
| MDL-0005 | Llama-3.3-70B-Instruct | dense | gqa | restricted-config | SRC-0094、SRC-0097、SRC-0096、SRC-0261、SRC-0263、SRC-0262 |
| MDL-DEEPSEEK-V2-D734100 | DeepSeek-V2 | moe | mla | frozen-config-recorded | SRC-0037、SRC-0027、SRC-0098、SRC-0099、SRC-0100 |
| MDL-0007 | DeepSeek-V3 | moe | mla | reported-config-observation | SRC-0101、SRC-0102、SRC-0103、SRC-0104、SRC-0126、SRC-0264、SRC-0266、SRC-0265 |
| MDL-0008 | DeepSeek-R1 | moe | mla | reported-config-observation | SRC-0105、SRC-0106、SRC-0103、SRC-0267、SRC-0269、SRC-0268 |
| MDL-0009 | Mistral-7B-Instruct-v0.3 | dense | gqa | reported-config-observation | SRC-0107、SRC-0108、SRC-0109、SRC-0270、SRC-0272、SRC-0271 |
| MDL-0010 | Mixtral-8x7B-Instruct-v0.1 | moe | gqa | reported-config-observation | SRC-0110、SRC-0111、SRC-0112、SRC-0273、SRC-0275、SRC-0274 |
| MDL-0011 | Gemma-2-9b-it | dense | gqa | restricted-config | SRC-0113、SRC-0114、SRC-0276、SRC-0278、SRC-0277 |
| MDL-0012 | gpt-oss-120b | moe | gqa | reported-config-observation | SRC-0115、SRC-0116、SRC-0117、SRC-0279、SRC-0281、SRC-0280 |
| MDL-0013 | OPT-6.7b | dense | mha | reported-config-observation | SRC-0118、SRC-0119、SRC-0120、SRC-0121、SRC-0282、SRC-0284、SRC-0283 |
| MDL-0014 | Falcon-7B-Instruct | dense | mqa | reported-config-observation | SRC-0122、SRC-0123、SRC-0124、SRC-0285、SRC-0287、SRC-0286 |
| MDL-0015 | Qwen3-8B | dense | gqa | reported-config-observation | SRC-0179、SRC-0176、SRC-0178、SRC-0177、SRC-0093 |
| MDL-0016 | Qwen2.5-Coder-32B-Instruct | dense | gqa | reported-config-observation | SRC-0184、SRC-0181、SRC-0183、SRC-0182、SRC-0180 |
| MDL-0017 | Qwen2.5-VL-72B-Instruct | dense | gqa | reported-config-observation | SRC-0189、SRC-0186、SRC-0188、SRC-0187、SRC-0185 |
| MDL-0018 | Llama-3.2-1B-Instruct | dense | gqa | restricted-config | SRC-0094、SRC-0192、SRC-0190、SRC-0193、SRC-0191 |
| MDL-0019 | Llama-3.2-3B-Instruct | dense | gqa | restricted-config | SRC-0094、SRC-0196、SRC-0194、SRC-0193、SRC-0195 |
| MDL-0020 | Llama-3.2-11B-Vision-Instruct | dense | gqa | restricted-config | SRC-0094、SRC-0199、SRC-0197、SRC-0200、SRC-0198 |
| MDL-0021 | Llama-4-Scout-17B-16E-Instruct | moe | 未知 | revision-pending | SRC-0203、SRC-0204、SRC-0201、SRC-0205、SRC-0202 |
| MDL-0022 | Llama-4-Maverick-17B-128E-Instruct | moe | 未知 | restricted-config | SRC-0208、SRC-0204、SRC-0206、SRC-0205、SRC-0207 |
| MDL-0023 | DeepSeek-V3.1 | moe | mla | reported-config-observation | SRC-0213、SRC-0210、SRC-0209、SRC-0212、SRC-0214、SRC-0211、SRC-0103 |
| MDL-0024 | DeepSeek-V3.2 | moe | mla | reported-config-observation | SRC-0219、SRC-0217、SRC-0216、SRC-0215、SRC-0220、SRC-0218 |
| MDL-0025 | Kimi-K2-Instruct | moe | mla | reported-config-observation | SRC-0225、SRC-0223、SRC-0222、SRC-0221、SRC-0226、SRC-0224 |
| MDL-0026 | GLM-4.5 | moe | gqa | reported-config-observation | SRC-0231、SRC-0229、SRC-0228、SRC-0230、SRC-0232、SRC-0227 |
| MDL-0027 | Mistral-Large-Instruct-2407 | dense | 未知 | restricted-config | SRC-0235、SRC-0234、SRC-0238、SRC-0233、SRC-0236、SRC-0237 |
| MDL-0028 | Mixtral-8x22B-Instruct-v0.1 | moe | gqa | reported-config-observation | SRC-0240、SRC-0241、SRC-0239、SRC-0243、SRC-0242 |
| MDL-0029 | Gemma-3-27b-it | dense | gqa | restricted-config | SRC-0246、SRC-0244、SRC-0248、SRC-0245、SRC-0247 |
| MDL-0030 | Phi-4 | dense | gqa | reported-config-observation | SRC-0251、SRC-0253、SRC-0250、SRC-0254、SRC-0249、SRC-0252 |
| MDL-0031 | Qwen3-235B-A22B-Instruct-2507 | moe | gqa | revision-pending | SRC-0309、SRC-0310 |

DeepSeek-V3/R1官方主模型671B与发布权重口径不同；精确张量差异未闭合。滑窗KV全上下文估算并非实测。[原始观察](../research/model-database.md)。


MDL-0031补证固定配置及LICENSE：850026973460d40368212eb5cc8ac84695bdcd18，实际张量计数仍未知，不称最新版本。

- [非纯文本模型目录](modalities.md)：首批4个语音、视觉表征、图像与视频模型；4个已定位revision、2个已读取固定配置，单独统计；并非许可或部署批准。

2026-12-10：4个Meta模型公开API返回完整revision（SRC-0190/0194/0197/0206）；Scout本轮API不可读，历史观察不升级为本轮复核。仍未读门控完整配置与固定许可证；商业许可未评估。

## 2026-12-14 扩展

| ID | 模型 | revision | 证据状态 |
|---|---|---|---|
| MDL-0032 | Qwen3-4B | 9e1b55c76f4b5bf0d14d37da8010110060f512e0 | pinned-config-fields-verified |
| MDL-0033 | Qwen3-14B | c321b93f1a796e6c92322019caa857d961b089eb | pinned-config-fields-verified |
| MDL-0034 | Qwen2.5-1.5B-Instruct | 989aa7980e4cf806f80c7fef2b1adb7bc71aa306 | revision-located |
| MDL-0035 | GPT-2 (openai-community/gpt2) | 607a30d783dfa663caf39e06633721c8d4cfcd7e | revision-located |
现有35个自回归/视觉语言身份，另10个专用任务模型；共45个。滚动配置不等于固定证据，未知权重不用于自动容量判定。

## 固定版本补证

| ID | revision | 状态 |
|---|---|---|
| MDL-0032 | 9e1b55c76f4b5bf0d14d37da8010110060f512e0 | pinned-config-fields-verified |
| MDL-0033 | c321b93f1a796e6c92322019caa857d961b089eb | pinned-config-fields-verified |
| MDL-0034 | 989aa7980e4cf806f80c7fef2b1adb7bc71aa306 | revision-located |
Scout公开清单仍明确门控；仅见条款与文件名，不等于取得固定文件。三款Qwen的固定许可证未取得，既有滚动许可标签不升级。

### 当前模型覆盖

35项自回归/视觉语言目录，35项专用任务目录，合计70项身份。其中44项定位完整revision；新增25项仅滚动卡片证据、其余1项Scout门控未定位完整版本。未固定的26项不视为可复现配置。详见[专用任务目录](modalities.md)。
