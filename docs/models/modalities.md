# 非纯文本模型目录

首批 4 个发布者模型卡观察：语音识别、图文表征、图像生成、视频生成。此目录不套用纯文本LLM的每Token KV公式，按下方版本证据分级，不计入原31个文本/视觉语言模型统一索引。

| ID | 模型 | 任务 | 输入 → 输出 | 评估重点 | 来源 |
|---|---|---|---|---|---|
| MOD-0001 | openai/whisper-large-v3 | automatic-speech-recognition | audio → text | WER/CER、实时因子、语言和噪声条件 | [SRC-0386](https://huggingface.co/openai/whisper-large-v3) |
| MOD-0002 | google/siglip-base-patch16-224 | image-text-representation | image+text → embedding/scores | 检索Recall@K、零样本准确率、图像预处理 | [SRC-0387](https://huggingface.co/google/siglip-base-patch16-224) |
| MOD-0003 | black-forest-labs/FLUX.1-schnell | text-to-image | text → image | 固定分辨率、采样步数、种子、质量与显存峰值 | [SRC-0388](https://huggingface.co/black-forest-labs/FLUX.1-schnell) |
| MOD-0004 | Wan-AI/Wan2.1-T2V-1.3B | text-to-video | text → video | 固定帧数、尺寸、帧率、采样步数、质量与生成耗时 | [SRC-0389](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B) |

## 工程评估边界

语音识别按固定语料和归一化规则计算WER/CER，并记录音频长度与耗时；图文检索固定图像预处理、数据切分及相似度，避免训练测试集重叠；图像和视频生成固定随机种子、采样器、步数、分辨率与帧数，质量和延迟分开。模型卡当前显示Apache-2.0标签或声明，除下方明确观察的固定LICENSE文件外，权重、辅助模型及数据许可尚未核验，不视为商用或再分发批准。

离线检索：`python tools/extended_catalog.py models`。下方记录本轮固定revision及配置证据，组件依赖及资源测量仍待复核。


## 版本证据增强（2026-12-10）

四个发布名称已定位完整40位revision，其中两项已读取固定配置：

| 模型 | revision | 核验范围 |
|---|---|---|
| Whisper large-v3 | 06f233fe06e710322aca913c1bc4249a0d71fce1 | [SRC-0395 元数据](https://huggingface.co/api/models/openai/whisper-large-v3)，固定config请求未成功 |
| SigLIP base patch16 224 | 7fd15f0689c79d79e38b1c2e2e2370a7bf2761ed | [SRC-0396 固定配置](https://huggingface.co/google/siglip-base-patch16-224/blob/7fd15f0689c79d79e38b1c2e2e2370a7bf2761ed/config.json)，文本隐藏维768、12头、视觉patch 16 |
| FLUX.1 schnell | 169573f54945f633efbe126a40a5676b4228363c | [SRC-0397 元数据](https://huggingface.co/api/models/black-forest-labs/FLUX.1-schnell)，gated=auto，固定model_index未取得；不绕过访问限制 |
| Wan2.1 T2V 1.3B | 37ec512624d61f7aa208f7ea8140a131f93afc9a | [SRC-0398 固定配置](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B/blob/37ec512624d61f7aa208f7ea8140a131f93afc9a/config.json)，1536维、12头、30层、16输入输出通道；[SRC-0399 固定LICENSE](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B/blob/37ec512624d61f7aa208f7ea8140a131f93afc9a/LICENSE.txt)可见Apache-2.0文本 |

仅配置文件观察不等于全部组件和权重许可审查，配置dtype不等于实际部署精度。所有记录仍为link-only/not-assessed；独立许可、组件依赖、性能及资源证据仍待补充。浏览器和知识交换保留新增来源关联，未将非文本模型套入LLM容量公式。

## 2026-12-14 专用任务扩展

该独立目录覆盖不宜套用纯自回归LLM KV公式的任务，包含纯文本编码器、encoder-decoder及跨模态模型。新增6项均定位完整revision，两项实际读取固定配置。

| ID | 模型 | 任务 | revision | 来源 |
|---|---|---|---|---|
| MOD-0005 | BAAI/bge-m3 | text-embedding | 5617a9f61b028005a4858fdac845db406aefb181 | [SRC-0422](https://huggingface.co/api/models/BAAI/bge-m3) |
| MOD-0006 | sentence-transformers/all-MiniLM-L6-v2 | text-embedding | 1110a243fdf4706b3f48f1d95db1a4f5529b4d41 | [SRC-0424](https://huggingface.co/api/models/sentence-transformers/all-MiniLM-L6-v2) |
| MOD-0007 | google-bert/bert-base-uncased | masked-language-model | 86b5e0934494bd15c9632b12f734a8a67f723594 | [SRC-0425](https://huggingface.co/api/models/google-bert/bert-base-uncased) |
| MOD-0008 | openai/clip-vit-base-patch32 | image-text-representation | 3d74acf9a28c67741b2f4f2ea7635f0aaf6f0268 | [SRC-0427](https://huggingface.co/api/models/openai/clip-vit-base-patch32) |
| MOD-0009 | google/flan-t5-base | encoder-decoder-generation | 7bcac572ce56db69c1ea7c8af255c5d7c9672fc2 | [SRC-0428](https://huggingface.co/api/models/google/flan-t5-base) |
| MOD-0010 | FacebookAI/roberta-base | masked-language-model | e2da8e2f811d1448a5b465c236feacd80ffbac7b | [SRC-0429](https://huggingface.co/api/models/FacebookAI/roberta-base) |
全部link-only，实际权重、组件许可及性能待核验。
