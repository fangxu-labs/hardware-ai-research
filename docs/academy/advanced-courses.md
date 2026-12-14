# 七门高级工程与科研课程

候审。每课四个教学单元，先完成前置路线；教材已提供四层内容。实验仅为CPU上的合成算例，不访问GPU、真实模型或生产设备。

## H01 数值计算与模型数学

先修：S01、L03。依次完成下列四个教学单元，每单元提交教材工程算例的独立复算及科研练习（不要求真实设备）。

- 单元1：[floating-point-error](../research/floating-point-error.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元2：[matrix-conditioning](../research/matrix-conditioning.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元3：[attention-shape-derivation](../research/attention-shape-derivation.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元4：[loss-and-generalization](../research/loss-and-generalization.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。

综合项目：对合成矩阵、注意力形状与目标概率分别建立解析参考，运行 advanced_labs.py math，提交误差、条件数、KV推导和损失对照。

考核规则（100分）：推导35、实现30、测试25、证据10。80分为候审参考线；若伪造证据或将模拟标为实测，项目不通过。数值自测见[能力自测](practice.html)。

## H02 芯片架构与设计验证

先修：S03、L06。依次完成下列四个教学单元，每单元提交教材工程算例的独立复算及科研练习（不要求真实设备）。

- 单元1：[chiplet-yield-economics](../research/chiplet-yield-economics.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元2：[timing-verification](../research/timing-verification.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元3：[gpu-execution-occupancy](../research/gpu-execution-occupancy.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元4：[heterogeneous-dataflow](../research/heterogeneous-dataflow.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。

综合项目：为两种芯粒拆分与时序约束建立情景账，执行 advanced_labs.py chip；注明良率模型及占用率假设，提交时序反例和待真实EDA验证清单。

考核规则（100分）：架构30、计算30、验证30、限制10。80分为候审参考线；若伪造证据或将模拟标为实测，项目不通过。数值自测见[能力自测](practice.html)。

## H03 内存、存储与高可用工程

先修：S02、L04。依次完成下列四个教学单元，每单元提交教材工程算例的独立复算及科研练习（不要求真实设备）。

- 单元1：[memory-channel-budget](../research/memory-channel-budget.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元2：[storage-amplification](../research/storage-amplification.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元3：[rack-power-redundancy](../research/rack-power-redundancy.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元4：[availability-failure-domain](../research/availability-failure-domain.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。

综合项目：为两台存储节点及推理副本建立带宽、DWPD、PUE与故障域预算，执行 advanced_labs.py infrastructure；复用rank预算工具，说明冗余与真实可用性区别。

考核规则（100分）：预算35、故障域30、验收25、限制10。80分为候审参考线；若伪造证据或将模拟标为实测，项目不通过。数值自测见[能力自测](practice.html)。

## H04 GPU算子与分布式计算

先修：S04、L04。依次完成下列四个教学单元，每单元提交教材工程算例的独立复算及科研练习（不要求真实设备）。

- 单元1：[tensor-layout-and-strides](../research/tensor-layout-and-strides.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元2：[operator-fusion-budget](../research/operator-fusion-budget.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元3：[collective-topology](../research/collective-topology.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元4：[incast-queue-budget](../research/incast-queue-budget.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。

综合项目：执行 advanced_labs.py distributed，验证张量布局、理想流量与集合通信计算；提交通信拓扑、拥塞对照协议及GPU实测前置条件。

考核规则（100分）：实现30、计算30、拓扑25、边界15。80分为候审参考线；若伪造证据或将模拟标为实测，项目不通过。数值自测见[能力自测](practice.html)。

## H05 模型版本、量化与推理调度

先修：L03、S04。依次完成下列四个教学单元，每单元提交教材工程算例的独立复算及科研练习（不要求真实设备）。

- 单元1：[tokenizer-version-evidence](../research/tokenizer-version-evidence.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元2：[quantization-block-overhead](../research/quantization-block-overhead.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元3：[moe-routing-balance](../research/moe-routing-balance.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元4：[serving-scheduler-tradeoffs](../research/serving-scheduler-tradeoffs.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。

综合项目：执行 advanced_labs.py model，选择统一目录的两个固定或未固定模型，列出证据状态、理想布局及MoE负载反例，提交三引擎对照协议，不生成生产部署命令。

考核规则（100分）：证据30、计算30、方案30、限制10。80分为候审参考线；若伪造证据或将模拟标为实测，项目不通过。数值自测见[能力自测](practice.html)。

## H06 检索、智能体与实验评估

先修：S05、S06、L06。依次完成下列四个教学单元，每单元提交教材工程算例的独立复算及科研练习（不要求真实设备）。

- 单元1：[retrieval-ranking-evaluation](../research/retrieval-ranking-evaluation.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元2：[agent-state-contract](../research/agent-state-contract.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元3：[latency-distribution](../research/latency-distribution.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元4：[experiment-confounders](../research/experiment-confounders.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。

综合项目：执行 advanced_labs.py evaluation，设计固定查询、权限门禁和工具状态机，保留尾延迟与配对实验负结果；复用现有合成RAG实验，提交协议和评分记录。

考核规则（100分）：检索25、安全25、实验35、限制15。80分为候审参考线；若伪造证据或将模拟标为实测，项目不通过。数值自测见[能力自测](practice.html)。

## H07 产业证据与企业算力决策

先修：L05、L07。依次完成下列四个教学单元，每单元提交教材工程算例的独立复算及科研练习（不要求真实设备）。

- 单元1：[procurement-normalization](../research/procurement-normalization.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元2：[supply-chain-risk-evidence](../research/supply-chain-risk-evidence.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元3：[chiplet-yield-economics](../research/chiplet-yield-economics.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。
- 单元4：[availability-failure-domain](../research/availability-failure-domain.md)：完成该章工程算例、改变一个关键输入并解释结果，注明数据与真实环境的区别。

综合项目：执行 advanced_labs.py business，根据两套合成报价、工作负载与服务依赖，交付TCO、故障域、供应链及许可风险表，拒绝以理论吞吐签署实测承诺。

考核规则（100分）：同口径成本30、风险30、方案30、证据10。80分为候审参考线；若伪造证据或将模拟标为实测，项目不通过。数值自测见[能力自测](practice.html)。
