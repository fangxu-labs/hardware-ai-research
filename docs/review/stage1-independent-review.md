# 第一次建设独立复核清单（候选）

固定输入 `8d3dbcf8687219bb4577f9e0c161c48f9fe03a56`。历史20篇独立审核范围不自动扩展；RES-0021–0046历史待核查，RES-0047–0072本批新建。当前状态全部待复核（不是独立审核结果）。复核者可在独立分支并行处理；提交实际复算/源页证据，不照抄参考答案。

## 新建教材逐章清单

| ID | 学科 | 教材 | 原始来源 | 状态 |
|---|---|---|---|---|
| RES-0047 | K01 | [浮点误差、累加与稳定计算](../research/floating-point-error.md) | SRC-0002、SRC-0303 | 待独立审核 |
| RES-0048 | K01 | [矩阵条件数、线性方程与梯度检查](../research/matrix-conditioning.md) | SRC-0002、SRC-0004 | 待独立审核 |
| RES-0049 | K02 | [芯粒良率、成本与封装取舍](../research/chiplet-yield-economics.md) | SRC-0014、SRC-0414、SRC-0415 | 待独立审核 |
| RES-0050 | K02 | [RTL时序收敛、CDC与验证覆盖](../research/timing-verification.md) | SRC-0001、SRC-0353 | 待独立审核 |
| RES-0051 | K03 | [GPU执行资源、占用率与访存合并](../research/gpu-execution-occupancy.md) | SRC-0006、SRC-0033 | 待独立审核 |
| RES-0052 | K03 | [CPU、GPU、TPU、FPGA与数据流执行](../research/heterogeneous-dataflow.md) | SRC-0015、SRC-0006、SRC-0035 | 待独立审核 |
| RES-0053 | K04 | [DDR、HBM带宽、内存控制器与NUMA预算](../research/memory-channel-budget.md) | SRC-0033、SRC-0125、SRC-0416 | 待独立审核 |
| RES-0054 | K04 | [存储写放大、耐久与容量故障域](../research/storage-amplification.md) | SRC-0009、SRC-0345、SRC-0357 | 待独立审核 |
| RES-0055 | K05 | [集合通信、链路瓶颈与拓扑层次](../research/collective-topology.md) | SRC-0016、SRC-0361 | 待独立审核 |
| RES-0056 | K05 | [拥塞、Incast与RDMA流量工程](../research/incast-queue-budget.md) | SRC-0342、SRC-0358、SRC-0378 | 待独立审核 |
| RES-0057 | K06 | [机柜功率预算、冗余电源与冷却](../research/rack-power-redundancy.md) | SRC-0017、SRC-0307、SRC-0308 | 待独立审核 |
| RES-0058 | K06 | [服务可用性、维护窗口与故障域](../research/availability-failure-domain.md) | SRC-0361、SRC-0357 | 待独立审核 |
| RES-0059 | K07 | [张量布局、Stride及编译器数据移动](../research/tensor-layout-and-strides.md) | SRC-0006、SRC-0352 | 待独立审核 |
| RES-0060 | K07 | [算子融合、内存流量与精度边界](../research/operator-fusion-budget.md) | SRC-0405、SRC-0006、SRC-0352 | 待独立审核 |
| RES-0061 | K08 | [MHA、GQA、MQA与注意力形状推导](../research/attention-shape-derivation.md) | SRC-0011、SRC-0025、SRC-0026 | 待独立审核 |
| RES-0062 | K08 | [交叉熵、困惑度、校准与泛化](../research/loss-and-generalization.md) | SRC-0004、SRC-0005 | 待独立审核 |
| RES-0063 | K09 | [分组量化、尺度元数据与实际权重布局](../research/quantization-block-overhead.md) | SRC-0022、SRC-0024 | 待独立审核 |
| RES-0064 | K09 | [MoE路由负载、专家并行与通信](../research/moe-routing-balance.md) | SRC-0004、SRC-0025 | 待独立审核 |
| RES-0065 | K10 | [RAG检索排名、向量表征与重排评估](../research/retrieval-ranking-evaluation.md) | SRC-0304、SRC-0366 | 待独立审核 |
| RES-0066 | K10 | [Agent状态机、工具边界与可恢复执行](../research/agent-state-contract.md) | SRC-0018、SRC-0305、SRC-0350 | 待独立审核 |
| RES-0067 | K11 | [延迟分布、分位数与排队验收](../research/latency-distribution.md) | SRC-0008、SRC-0367 | 待独立审核 |
| RES-0068 | K11 | [性能对照、混杂因素与配对实验](../research/experiment-confounders.md) | SRC-0008、SRC-0367、SRC-0021 | 待独立审核 |
| RES-0069 | K12 | [算力报价规范化与单位经济性](../research/procurement-normalization.md) | SRC-0390、SRC-0311 | 待独立审核 |
| RES-0070 | K12 | [供应链风险、替代路径与证据等级](../research/supply-chain-risk-evidence.md) | SRC-0414、SRC-0415、SRC-0416 | 待独立审核 |
| RES-0071 | K09 | [Tokenizer、词表与模型版本冻结](../research/tokenizer-version-evidence.md) | SRC-0005、SRC-0004 | 待独立审核 |
| RES-0072 | K09 | [vLLM、SGLang与llama.cpp调度研究](../research/serving-scheduler-tradeoffs.md) | SRC-0005、SRC-0030、SRC-0031、SRC-0405 | 待独立审核 |

逐章交付：公式输入、单位、手算或独立代码结果；原始链接及具体章节、版本和许可范围；正例、反例和适用边界；发现缺陷时附修复提交和回归记录。优先核查带宽单位、稀疏口径、功率、缓存、条件数、良率、可用性独立假设及统计量。7门高级课程及133道网页数值题按实际答案复算，21道已有概念题独立评审。不得将同一构建者自测称作独立审核。

## 模型未固定清单（26项）

| ID | 模型 | 当前状态 | 复核任务 |
|---|---|---|---|
| MDL-0021 | Llama-4-Scout-17B-16E-Instruct | revision-pending | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0011 | facebook/wav2vec2-base-960h | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0012 | microsoft/speecht5_tts | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0013 | facebook/detr-resnet-50 | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0014 | facebook/sam-vit-base | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0015 | google/vit-base-patch16-224 | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0016 | BAAI/bge-reranker-v2-m3 | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0017 | FacebookAI/xlm-roberta-base | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0018 | openai/whisper-small | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0019 | Helsinki-NLP/opus-mt-en-zh | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0020 | facebook/nllb-200-distilled-600M | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0021 | microsoft/trocr-base-printed | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0022 | microsoft/layoutlmv3-base | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0023 | Salesforce/blip-image-captioning-base | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0024 | facebook/dinov2-base | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0025 | microsoft/resnet-50 | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0026 | nvidia/segformer-b0-finetuned-ade-512-512 | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0027 | facebook/bart-large-cnn | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0028 | distilbert/distilbert-base-uncased-finetuned-sst-2-english | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0029 | amazon/chronos-t5-small | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0030 | MIT/ast-finetuned-audioset-10-10-0.4593 | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0031 | stabilityai/stable-diffusion-xl-base-1.0 | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0032 | openai/clip-vit-large-patch14 | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0033 | MCG-NJU/videomae-base-finetuned-kinetics | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0034 | naver-clova-ix/donut-base-finetuned-docvqa | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |
| MOD-0035 | google/matcha-base | unfrozen-model-card | 获取发布者完整revision、固定配置及对应许可；若门控则记录拒绝，不绕过 |

对于其余44项已定位版本，仍须逐项区分仅元数据、固定配置、固定许可及全组件审查；版本定位不等于实际可运行。含NC、自定义和未知标签的资产维持link-only/not-assessed；源文件不纳入项目许可。未经批准不下载权重、操作生产或发起付费任务。

## 第一阶段目标与实际差距

硬件120/120、模型身份70/70、教材72/72、课程20/20、客观题154/150、资料464/650。资料数量尚差186；不得把重复链接或未读条目填作已核验资料。新增资料需针对十二学科真正缺口，优先正式标准、固定论文、固定源码、官方课程及产品资料。K01-02、K01-05仍partial，72.5%阶段目标尚未达到。
