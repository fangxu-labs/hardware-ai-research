# RES-0049 芯粒良率、成本与封装取舍

状态 M3 候审。主学科 K02；先修：[已有基础教材](eda-chip-economics.md)。本章使用原创推导和合成算例，不声称执行真实硬件实验或通过独立审核。

## 基础：关键概念

Chiplet将系统功能拆到多个裸片，可能改善良率和设计复用，但增加互联、封装、测试与供应链依赖。工艺节点名称不能直接转换成晶体管实际尺寸。

## 进阶：模型、公式与前提

以教学Poisson模型 Y=exp(−D×A) 表示均匀独立缺陷（D为每平方厘米缺陷数、A为面积）。裸片成本近似晶圆成本/(gross dies×Y)。多芯粒系统还须计已知良品筛选、封装与装配良率。模型不包含缺陷聚类、边缘损失或真实厂商报价。

## 工程：完整 worked example

面积4cm²、D=0.2时单裸片良率约44.93%；两个2cm²芯粒各约67.03%。若不筛选，两个均良的概率仍约44.93%；只有良品分选、复用和实际成本结构才可能带来收益。

## 科研：可证伪练习与验收

设定不同封装成本与测试损耗，找出Chiplet成本反转点；不得用这个模型断言任何实际节点的商业良率。

提交计算过程、原始输入、单位、可观察结果、至少一个反例或失效条件，并区分假设与已核验事实。评分：概念20、推导30、工程过程30、证据与限制20。真实设备、数据或部署另行授权。

## 原始阅读入口

- [SRC-0014 IEEE IRDS 2024 Edition](https://irds.ieee.org/editions/irds2024/)（登记版本：2024）
- [SRC-0414 TSMC CoWoS technology](https://3dfabric.tsmc.com/english/dedicatedFoundry/technology/cowos.htm)（登记版本：rolling observed 2026-12-14）
- [SRC-0415 TSMC SoIC technology](https://3dfabric.tsmc.com/english/dedicatedFoundry/technology/SoIC.htm)（登记版本：rolling observed 2026-12-14）

上述引用为既有注册表记录；本章不是来源全文复现，逐章独立复核仍待完成。
