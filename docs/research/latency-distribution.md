# RES-0067 延迟分布、分位数与排队验收

状态 M3 候审。主学科 K11；先修：[已有基础教材](performance-database.md)。本章使用原创推导和合成算例，不声称执行真实硬件实验或通过独立审核。

## 基础：关键概念

均值不能描述尾延迟，P95等分位数须说明定义、样本数和请求边界。系统级吞吐与单请求时延不是同一个量；不能平均不同负载的P95得到总体P95。

## 进阶：模型、公式与前提

nearest-rank定义 Q_p=x_(ceil(pN))；其他插值定义可能不同。稳定长期平均才可用Little定律 L=λW；峰值流量、拒绝和未完成请求须保留。

## 工程：完整 worked example

20个请求，19个100ms、1个2000ms。均值195ms，nearest-rank P95=100ms、P99=2000ms。只报P95掩盖了最慢请求。

## 科研：可证伪练习与验收

使用固定请求集、并发和超时统计，分别报告成功、失败、P50/P95/P99、TTFT/TPOT、样本量及分位数定义；原始记录保留。

提交计算过程、原始输入、单位、可观察结果、至少一个反例或失效条件，并区分假设与已核验事实。评分：概念20、推导30、工程过程30、证据与限制20。真实设备、数据或部署另行授权。

## 原始阅读入口

- [SRC-0008 MLPerf Inference Datacenter](https://mlcommons.org/benchmarks/inference-datacenter/)（登记版本：6.1）
- [SRC-0367 NIST Confidence Limits for the Mean](https://itl.nist.gov/div898/handbook/eda/section3/eda352.htm)（登记版本：handbook; observed 2026-12-10）

上述引用为既有注册表记录；本章不是来源全文复现，逐章独立复核仍待完成。
