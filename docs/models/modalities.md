# 非纯文本模型目录

首批 4 个发布者模型卡观察：语音识别、图文表征、图像生成、视频生成。此目录不套用纯文本LLM的每Token KV公式，版本未冻结，不计入原31个文本/视觉语言模型统一索引。

| ID | 模型 | 任务 | 输入 → 输出 | 评估重点 | 来源 |
|---|---|---|---|---|---|
| MOD-0001 | openai/whisper-large-v3 | automatic-speech-recognition | audio → text | WER/CER、实时因子、语言和噪声条件 | [SRC-0386](https://huggingface.co/openai/whisper-large-v3) |
| MOD-0002 | google/siglip-base-patch16-224 | image-text-representation | image+text → embedding/scores | 检索Recall@K、零样本准确率、图像预处理 | [SRC-0387](https://huggingface.co/google/siglip-base-patch16-224) |
| MOD-0003 | black-forest-labs/FLUX.1-schnell | text-to-image | text → image | 固定分辨率、采样步数、种子、质量与显存峰值 | [SRC-0388](https://huggingface.co/black-forest-labs/FLUX.1-schnell) |
| MOD-0004 | Wan-AI/Wan2.1-T2V-1.3B | text-to-video | text → video | 固定帧数、尺寸、帧率、采样步数、质量与生成耗时 | [SRC-0389](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B) |

## 工程评估边界

语音识别按固定语料和归一化规则计算WER/CER，并记录音频长度与耗时；图文检索固定图像预处理、数据切分及相似度，避免训练测试集重叠；图像和视频生成固定随机种子、采样器、步数、分辨率与帧数，质量和延迟分开。模型卡当前显示Apache-2.0标签或声明，具体冻结版本的LICENSE、权重、辅助模型及数据许可尚未核验，不视为商用或再分发批准。

离线检索：`python tools/extended_catalog.py models`。下一轮独立核验固定revision、配置、组件依赖及资源测量。
