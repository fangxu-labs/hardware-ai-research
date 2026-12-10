# RES-0029 从兼容架构到 AI 专用计算：历史与未来路线

M3 候审，历史节点依据公开发布者记录或论文摘要；未来部分是研究假设。不是全球技术史的穷尽目录。

## 历史节点与工程问题

| 时间 | 代表性技术事件 | 解决的问题 | 今天仍需关注的代价 |
|---|---|---|---|
| 1964 | IBM System/360 兼容产品家族（SRC-0335） | 不同硬件档次采用共同体系，降低软件迁移成本 | 兼容契约与后续实现的约束 |
| 1971 | Intel 4004 微处理器商业化（SRC-0336） | 把处理器功能集成到芯片，扩大嵌入式计算可能性 | 芯片资源、软件与外围设备 |
| 1981 | IBM PC 5150，8088 和软件生态（SRC-0337） | 面向个人及企业的通用计算平台 | 硬件标准与生态锁定 |
| 2012 | AlexNet 深层卷积网络公开研究（SRC-0338） | 大规模图像分类模型训练 | 数据、并行计算及显存需求 |
| 2017 | 数据中心 TPU 论文（SRC-0339） | 对矩阵密集型推理进行专门加速 | 通用性、编译器和工作负载边界 |
| 2017 | Transformer（SRC-0011） | 以注意力机制构建序列模型 | 注意力的计算和存储代价 |
| 2022 | FlashAttention（SRC-0012） | 通过分块减少高带宽内存与片上存储之间的数据移动 | 内核适用范围、精度与硬件实现 |

System/360 的关键历史启示不是“算力增长”，而是稳定的软件契约允许不同硬件实现共享软件。现代 ISA、驱动、运行时、算子接口也是兼容契约的不同层级；ISA 兼容不保证二进制、驱动及模型内核均可运行。

## 从资源约束理解代际演进

芯片集成降低单位功能的成本，但存储容量、访存时延与带宽是不同资源。通用 CPU 可处理不规则控制流，GPU 与专用计算芯片用更强的并行或专门数据通路提高特定计算效率。选择哪类硬件应由实际工作负载决定，不是依据历史顺序认定后者替代前者。

以假设 100 TFLOP/s、1 TB/s、算术强度 5 FLOP/B 为例：Roofline 上界 min(100,5)=5 TFLOP/s。算力翻倍仍为5；带宽翻倍则上界10。若将数据重用提高到20 FLOP/B，原带宽下上界为20。该计算只说明瓶颈转移，非历史产品实测。见 [Roofline](roofline.md)。

## 未来技术研究路线（不是预测结论）

1. Chiplet/先进封装：关注跨裸片互联、良率、散热与软件可见拓扑；不能把多裸片标称算力简单相加为应用性能。
2. 内存墙：比较更高带宽、近存计算、缓存复用和低精度编码；验证工作集、访问模式与数值误差。
3. 异构系统：CPU、GPU、NPU 与专用设备分工；关注任务切换、跨设备数据搬运、工具链及可运维性。
4. 推理系统：连续批处理、缓存管理、稀疏专家与通信调度；需要请求级指标，不以理论峰值替代服务质量。
5. 可替代性：用同一模型、精度、质量阈值及业务负载比较生态，记录无法运行或失败的情况。

## 练习与工程应用

一家企业的软件从单一 GPU 生态迁移到另一种加速器。先核对模型格式、算子、驱动、通信、量化及许可；再以相同数据与质量目标做非生产 PoC；最后比较三年 TCO、维保和回退能力。问题：只更换 ISA 是否能证明迁移完成？不能，软件和服务各层均需验收。

## 原始入口
- SRC-0335：[IBM System/360 architecture history](https://www.ibm.com/docs/en/zos-basic-skills?topic=today-s360-turning-point-in-mainframe-history)
- SRC-0336：[Computer History Museum 1971](https://www.computerhistory.org/timeline/1971/)
- SRC-0337：[Computer History Museum 1981](https://www.computerhistory.org/timeline/1981/)
- SRC-0338：[ImageNet Classification with Deep Convolutional Neural Networks](https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c-Abstract.html)
- SRC-0339：[In-Datacenter Performance Analysis of a Tensor Processing Unit](https://research.google/pubs/in-datacenter-performance-analysis-of-a-tensor-processing-unit/)

Transformer 和 FlashAttention 使用已有索引 SRC-0011、SRC-0012。上述研究不转载原始图表，不宣称全部论文原文独立复核。