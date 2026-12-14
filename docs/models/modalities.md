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

## 2026-12-14 专用任务第二批

25项发布者模型卡实际读取，扩大到语音合成、图像分类/检测/分割、重排、翻译、OCR、文档与图表理解、时间序列、音频及视频分类。该批为滚动卡片证据（非固定版本、未下载权重）。许可证列仅记录页面标签，不能视为许可审核通过；NC/自定义/未知条款特别标注。任务评估指标为本项目建议协议，不是已测结果。

| ID | 模型 | 任务 | 许可标签观察 | 建议评估 |
|---|---|---|---|---|
| MOD-0011 | [facebook/wav2vec2-base-960h](https://huggingface.co/facebook/wav2vec2-base-960h) | automatic-speech-recognition | Apache-2.0 | 固定英文语料、采样率、WER及实时因子 |
| MOD-0012 | [microsoft/speecht5_tts](https://huggingface.co/microsoft/speecht5_tts) | text-to-speech | MIT | 自然度、可懂度、实时因子；声码器与说话人数据另审 |
| MOD-0013 | [facebook/detr-resnet-50](https://huggingface.co/facebook/detr-resnet-50) | object-detection | Apache-2.0 | 固定类别、尺寸、IoU阈值与mAP |
| MOD-0014 | [facebook/sam-vit-base](https://huggingface.co/facebook/sam-vit-base) | prompted-segmentation | Apache-2.0 | 固定点/框提示、IoU、边界质量、交互耗时 |
| MOD-0015 | [google/vit-base-patch16-224](https://huggingface.co/google/vit-base-patch16-224) | image-classification | Apache-2.0 | 固定预处理、Top-1/Top-5、分类延迟 |
| MOD-0016 | [BAAI/bge-reranker-v2-m3](https://huggingface.co/BAAI/bge-reranker-v2-m3) | text-reranking | Apache-2.0 | 固定候选集、nDCG@k、重排延迟和语言分层 |
| MOD-0017 | [FacebookAI/xlm-roberta-base](https://huggingface.co/FacebookAI/xlm-roberta-base) | masked-language-model | MIT | 固定遮盖位置、语言分层、分词与准确率 |
| MOD-0018 | [openai/whisper-small](https://huggingface.co/openai/whisper-small) | automatic-speech-recognition | Apache-2.0 | 固定语言与噪声条件，WER/CER及延迟 |
| MOD-0019 | [Helsinki-NLP/opus-mt-en-zh](https://huggingface.co/Helsinki-NLP/opus-mt-en-zh) | translation | Apache-2.0 | 固定平行语料、chrF、BLEU及人工术语评审 |
| MOD-0020 | [facebook/nllb-200-distilled-600M](https://huggingface.co/facebook/nllb-200-distilled-600M) | translation | CC-BY-NC-4.0 | 固定语言对、FLORES切分、chrF；非商用标签须重点审查 |
| MOD-0021 | [microsoft/trocr-base-printed](https://huggingface.co/microsoft/trocr-base-printed) | ocr | 本轮未见明确许可标签 | CER/WER、版式及图像清晰度；许可先核验 |
| MOD-0022 | [microsoft/layoutlmv3-base](https://huggingface.co/microsoft/layoutlmv3-base) | document-representation | CC-BY-NC-SA-4.0 | 固定下游任务及标注，字段F1；非商用与相同方式共享标签另审 |
| MOD-0023 | [Salesforce/blip-image-captioning-base](https://huggingface.co/Salesforce/blip-image-captioning-base) | image-captioning | BSD-3-Clause | 固定图像语料、语义正确性及幻觉评审 |
| MOD-0024 | [facebook/dinov2-base](https://huggingface.co/facebook/dinov2-base) | image-feature-extraction | Apache-2.0 | 冻结特征与下游分类/检索协议，预处理一致 |
| MOD-0025 | [microsoft/resnet-50](https://huggingface.co/microsoft/resnet-50) | image-classification | Apache-2.0 | 固定图像预处理、Top-1/Top-5、边缘推理延迟 |
| MOD-0026 | [nvidia/segformer-b0-finetuned-ade-512-512](https://huggingface.co/nvidia/segformer-b0-finetuned-ade-512-512) | semantic-segmentation | other（未核具体文本） | 固定分辨率、类别映射与mIoU；具体条款待审 |
| MOD-0027 | [facebook/bart-large-cnn](https://huggingface.co/facebook/bart-large-cnn) | summarization | MIT | ROUGE、事实一致性、长文本截断及人工评价 |
| MOD-0028 | [distilbert/distilbert-base-uncased-finetuned-sst-2-english](https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english) | text-classification | Apache-2.0 | 固定测试切分、准确率、F1及领域迁移 |
| MOD-0029 | [amazon/chronos-t5-small](https://huggingface.co/amazon/chronos-t5-small) | time-series-forecasting | Apache-2.0 | 滚动时间切分、预测期、MASE与分位数损失 |
| MOD-0030 | [MIT/ast-finetuned-audioset-10-10-0.4593](https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593) | audio-classification | BSD-3-Clause | 固定采样、片段与类别映射，mAP/F1 |
| MOD-0031 | [stabilityai/stable-diffusion-xl-base-1.0](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0) | text-to-image | OpenRAIL++（自定义条款） | 固定种子、分辨率与采样器；文本编码器、VAE、权重许可独立审查 |
| MOD-0032 | [openai/clip-vit-large-patch14](https://huggingface.co/openai/clip-vit-large-patch14) | image-text-representation | 本轮未见明确许可标签 | 固定提示词模板、预处理与零样本准确率 |
| MOD-0033 | [MCG-NJU/videomae-base-finetuned-kinetics](https://huggingface.co/MCG-NJU/videomae-base-finetuned-kinetics) | video-classification | CC-BY-NC-4.0 | 固定帧采样、视频切分、Top-1及非商用限制 |
| MOD-0034 | [naver-clova-ix/donut-base-finetuned-docvqa](https://huggingface.co/naver-clova-ix/donut-base-finetuned-docvqa) | document-question-answering | MIT | 固定文档问答集、ANLS及字段正确性 |
| MOD-0035 | [google/matcha-base](https://huggingface.co/google/matcha-base) | visual-question-answering | Apache-2.0 | 图表数据与数值答案准确率、输入分辨率 |
