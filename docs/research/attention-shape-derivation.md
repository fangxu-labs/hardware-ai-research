# RES-0061 MHA、GQA、MQA与注意力形状推导

状态 M3 候审。主学科 K08；先修：[已有基础教材](attention-kv.md)。本章使用原创推导和合成算例，不声称执行真实硬件实验或通过独立审核。

## 基础：关键概念

自注意力中Q、K、V按不同头维度投影。GQA共享KV头组，MQA共享一个KV头；Query头数不变并不代表缓存字节数不变。

## 进阶：模型、公式与前提

满上下文解码缓存理想字节/token=2L Hkv Dhead s（K与V两份）；GQA比同头维MHA按Hkv/Hq缩小。MLA或滑窗须独立模型。

## 工程：完整 worked example

32层、32Q头、8KV头、128维、BF16：GQA为131072B/token，若改MHA为524288B/token。4序列各4096 token分别为2GiB与8GiB。

## 科研：可证伪练习与验收

从两个模型固定config列出每层头数、头维、窗口、dtype与特殊结构；以独立公式复算并注明不适用部分。

提交计算过程、原始输入、单位、可观察结果、至少一个反例或失效条件，并区分假设与已核验事实。评分：概念20、推导30、工程过程30、证据与限制20。真实设备、数据或部署另行授权。

## 原始阅读入口

- [SRC-0011 Attention Is All You Need](https://arxiv.org/abs/1706.03762)（登记版本：arXiv v7）
- [SRC-0025 GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints](https://arxiv.org/abs/2305.13245v3)（登记版本：v3, 2023-12-23）
- [SRC-0026 Fast Transformer Decoding: One Write-Head is All You Need](https://arxiv.org/abs/1911.02150v1)（登记版本：v1, 2019-11-06）

上述引用为既有注册表记录；本章不是来源全文复现，逐章独立复核仍待完成。
