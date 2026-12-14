# RES-0068 性能对照、混杂因素与配对实验

状态 M3 候审。主学科 K11；先修：[已有基础教材](experiment-standards.md)。本章使用原创推导和合成算例，不声称执行真实硬件实验或通过独立审核。

## 基础：关键概念

公开结果用于提出假设，不能自动推断因果。软件版本、功率限制、时钟、请求长度、温度及模型精度可能同时变化。配对实验可降低同批次环境差异，但不能消除系统性偏差。

## 进阶：模型、公式与前提

以每对相同负载的差值 d_i=B_i−A_i 计算均值与样本标准差。若独立近似正态且协议适用，可用t区间；小样本和相关性限制推断，不把合成样本当统计结论。

## 工程：完整 worked example

A延迟[10,12,11]、B=[9,11,10]ms，三对差−1ms，均值−1、样本标准差0；该人工例不能证明真实环境没有方差。

## 科研：可证伪练习与验收

预注册测试矩阵、随机交替次序、失败保留、功率及质量门槛；区分用于调参与最终留出测试的数据，明确退出条件。

提交计算过程、原始输入、单位、可观察结果、至少一个反例或失效条件，并区分假设与已核验事实。评分：概念20、推导30、工程过程30、证据与限制20。真实设备、数据或部署另行授权。

## 原始阅读入口

- [SRC-0008 MLPerf Inference Datacenter](https://mlcommons.org/benchmarks/inference-datacenter/)（登记版本：6.1）
- [SRC-0367 NIST Confidence Limits for the Mean](https://itl.nist.gov/div898/handbook/eda/section3/eda352.htm)（登记版本：handbook; observed 2026-12-10）
- [SRC-0021 Roofline: An Insightful Visual Performance Model for Floating-Point Programs and Multicore Architectures](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-134.html)（登记版本：EECS-2008-134）

上述引用为既有注册表记录；本章不是来源全文复现，逐章独立复核仍待完成。
