# RES-0072 vLLM、SGLang与llama.cpp调度研究

状态 M3 候审。主学科 K09；先修：[已有基础教材](inference-engines.md)。本章使用原创推导和合成算例，不声称执行真实硬件实验或通过独立审核。

## 基础：关键概念

引擎需要协调prefill、decode、KV分配、批次调度与模型格式。continuous batching、分页缓存、前缀复用和CPU/GPU卸载是机制，不是某一版本必然启用或具备相同语义的保证。

## 进阶：模型、公式与前提

每decode步若B个有效序列各产1 Token，步耗时Δt，则系统输出吞吐B/Δt；单序列TPOT约Δt（同步简化模型）。调度选择在吞吐、首Token延迟、缓存峰值与公平性间取舍。

## 工程：完整 worked example

B=8、步耗时40ms，系统约200Token/s；单序列约25Token/s。B=16、步耗时70ms，系统约228.6Token/s，但单序列降至14.3Token/s；不能只看吞吐宣布更好。

## 科研：可证伪练习与验收

按固定模型、上下文分布、量化、硬件和SLO设计三引擎候选对照；记录实际版本、请求失败、缓存命中、TTFT/TPOT与资源峰值，未知兼容项保留。

提交计算过程、原始输入、单位、可观察结果、至少一个反例或失效条件，并区分假设与已核验事实。评分：概念20、推导30、工程过程30、证据与限制20。真实设备、数据或部署另行授权。

## 原始阅读入口

- [SRC-0005 Hugging Face LLM Course](https://huggingface.co/learn/llm-course/)（登记版本：rolling）
- [SRC-0030 llama.cpp model format documentation](https://github.com/ggml-org/llama.cpp/blob/master/docs/models.md)（登记版本：dynamic master observed 2026-12-08）
- [SRC-0031 llama-bench README](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)（登记版本：dynamic master observed 2026-12-08）
- [SRC-0405 FlashAttention-2 version 1 full paper](https://arxiv.org/html/2307.08691v1)（登记版本：arXiv:2307.08691v1）

上述引用为既有注册表记录；本章不是来源全文复现，逐章独立复核仍待完成。
