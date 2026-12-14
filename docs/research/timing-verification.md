# RES-0050 RTL时序收敛、CDC与验证覆盖

状态 M3 候审。主学科 K02；先修：[已有基础教材](eda-chip-economics.md)。本章使用原创推导和合成算例，不声称执行真实硬件实验或通过独立审核。

## 基础：关键概念

组合路径传播延迟和触发器建立/保持要求决定时序。功能仿真通过不保证时序、跨时钟域或物理实现正确。综合、布局布线、静态时序和DRC/LVS是不同环节。

## 进阶：模型、公式与前提

简化setup余量 Tclk−(tcq+tcomb+tsetup+uncertainty)，hold约束须独立检查最短路径及偏斜。跨时钟域多位总线不能逐位同步后假定原子性，应选择握手或异步FIFO等协议。

## 工程：完整 worked example

500MHz周期2ns；tcq=0.15ns、逻辑1.5ns、setup=0.1ns、uncertainty=0.15ns，setup余量0.10ns。若布线额外0.2ns则余量−0.10ns。不能由setup通过推断hold通过。

## 科研：可证伪练习与验收

画出两时钟域的握手与背压时序；提交断言、随机及边界用例、两种工况下setup/hold报告格式。Python模型只验证算例，不替代EDA签核。

提交计算过程、原始输入、单位、可观察结果、至少一个反例或失效条件，并区分假设与已核验事实。评分：概念20、推导30、工程过程30、证据与限制20。真实设备、数据或部署另行授权。

## 原始阅读入口

- [SRC-0001 MIT 6.004 Computation Structures](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)（登记版本：2017）
- [SRC-0353 Yosys introduction](https://github.com/YosysHQ/yosys/blob/main/docs/source/introduction.rst?plain=true)（登记版本：rolling; observed 2026-12-10）

上述引用为既有注册表记录；本章不是来源全文复现，逐章独立复核仍待完成。
