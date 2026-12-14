# RES-0065 RAG检索排名、向量表征与重排评估

状态 M3 候审。主学科 K10；先修：[已有基础教材](rag-evaluation.md)。本章使用原创推导和合成算例，不声称执行真实硬件实验或通过独立审核。

## 基础：关键概念

检索召回与答案质量是两条验收线。双编码器适合候选检索，交叉编码器可对候选重新评分；向量库的相似度定义、预处理、切片与权限都影响结果。

## 进阶：模型、公式与前提

Recall@k=前k命中相关文档数/全部相关数；MRR=查询首个相关结果倒数排名的均值；DCG采用分级相关度折扣，nDCG以理想排序归一化。不能把命中率或precision冒充recall。

## 工程：完整 worked example

相关文档A、C、D；排序B、C、E、A、D。Recall@3=1/3，Precision@3=1/3，首相关排名2，单查询RR=0.5；@5召回1。

## 科研：可证伪练习与验收

固定索引、chunk策略、查询集合、ACL与相关标注，比较召回器和重排器；越权即安全门禁失败，即使召回提高也不通过。

提交计算过程、原始输入、单位、可观察结果、至少一个反例或失效条件，并区分假设与已核验事实。评分：概念20、推导30、工程过程30、证据与限制20。真实设备、数据或部署另行授权。

## 原始阅读入口

- [SRC-0304 Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)（登记版本：arXiv:2005.11401v4）
- [SRC-0366 Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/abs/2103.00020)（登记版本：2021 paper entry）

上述引用为既有注册表记录；本章不是来源全文复现，逐章独立复核仍待完成。
