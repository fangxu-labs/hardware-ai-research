# MUSE-004 独立评审：EXP-001 v2、硬件/模型数据库、五篇教材与创新方向

状态：MUSE-004 候审交付，未合并 main、未发布网站、未操作真实设备。

基线：P1 已合并 main（`befc364`）；本分支基于 `fbc7868`（与 `befc364` 树内容完全一致，diff 0 行），PR #8（ChatGPT P2-R01，`85b823a`）未合并。

## 任务一：EXP-001 实验协议重构（v2）

重构原因（ChatGPT P1-R04 指出的四处缺陷）：safetensors 与 GGUF 格式混用、GPU 卸载未确认、并发请求指标不明确、manifest 不完整。

- 协议全文重写：`docs/research/experiment-dgx-spark-001.md`。指标术语先定义再测量：TTFT（v2 不测量，需请求级工具）、TPOT（引擎内，由 `avg_ns / n_gen` 导出）、总吞吐、提示词处理吞吐、表观权重吞吐（导出值，**不是实测带宽**）、实测内存带宽（不在 v2 中）。
- 只读预检 `scripts/experiments/dgx-spark-001/precheck_v2.py`：枚举 GGUF 文件并逐个算 SHA256 与量化标签，safetensors 明确标为 llama.cpp 不可加载；`llama-bench --list-devices` 只列设备、不加载模型。
- 包装器 `scripts/experiments/dgx-spark-001/run_bench_v2.py`：冻结命令 `llama-bench -p 512 -n 128 -r 5 -o json -ngl <冻结值>`；校验 JSON 字段、模型文件名与字节数与预检一致；重复样本标准差超均值 20% 判失败；manifest 含每分片 SHA256 与原始输出存档。
- 模拟夹具 `mock_llama_bench.py` + 两份 fixture（ok 值取自 llama-bench README 自身的 CSV 示例，已标注不是 DGX Spark 结果）；12 个新测试覆盖成功、缺字段、空输出、引擎失败、预检无 GPU 行为。
- 关键口径核对（llama-bench README 原文）：`avg_ns` 是单次测试总耗时（纳秒），不是每 token 时间——pp 512、7285.68 tokens/s 时 avg_ns 为 70,285,660（= 512/7285.68 秒）；TPOT 须由 avg_ns / n_gen 导出。
- 旧执行入口 `run_decode_bench.py` 保持锁定，回归测试 `tools/test_experiment_guard.py` 继续通过。

## 任务二：硬件与模型数据库

### 硬件：`data/hardware.json`，21 条（整合复核后由 22 条减为 21 条）

- 覆盖：NVIDIA 6、AMD 4、Intel 3、Apple 2、Ampere 1、国产 5（华为、寒武纪、壁仞、摩尔线程、龙芯）；类别 gpu 10、cpu 5、accelerator 4、soc 2。
- 与 PR #8 去重：删除 H100 SXM、H200、B200、GB10/DGX Spark、MI300X、Gaudi 3 六条（PR #8 的第 7 条 RX 7900 XTX 从未在本库清单中）；按 CPU 体系、国产生态、历史硬件三个优先方向补入 V100、M4、Xeon 6 6980P、EPYC 9965、Altra Q80-30、3A6000。去重后与 PR #8 无重叠（校验脚本强制）。
- 整合复核的三处处理：① HW-0021 DCU Z100 删除——0 条来源、全部规格字段 null，海光官网无 Z100 产品页，本轮另行搜索只得到第三方汇编，按规则不采用；② HW-0022 3A6000 发布日期来源更换为北京市科委页面（2023-11-29），确认 2023-11-28 发布会发布；③ HW-0012 Max 1550 算力 839 TFLOPS 保留并保留“待 ARK 复核”标注——推导依据为 Intel oneAPI 优化指南，1.6 GHz 值多家二手汇编一致但本轮未能直接打开 ARK 页面核对。
- 其余抽查：A100 2039、L40S 864、RTX 4090 1008、T4 320、V100 900、MI325X 6000、MI250X 3200、MI210 1600、Gaudi 2 2450、M4 Max 546、M4 120、MTT S4000 768 GB/s 均与厂商公开规格一致。
- 已知缺口：HW-0017 Ascend 910B 与 HW-0019 BR100 全部规格字段为 null（厂商无公开数据表，仅各有一条厂商来源佐证产品存在）；Max 1550 带宽留空（未由 8192 位 × 速率推导）；CPU 带宽一律只记厂商明确给出的 GB/s 数字。

### 模型：`data/models.json`，14 条

- 覆盖：Dense 9、MoE 5；注意力 GQA 9、MLA 3、MHA 1、MQA 1；仅 1 个 null 字段（Falcon-7B-Instruct 的上下文长度）。
- 核对方法：逐个取 Hugging Face 官方 config.json 与 safetensors 参数计数；Llama-3.1-8B 等三个 config 在 HF 上 401 受限，改用 Meta 官方 `llama-models` 仓库与论文原文核对（本轮复现了该 401）；KV 每 token 均由本仓库计算器算出，未手算。
- 抽查：Mistral-7B-Instruct-v0.3 的配置逐项与 HF 官方 config.json 一致；Gemma-2-9B 的 head_dim 256 为显式值（≠ hidden/heads），已正确处理。
- 与 PR #8 的重叠：Qwen2.5-7B-Instruct、Qwen2.5-72B-Instruct、DeepSeek-V2 三条与 PR #8 同版本——独立核对的另一套 schema，保留待后续按模型版本去重统一编号；校验脚本对此只报警告、不报错。
- 未解决：DeepSeek-V3/R1 存量参数 684.49B 与论文 671B 的出入（原因未知）；Gemma-2 论文总数与 HF 计数差 458,752 参数（原因未知）；DeepSeek-R1 的 37B 激活参数继承自 V3（R1 论文未单独给出）。

## 任务三：五篇教材与独立创新方向

- RES-0006 GPU 微架构、RES-0007 HBM/GDDR/LPDDR、RES-0008 Dense 与 MoE、RES-0009 PCIe/NVLink/RDMA、RES-0010 Prefill/Decode 与连续批处理，全部 M3 候审。编号已按补充通知后移一位（RES-0005 为 ChatGPT 的容量预算教材）。
- 复核：RES-0008 全文已读，来源、计算器输出、手工 Roofline（7.70/12.54/20.90 ms）与选择器拒绝对 MoE 建模的报错原文均与仓库一致；选择器 S3 场景直接跑过（DGX Spark、7B BF16、SLO 60 ms → UNDECIDABLE，51.28/73.26 ms）。
- 创新方向 `innovation-measurement-gap.md`：解码时延的流量分解测量协议（TPOT ≈ W/B_eff + batch×seq×k/B_eff + c，H1–H3 可证伪、K1–K3 终止标准）。与 MUSE-003 的带宽感知批处理准入不同：那个回答“接不接新请求”，这个回答“时延由什么组成”。提案算术已手工复算：Qwen BF16 权重项 55.79 ms、KV 项每 seq token 0.21 µs、seq 1024→8192 只涨约 1.5 ms；70B MHA 的 KV 项约 78 ms、斜率差约 46 倍。
- 未验证项已从正文略去或明确标注（见 `evidence-muse004/teaching-verification.log` 第 3 节）。

## 校验脚本与 CI

- 新增 `scripts/check_catalogs.py`：校验两个 JSON 可解析、数量 ≥20/≥10、ID 唯一、license 均为 link-only、每条记录至少一条来源、硬件不与 PR #8 重名；模型与 PR #8 同版本只报警告。脚本已随本 PR 提交并在本地通过（见下文）。
- `check.yml` 的一步新增（`python scripts/check_catalogs.py`）**未随本 PR 提交**：Muse 的 GitHub App 无 `workflow` 权限，API 写入 `.github/workflows/` 返回 403（与 MUSE-001 同一限制）。该行在本地分支 `muse-004/p2-research` 的 commit `96a0421` 中已改好，需 ChatGPT 或所有者以有权限的方式补入，否则 CI 不会运行新校验。

## 测试证据（2026-12-08，Python 3.12.3）

- Python 测试：67/67 通过（55 基线 + 12 新增 EXP-001 v2 测试）。
- Node JS↔Python 一致性：PASS。Registry 31/12 PASS。一致性守卫 PASS（4 条 rolling WARN 未变）。
- `scripts/check_catalogs.py`：PASS（21 硬件、14 模型，3 条模型与 PR #8 同版本警告）。
- `mkdocs build --strict`：通过（新增 10 个导航页）。

## 未完成事项

- 未合并 main、未发布网站、未操作真实设备；PR #8 未合并，本 PR 的 base 为 main。
- EXP-001 v2 未在真实 DGX Spark 上执行；五篇教材与两项创新方向均为候审，未实测。
- 模型库 3 条与 PR #8 同版本，待后续按模型版本去重统一编号。
- 硬件库国产两条（910B、BR100）几乎全空；Max 1550 算力与 3A6000 之外的个别字段仍待厂商资料复核（见硬件数据库文档“已知缺口”）。
- Registry 许可字段、Zensical 切换、Pages 正式部署等 P1 遗留项仍未闭合（不在本轮范围内）。
