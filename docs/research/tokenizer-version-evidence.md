# RES-0071 Tokenizer、词表与模型版本冻结

状态 M3 候审。主学科 K09；先修：[已有基础教材](model-database.md)。本章使用原创推导和合成算例，不声称执行真实硬件实验或通过独立审核。

## 基础：关键概念

Tokenizer决定文本映射到Token ID的过程，模型词表、特殊Token、chat template和归一化必须与固定权重匹配。字符数、字节数与Token数并非固定比例。

## 进阶：模型、公式与前提

输入预算必须以目标tokenizer处理后的Token数为准。词表V与嵌入维d的矩阵有Vd参数；输入输出嵌入若共享，不能重复计权重。新增特殊Token可能要求resize embedding并引入未训练参数。

## 工程：完整 worked example

V=32000、d=4096，单嵌入131072000参数，BF16约262.144MB；不共享输出投影时仅这两张矩阵约524.288MB。实际还需检查padding及辅助权重。

## 科研：可证伪练习与验收

为同一中英文、代码和空白文本记录固定tokenizer revision、模板、特殊Token ID及长度；只使用合法数据，不能把其他模型token数用于容量承诺。

提交计算过程、原始输入、单位、可观察结果、至少一个反例或失效条件，并区分假设与已核验事实。评分：概念20、推导30、工程过程30、证据与限制20。真实设备、数据或部署另行授权。

## 原始阅读入口

- [SRC-0005 Hugging Face LLM Course](https://huggingface.co/learn/llm-course/)（登记版本：rolling）
- [SRC-0004 Stanford CS336](https://cs336.stanford.edu/)（登记版本：2026）

上述引用为既有注册表记录；本章不是来源全文复现，逐章独立复核仍待完成。
