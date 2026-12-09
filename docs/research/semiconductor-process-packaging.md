# RES-0013 半导体制程与先进封装

状态：M3 候审教材，未独立审核、未实测。所有数字要么由本仓库计算器算出（命令见“工程案例”），要么引自下列原始资料；未引用的数字一律不写。

原始资料：

- TSMC，《Smartphones Platform – Advanced Technologies》，tsmc.com（页面更新 2026-07-14，2026-12-08 阅读）：2nm（N2）为纳米片（nanosheet）晶体管技术；3nm（N3）用 N3 FINFLEX 方法，在单颗 die 上兼顾高性能与高能效并最大化晶体管密度；N3E 为优化版 3nm，相对 N5 速度提升约 20%、功耗降低逾 30%、逻辑密度提升约 1.6 倍；N3 于 2022 年开始量产；N2P 相对 N3E 性能提升约 18%、功耗降低约 36%、密度提升约 20%；N4P 相对 N5 性能提升 11%。
- Samsung Electronics，《Samsung Begins Chip Production Using 3nm Process Technology With GAA Architecture》，Samsung Global Newsroom（2022-06-30，2026-12-08 阅读）：三星开始量产应用 GAA（Gate-All-Around）晶体管架构的 3nm 工艺；MBCFET（Multi-Bridge-Channel FET）为三星首次实装的 GAA 技术，以纳米片（nanosheet）加宽沟道提升性能与能效；相对 5nm，第一代 3nm 功耗降低至多 45%、性能提升 23%、面积缩小 16%，第二代功耗降低至多 50%、性能提升 30%、面积缩小 35%。
- Intel，《PowerVia Test Shows Industry-Leading Performance》，Intel Newsroom（2023-06-05，2026-12-08 阅读）：PowerVia 为背面供电技术，属 Intel 20A 工艺节点，产品化测试芯片实现逾 90% 的单元利用率（cell utilization）；PowerVia 先在独立测试节点上调试，再与 RibbonFET 集成进 Intel 20A。
- Intel，《Intel Innovation 2023: Day 1 Keynote Live Blog》，Intel Newsroom（2023-09-19，2026-12-08 阅读，文中检索核对）：按 2023 年规划，Intel 20A 将是首个同时包含 PowerVia 背面供电与新 GAA 晶体管设计 RibbonFET 的工艺节点；Intel 18A 沿用 PowerVia 与 RibbonFET。时效注：20A 后已取消产品化，18A 成为首个量产集成两者的节点（20A 的 RibbonFET + PowerVia 集成经验用于 18A）。
- TSMC，《HPC Platform – TSMC 3DFabric》，tsmc.com（页面更新 2026-07-14，2026-12-08 阅读）：3DFabric 覆盖前端到后端、从同质到异质集成的方案；前端 3D 堆叠为 TSMC-SoIC，支持相似与不同 die 的堆叠，提高芯片间互连密度、缩小尺寸；后端 CoWoS 先进封装服务为 TSMC 专有的 chip-last on interposer 工艺，家族含 CoWoS-S、CoWoS-L、CoWoS-R 三种；2025 年完成 5.5 倍掩模/光罩（mask/reticle）尺寸 interposer 的 CoWoS 方案认证，将于 2026 年量产；将扩大 CoWoS 组合，以更大 interposer 容纳更先进节点与更多 HBM，换取更大算力与带宽。
- UCIe Consortium，《UCIe Consortium Advances from Chiplet Connectivity to System-Level Integration with UCIe 4.0 Specification》，uciexpress.org（2026-11-12，2026-12-08 阅读）：UCIe 4.0 规范发布；标准化片上内存链路（UCIe.mem）数据效率最高 93.75%、die-edge 带宽密度约 2.5 TB/s/mm；可选的功耗优化链路在 64 GT/s 下能效提升 30–80%；UCIe 联盟成员逾 150 家公司；4.0 规范向后兼容全部此前版本。

## 学习目标

能说出为什么“3nm”只是代号而不是物理尺寸；能区分 FinFET 与 GAA（纳米片）晶体管在栅极包覆上的差别；能说出 Chiplet、CoWoS、SoIC、UCIe 各自解决什么问题；能用良率模型定性推断 die 变大对成本的影响方向；能判断“换更先进制程”与“换先进封装”分别是哪种瓶颈的解法。前置：RES-0006（GPU 微架构）、RES-0011（CPU 内存通道与 NUMA）。

## 底层原理

制程节点名（7nm、5nm、3nm、2nm）早已不是晶体管的物理尺寸，而是各厂商自己的代号。同一代号在不同厂商手里可以是不同的晶体管结构：TSMC 的 3nm（N3）仍用 FinFET，三星的 3nm 用 GAA 的 MBCFET，Intel 的 20A/18A 用 GAA 的 RibbonFET——三家都叫“3nm 级”，沟道结构并不相同。比较制程只能比较同一厂商同一代号的相对指标（速度、功耗、密度），跨厂商比“纳米数”没有物理意义。

晶体管结构的演进是一部“栅极包住沟道几面”的历史：平面晶体管栅极只盖沟道一面；FinFET 把沟道立成鳍片，栅极包住三面，静电控制更好、漏电更小；GAA（Gate-All-Around）把沟道做成一叠水平纳米片，栅极四面全包，控制最强。三星的 MBCFET 与 TSMC 的 N2 纳米片、Intel 的 RibbonFET 都是 GAA 的不同实现：名字不同，物理思想相同——栅极包得越全，晶体管缩得越小还不漏电。GAA 不是免费的：纳米片的宽度可调（三星称可调沟道宽度以优化功耗与性能），但工艺步骤更多、设计协同（DTCO）更复杂。

制程解决的是“一颗 die 里塞多少晶体管、每个晶体管多快多省电”；封装解决的是“多颗 die 与内存怎么拼成一个系统”。两者分工不同：

- **Chiplet（小芯片）：** 把一颗大 die 拆成多颗小 die，各自用最合适的工艺制造，再拼进同一封装。拆分的好处不在性能，而在良率与成本（见公式节）：小 die 的良率高于大 die，且逻辑、I/O、模拟等部分不必都用最贵工艺。
- **CoWoS（Chip on Wafer on Substrate）：** TSMC 的 2.5D 封装：逻辑 die 与 HBM 堆叠并排放在中介层（interposer）上，再装到基板上。中介层提供又宽又短的 die 间布线，让 HBM 的高带宽真正到达逻辑 die；CoWoS-S 用硅中介层，CoWoS-R 用 RDL 中介层，CoWoS-L 用带局部硅桥的 RDL 中介层。Interposer 尺寸以“几倍 reticle（单次光刻曝光的最大面积）”衡量，5.5 倍 reticle 的方案 2025 年认证、2026 年量产。
- **SoIC（System on Integrated Chips）：** TSMC 的前端 3D 堆叠：die 垂直叠起来键合，芯片间互连密度高于并排封装，尺寸更小。CoWoS 是并排（2.5D），SoIC 是叠放（3D），两者同属 3DFabric，可组合使用。
- **UCIe（Universal Chiplet Interconnect Express）：** 芯片间（die-to-die）互连的开放标准，定义物理层、适配层与协议层（PCIe、CXL 或流式接口），让不同厂商的 chiplet 在同一封装内互通。UCIe 4.0 把范围从“连起来”扩大到“作为系统运行”：片上内存链路、电源效率、可信状态上报与链路健康监测。

HBM（高带宽内存）是封装故事的另一半：它是多层 DRAM die 垂直堆叠、用硅通孔（TSV）连接的内存，贴在逻辑 die 旁边、放在同一中介层上。HBM 的带宽来自“堆叠 + 宽接口 + 短距离”，而不是单颗 DRAM 变快；没有 CoWoS 这类封装把 HBM 贴到逻辑 die 旁边，HBM 的带宽就到不了芯片。

## 可验证公式

- 权重体积（前置：RES-0002）：W = P × b × (1 + m)。封装不改变 W：再先进的封装也装不下超过 HBM 容量的权重，封装解决的是带宽与距离，不是容量。
- 良率常用模型（泊松模型，非实测，见已知边界）：Y = e^(−A × D0)。Y 为良率，A 为 die 面积，D0 为单位面积缺陷密度。本轮没有引用任何 D0 数值，因此不计算任何具体良率数值；模型只用于定性推论。
- 模型推论（算术，不引入新数字）：die 面积翻倍时，良率变为原来的平方，即 Y(2A) = Y(A)^2。面积越大，良率跌得越快；这就是大 die 拆成 chiplet 的数学动机。
- 单颗 die 成本方向（定性，无数值）：晶圆成本固定时，单颗好 die 成本 ∝ 1 ÷（每晶圆可切 die 数 × 良率）。die 越大，每晶圆切得越少、良率越低，两头同时推高成本；拆小之后两头同时改善。
- 节点代际相对指标（只引厂商原话，不跨厂商比）：如 N3E 相对 N5 逻辑密度约 1.6 倍；三星第一代 3nm 相对 5nm 面积缩小 16%。相对值只在同一厂商、同一基线下成立。

## 工程案例

### 案例一：同一代号、不同晶体管——“3nm”为什么不是尺寸

| 厂商与节点 | 晶体管结构 | 来源 |
|---|---|---|
| TSMC N3（2022 年量产） | FinFET（N3 FINFLEX） | TSMC 官网先进技术页 |
| 三星 3nm（2022-06-30 量产） | GAA，MBCFET 纳米片 | Samsung Newsroom |
| Intel 20A / 18A | GAA，RibbonFET 纳米片 | Intel Innovation 2023 直播实录 |
| TSMC N2 | 纳米片（nanosheet） | TSMC 官网先进技术页 |

结论：三家“3nm 级”节点用了两种晶体管结构；节点名是代号，晶体管结构、相对性能与量产时间才是可比的事实。选型时问“哪家哪代、相对哪代提升多少”，不问“几纳米”。

### 案例二：封装解决带宽、不解决容量——70B 权重的计算器账

```bash
python3 tools/capacity.py weights --params 70000000000 --dtype bf16
# {"bytes": 140000000000, "GB": 140.0, ...}
python3 tools/capacity.py weights --params 70000000000 --dtype fp8
# {"bytes": 70000000000, "GB": 70.0, ...}
python3 tools/capacity.py weights --params 70000000000 --dtype int4
# {"bytes": 35000000000, "GB": 35.0, ...}
```

70B 模型 BF16 权重 140.0 GB、FP8 权重 70.0 GB、INT4 权重 35.0 GB。CoWoS 把 HBM 贴到逻辑 die 旁边，缩短的是数据路径、提高的是可达带宽；它不改变 W，也不改变 HBM 堆叠的总容量。容量账仍由“模型多大 × 精度多宽”决定（前置：RES-0002），封装选型回答不了“装不装得下”，只能回答“喂得够不够快”。把封装当成容量方案，是本篇要纠正的典型错误。

### 案例三：代际相对指标——只在同一基线内比较

- TSMC N3E 相对 N5：速度提升约 20%、功耗降低逾 30%、逻辑密度提升约 1.6 倍；N2P 相对 N3E：性能提升约 18%、功耗降低约 36%、密度提升约 20%。
- 三星第一代 3nm 相对 5nm：功耗降低至多 45%、性能提升 23%、面积缩小 16%；第二代：功耗降低至多 50%、性能提升 30%、面积缩小 35%。
- Intel PowerVia：产品化测试芯片单元利用率逾 90%；按 2023 年规划，Intel 20A 为首个同时集成 PowerVia 与 RibbonFET 的节点（20A 后取消产品化，18A 成为首个量产集成两者的节点）。

结论：三组数字的基线各不相同（N5、5nm、测试芯片），彼此不可直接比较大小；“提升 20%”与“提升 23%”分属两家公司的不同基线，写成排行榜是错误的。背面供电（PowerVia）与 GAA（RibbonFET）是同一节点的两项独立技术：前者把供电移到背面、释放正面布线，后者换晶体管结构；一颗芯片可以只用其中一项。

## 适用边界

- 本篇的制程数字全部是厂商发布的相对指标（速度、功耗、密度相对上一代），不是第三方实测；不同厂商、不同基线的数字不可比；同一厂商不同变体（N3、N3E、N3P、N3X）面向的场景不同（手机、HPC、极致性能），选型须按变体问，不可只报“N3”。
- 良率与成本只写到模型与方向：本轮没有引用任何缺陷密度、良率或晶圆价格数值，任何“某节点良率 X%”“某芯片成本 Y 美元”的说法都超出本篇证据范围，须另行核对一手来源。
- CoWoS、SoIC、UCIe 的具体版本、interposer 尺寸上限与 HBM 堆叠数随时间演进：本篇引用的 5.5 倍 reticle 认证（2025 年）与 UCIe 4.0（2026-11-12）以引用时的厂商发布为准，后续版本须重新核对。
- 先进封装不改变权重容量（案例二）；HBM 的具体容量与带宽数字须按目标加速器的数据表核对，本篇未引用任何一款加速器的 HBM 容量。

## 考核

1. 为什么说“3nm”只是代号？答：TSMC N3 仍用 FinFET，三星 3nm 用 GAA 的 MBCFET，同一代号对应不同晶体管结构；节点名不对应统一的物理尺寸。
2. FinFET 与 GAA 在栅极包覆上有什么差别？答：FinFET 栅极包住鳍片三面，GAA（纳米片）栅极四面全包，静电控制更强。
3. CoWoS、SoIC、UCIe 各解决什么问题？答：CoWoS 是 2.5D 封装，把逻辑 die 与 HBM 并排放在中介层上；SoIC 是前端 3D 堆叠，die 垂直键合；UCIe 是 die-to-die 互连开放标准，让不同厂商 chiplet 互通。
4. die 面积翻倍时，按 Y = e^(−A × D0) 良率如何变化？答：变为原来的平方，Y(2A) = Y(A)^2；面积越大良率跌得越快，这是拆 chiplet 的动机之一。

## 已知边界

本教材不包含任何硬件实测与任何良率、缺陷密度、晶圆价格数值：Y = e^(−A × D0) 是常用模型原文照录的定性工具，不是本轮的测量；三星第二代 3nm 的“至多 50%/30%/35%”为厂商发布时的目标口径，非量产实测。HBM 的代际（HBM3/HBM3E）、具体容量与带宽、CoWoS 各变体的 interposer 尺寸上限、UCIe 1.x–3.x 各版本的速率细节未在本轮逐项核对原始规范，文中未引用。EUV 光刻、背面供电以外的制程步骤、具体产品的封装选型须按目标产品的数据表与厂商发布重新核对。
