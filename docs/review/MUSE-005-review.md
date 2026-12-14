# MUSE-005 独立验收报告（大批量知识建设）

状态：M3 候审交付，未独立审核、未实测。本报告由 Muse（Brio）独立撰写，
覆盖 2026-12-08 的 MUSE-005 整轮工作。基线为 PR #10 头
`b1e1a72bd849921073c06b1c8a94ba8fff150b8c`。未合并 main、未发布 V0.1.0、
未部署网站、未执行真实设备实验、未新增费用。Gemini 继续暂停。

> 草稿标记已清除：registry 与统一目录校验均已收口并复跑通过，见第五、六节。

## 结论

**有条件通过（CONDITIONAL PASS）**：三项目标数量全部达成，本地全套校验通过；
剩余条件见“未闭合事项”：三项门控模型的 config 仍需授权拉取、H100 PCIe 数据表
为 Cisco 托管的 NVIDIA 文档副本、Qwen3-235B-A22B 未收录。

## 一、基线核对（b1e1a72，2026-12-08）

- PR #10 open、未合并，head `b1e1a72`，42 文件。
- 本地复现：Python 测试 72/72；registry 126 条、12 学科；
  硬件 28 身份（26 有规格，910B/BR100 仅存在性）；模型 14 个；
  教材 RES-0001–0011 共 11 篇；`mkdocs build --strict` 通过（34 页）。

## 二、任务一：硬件数据库

- 新增 25 条（HW-0023..HW-0047），其中 24 条含数值规格；
  第 25 条 AWS Graviton4 只有非数值证据，不计入目标。
- 有效规格档案：26（既有）+ 24（新增）= **50 个，达标**。
- 覆盖：gpu 10、accelerator 8、cpu 5、soc 2；
  NVIDIA 7、Google 3、AWS 3、AMD 3、Intel 2、
  Apple/Fujitsu/Ampere/Meta/华为/摩尔线程/沐曦各 1。
- 记录口径：CPU 的 memory.size_gb 记厂商标称内存支持上限（notes 注明
  “最大值、系统配置决定”），独立显存记固定容量，整机共享内存在 notes
  说明 scope；三类口径不混淆。
- 组装修正：Xeon Max 9480 的 307.2 GB/s 与 AmpereOne 的 332.8 GB/s 为
  通道数×速率推导值，厂商未明确给出，已置 null；EPYC 9654 的 460.8 GB/s
  是 AMD 产品页明确写出的数字，保留。
- 稀疏/稠密：H100 PCIe 的 756.5/1513 TFLOPS 由数据表稀疏值折半（脚注
  "Shown with sparsity"），RTX 6000 Ada 的 FP8 728.5 由 1457.0 稀疏值折半；
  折半依据已写进 notes。
- 跳过 4 款（均只有存在性证据，不入库）：寒武纪 MLU590、燧原 邃思2.0、
  天数智芯 天垓100、百度昆仑芯 P800。
- 证据：`evidence-muse005-hw/hardware-verification.log`。

独立抽查（Muse 复核，与厂商官网直读一致）：
TPU v5p、MTT S2000、A10、MI100、EPYC 9654、MI300A、Ascend 910、
Trainium2、Inferentia2、RTX 6000 Ada、M3 Max。
另有 GLM-4.5 config 由 Muse 直接打开 HF config.json 核对：
92 层、96 查询头、8 KV 头、head_dim 128、hidden 5120、vocab 151552、
上下文 131072；KV = 2×92×8×128×2 = 376,832 B/token，与记录一致。

## 三、任务二：模型数据库

- 新增 16 条（MDL-0015..MDL-0030），data/models.json 达到 **30 条，达标**。
  Dense 18 / MoE 12；GQA 19、MLA 6、MHA 1、MQA 1；
  代码、推理、多模态、端侧均有覆盖。
- 冻结 11 条（MDL-0003/0004/0005/0007/0008/0009/0010/0011/0012/0013/0014）：
  每条补充 config 提交（40 位 oid，全值在 sources 内）与检查点字节数
  （index total_size 与分片求和双记），notes 内区分主参数、激活参数、
  辅助模块参数、检查点统计与实际文件字节数；除 sources 与 notes 外，
  其余 21 个字段逐值未动（Muse 逐条比对基线确认）。
- KV 独立重算：tools/capacity.py 对全部 27 条非空值逐条重算，27/27 一致。
- Gemma-3-27b-it（MDL-0029）：HF config 被门控（401，需登录），未强行拉取；
  架构改引 Google 官方 JAX 仓库 gemma/gm/nn/_gemma.py 的 Gemma3_27B：
  62 层、32 查询头、16 KV 头、head_dim 128、hidden 5376、vocab 262144、
  滑动窗口 1024、5:1 局部/全局交错；KV = 2×62×16×128×2 = 507,904 B/token，
  与记录一致。论文总数 27,433M 与 HF 计数 27,432,406,640 差 593,360，
  成因 unknown，已记入 notes。
- 证据：`evidence-muse005-md/models-verification.log`。

## 四、任务三：九篇教材 RES-0012–0020

共 861 行，每篇含状态行（M3 候审）、原始资料、学习目标、底层原理、
可验证公式、工程案例、适用边界、考核题、已知边界。

| 编号 | 文件 | 行数 | 原始资料数 |
|---|---|---|---|
| RES-0012 | cpu-instruction-sets.md | 99 | 5 |
| RES-0013 | semiconductor-process-packaging.md | 91 | 6 |
| RES-0014 | compute-ecosystems.md | 83 | 7 |
| RES-0015 | transformer-computation-source.md | 94 | 2 |
| RES-0016 | pretraining-distributed.md | 97 | 4 |
| RES-0017 | finetuning-rl.md | 100 | 5 |
| RES-0018 | parallelism-communication.md | 83 | 5 |
| RES-0019 | inference-engines.md | 109 | 4 |
| RES-0020 | enterprise-selection-tco.md | 105 | 仓库工具 + 前置口径 + 情景假设清单 |

Muse 独立复算：
- RES-0014 算术强度公式初稿写错（中间式应为 2÷b），已修正；
  修正后 BF16 时 1 FLOP/字节，与正文一致。
- RES-0015/0019 选择器：A100 上 7B BF16、batch=1/16 均为 SURVIVOR，
  峰值 6.87 ms、可达 9.81 ms（输入为 HW-0001 的 2039 GB/s，与正文一致）；
  H100 4.18/5.97 ms、成本 0.2073。
- RES-0016：Chinchilla 5.88×10²³ FLOPs、Adam 静态账 112/1120 GB、
  ZeRO-1 38.5 GB、LoRA 3,211,264 参数。
- RES-0018：环 all-reduce 24.5 GB、ZeRO 三阶段 31.41/16.64/1.88 GB、
  气泡率 87.5%/46.7%/17.9%。
- RES-0020：租赁三年 2,238.84 美元、购买三年 35,993.76 美元、
  盈亏平衡每日约 1.61 亿 token（69.4%）、高量情景购买便宜 8,783.04 美元；
  月成本 999.83 美元为未取整中间值算出，逐项复算一致。
- 口径统一：RES-0016 引 Megatron 论文为 v4，RES-0018 原引 v2，
  本轮已统一为 v4（2020-03-13 最后修订）。

## 五、任务四：联合质量复验

- 来源证据与许可证台账：本轮新增来源按 URL 去重后登记进
  sources/registry.json，共 169 条（SRC-0127–SRC-0295：硬件/模型来源
  161 条 + 教材引用的 8 篇 arXiv 论文）；registry 由 126 条增至 295 条。
  license 一律 NOASSERTION / pending / link-only，除 5 条按页面自身声明
  登记（DeepSeek-V3.1/V3.2 LICENSE 与 Phi-4 LICENSE 为 MIT，Kimi-K2 为
  Modified-MIT，MRL-0.1）。docs/sources.md 与 docs/knowledge/index.md
  已同步更新（K03 85、K09 172、K12 13 等 12 个学科计数均与 registry 一致）。
  data/catalog-index.json 的 25 条新硬件索引 source_ids 已回填；
  另补 16 条新模型索引（MDL-0015–MDL-0030，revision 取自各记录的
  config_commit，其中 5 条门控模型 revision 仍待定，见第七节第 13 项）。
  教材引用的其余非 arXiv 来源（厂商文档编号、llama.cpp 版本等）未以 URL
  形式登记，见第七节第 14 项。
- 校验脚本扩展：scripts/check_catalogs.py 现覆盖
  data/hardware/catalog.json 与 data/models/catalog.json 两文件：
  跨文件产品名/模型名去重、有效规格档案跨两文件计数（≥50）、
  模型 ≥30 条；原有单文件检查保留。
- 索引文档：docs/research/hardware-database.md 已更新为 46 条
  （新增 25 行、覆盖统计、MUSE-005 缺口 3 项）；
  docs/research/model-database.md 已由模型 lane 更新。
- 导航：mkdocs.yml 加入 RES-0012–0020 九篇与本报告。
- EXP-001 v2：未改动、未执行，只读预检与模拟夹具保持原状。
- 校验脚本扩展：scripts/check_catalogs.py 现覆盖
  data/hardware/catalog.json 与 data/models/catalog.json 两文件：
  跨文件产品名/模型名去重、有效规格档案跨两文件计数（≥50）、
  模型 ≥30 条；原有单文件检查保留。
- 导航：mkdocs.yml 加入 RES-0012–0020 九篇。
- EXP-001 v2：未改动、未执行，只读预检与模拟夹具保持原状。

## 六、集中验证（本地，2026-12-08，Python 3.12.3）

- Python 测试：72/72 通过。
- registry：PASS（295 条，12 学科）。
- 一致性守卫：PASS（4 条 rolling WARN 未变，SRC-0005/0006/0007/0009）。
- check_catalogs.py：PASS（硬件 46 + 7，模型 30 + 3，
  有效规格身份 50；3 条模型与 PR #8 同版本警告为预期内）。
- check_unified_catalog.py：PASS（53 硬件身份、30 模型身份）。
- Node 一致性：PASS。
- `mkdocs build --strict`：通过，44 页。

## 七、未闭合事项

1. Llama-4-Scout/Maverick 架构字段为空（8 个 null）：llama-models 仓库
   arch_args 为空，无 Meta 论文，HF config 401；需有授权的 HF config
   拉取补齐。
2. Mistral-Large-Instruct-2407 架构字段为空（9 个 null）：config/index 401；
   仓库双布局重复存放权重（102 文件，490 GB）。
3. Qwen3-235B-A22B-Instruct 未收录：仓库 gated，三次尝试全部 HTTP 401；
   候选替代 Qwen3-235B-A22B-Instruct-2507（94 层、128 专家、HF 总数
   235.09B、Apache-2.0）待定夺。
4. DeepSeek 系 / Kimi-K2 的 index metadata.total_size 约为实际文件字节的
   2 倍；GLM-4.5 的 index 值恰等于参数数本身，属错填；分片求和为准，
   两数均已双记，成因 unknown。
5. DeepSeek-V3/R1/V3.1 总数口径：论文 671B vs HF 684.49B（遗留）；
   V3.2 激活 37.0B 为谱系推导值，已标注。
6. Gemma-2 论文总数与 HF 计数差 458,752（遗留）；Gemma-3 差 593,360。
7. 3 条门控 index total_size 未核实（Llama-3.1-8B、Llama-3.3-70B、
   Gemma-2-9b-it，401）；OPT-6.7b 无 safetensors（2 个 .bin）；
   Falcon-7B 有 index 与 2 分片。
8. Llama-3.2-11B-Vision 视觉编码器参数数无法核实；Qwen2.5-VL-72B
   context 取 config 值 128000，README 称 32768 + YaRN，两种说法均已记录。
9. H100 PCIe 数据表引自 Cisco 托管的 NVIDIA 文档逐字副本，未找到
   NVIDIA 自家托管副本；RTX 6000 Ada 与 M3 Max 当时因 429/浏览器异常
   以官网检索文本核对，建议直读复核。
10. RES-0015：llama.cpp 逐层建图函数与 sampler 正文未读；RES-0017：
    DPO/GRPO 正文公式逐字对照未做；RES-0018：Megatron 全文 PDF 拉取失败
    只读摘要，“每层两次 all-reduce”未逐条核对，EP 无经论文核对的定量公式；
    RES-0019：vLLM/SGLang 版本号未固定，TensorRT-LLM 为 latest；
    RES-0020：未计入互联、存储、出口带宽、人力、机房、授权与冗余成本，
    只算单卡 Dense 同步解码。
11. 九篇教材与全部硬件/模型档案均为候审/候选，未实测；全部时延为
    带宽下界或选择器上界，不是实测 TPOT。
12. 3 条模型与 PR #8 同版本（Qwen2.5-7B/72B、DeepSeek-V2）为独立验证
    保留，后续按产品唯一标识、模型版本、原始来源 URL 去重统一编号。
13. 5 条新模型 revision 待定：MDL-0018/0019/0020（Llama-3.2 系列）与
    MDL-0021/0022（Llama-4 Scout/Maverick）的 HF config 被门控（401），
    记录中无 config_commit，统一索引中 revision_status 记为
    “release-name-only; revision pending”；需有授权的 HF config 拉取补齐。
14. 教材引用的非 arXiv 来源（Intel ISA 参考编号、TSMC 3DFabric 文档、
    CUDA/ROCm/CANN 官方文档、llama.cpp/vLLM 版本、NCCL 文档等）正文未给
    URL，未登记进 registry；8 篇 arXiv 论文已登记（SRC-0288–SRC-0295，
    标题经摘要页实读核对）。其余 161 条新登记标题取自引用记录，未逐页
    独立复核，access 字段已如实注明。
