# MUSE-006 并行许可与证据研究（ChatGPT）
固定基线 bcbe883ea98b3ea1d8af50092480f669ad9ff50b，不修改 Muse 五路工作文件。2026-12-09 直接核对30个发布者模型页面或许可入口，29个定位许可标识/声明，OPT-6.7b 仅见 other，具体条款待审。全部为滚动页面观察，不声称与冻结配置对应，不认定商业使用或再分发已获授权。模型权重、源码、论文、配置文件、元数据必须分别核对。

| 模型 | 发布者观察 | 原始证据 |
|---|---|---|
| Qwen2.5-7B-Instruct | Apache-2.0 | [发布者页面](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE) |
| Qwen2.5-72B-Instruct | Qwen custom | [发布者页面](https://huggingface.co/Qwen/Qwen2.5-72B-Instruct/blob/main/LICENSE) |
| Qwen3-32B | Apache-2.0 | [发布者页面](https://huggingface.co/Qwen/Qwen3-32B) |
| Llama-3.1-8B-Instruct | Llama 3.1 custom | [发布者页面](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct) |
| Llama-3.3-70B-Instruct | Llama 3.3 custom | [发布者页面](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) |
| DeepSeek-V2 | DeepSeek Model License | [发布者页面](https://huggingface.co/deepseek-ai/DeepSeek-V2) |
| DeepSeek-V3 | DeepSeek Model License | [发布者页面](https://huggingface.co/deepseek-ai/DeepSeek-V3/blob/main/README.md) |
| DeepSeek-R1 | MIT | [发布者页面](https://huggingface.co/deepseek-ai/DeepSeek-R1) |
| Mistral-7B-Instruct-v0.3 | Apache-2.0 | [发布者页面](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3) |
| Mixtral-8x7B-Instruct-v0.1 | Apache-2.0 | [发布者页面](https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1) |
| Gemma-2-9b-it | Gemma custom | [发布者页面](https://huggingface.co/google/gemma-2-9b-it) |
| gpt-oss-120b | Apache-2.0 | [发布者页面](https://huggingface.co/openai/gpt-oss-120b) |
| OPT-6.7b | other | [发布者页面](https://huggingface.co/facebook/opt-6.7b) |
| Falcon-7B-Instruct | Apache-2.0 | [发布者页面](https://huggingface.co/tiiuae/falcon-7b-instruct) |
| Qwen3-8B | Apache-2.0 | [发布者页面](https://huggingface.co/Qwen/Qwen3-8B) |
| Qwen2.5-Coder-32B-Instruct | Apache-2.0 | [发布者页面](https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct) |
| Qwen2.5-VL-72B-Instruct | Qwen custom | [发布者页面](https://huggingface.co/Qwen/Qwen2.5-VL-72B-Instruct) |
| Llama-3.2-1B-Instruct | Llama 3.2 custom | [发布者页面](https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct) |
| Llama-3.2-3B-Instruct | Llama 3.2 custom | [发布者页面](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) |
| Llama-3.2-11B-Vision-Instruct | Llama 3.2 custom | [发布者页面](https://huggingface.co/meta-llama/Llama-3.2-11B-Vision-Instruct) |
| Llama-4-Scout-17B-16E-Instruct | Llama 4 custom | [发布者页面](https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct) |
| Llama-4-Maverick-17B-128E-Instruct | Llama 4 custom | [发布者页面](https://huggingface.co/meta-llama/Llama-4-Maverick-17B-128E-Instruct) |
| DeepSeek-V3.1 | MIT | [发布者页面](https://huggingface.co/deepseek-ai/DeepSeek-V3.1) |
| DeepSeek-V3.2 | MIT | [发布者页面](https://huggingface.co/deepseek-ai/DeepSeek-V3.2) |
| Kimi-K2-Instruct | Modified-MIT | [发布者页面](https://huggingface.co/moonshotai/Kimi-K2-Instruct) |
| GLM-4.5 | MIT | [发布者页面](https://huggingface.co/zai-org/GLM-4.5) |
| Mistral-Large-Instruct-2407 | MRL | [发布者页面](https://huggingface.co/mistralai/Mistral-Large-Instruct-2407) |
| Mixtral-8x22B-Instruct-v0.1 | Apache-2.0 | [发布者页面](https://huggingface.co/mistralai/Mixtral-8x22B-Instruct-v0.1) |
| Gemma-3-27b-it | Gemma custom | [发布者页面](https://huggingface.co/google/gemma-3-27b-it) |
| Phi-4 | MIT | [发布者页面](https://huggingface.co/microsoft/phi-4) |

关键结论：Qwen 7B / Qwen3 及 72B / VL 72B 的许可口径不同；DeepSeek V2/V3 原始模型卡明确区分 MIT 代码与模型专用许可，R1 则声明代码与权重 MIT；Kimi 修改版 MIT 不能当普通 MIT；Llama 与 Gemma 有自定义条款；Mistral Large 2407 为 MRL 标签，不能与 Mixtral Apache-2.0 混同；OPT 标 other 不足以认定条款。各标签只用于审查优先级。

301条原始资料均进入逐项审核队列，其中9条原台账已定位政策、292待核验，34条 arXiv 入口需检查具体论文及版本。arXiv平台允许多种许可，非独占分发许可不等于第三方自由转载，参考 https://info.arxiv.org/help/license/index.html 。AMD网站条款有子站例外，参考 https://www.amd.com/en/legal/copyright.html ；NVIDIA开发者站条款见 https://developer.nvidia.com/legal/terms ，均不可推定全部资产统一许可。SRC-0068 为带时效签名的下载链接，需寻找稳定原厂入口，不把签名参数复制到新台账。

交付：独立机器可读模型许可证据与301条逐源审核队列、自动校验脚本及回归测试。所有 reuse 仍为 link-only；不改 registry 原始状态。合并时对新增资料/模型增补审核队列，不要求 Muse 重新分支；保留原始观察与精确版本未核验标识。