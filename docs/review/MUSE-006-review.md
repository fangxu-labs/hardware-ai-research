# MUSE-006 独立验收报告：整体研究中心综合建设与验收

**结论：有条件通过（CONDITIONAL PASS）**

**基线**：PR #13（`integration/p2-full-center`，open draft，未合并），固定提交 `bcbe883ea98b3ea1d8af50092480f669ad9ff50b`，base 为 `main`（`befc364`）。
**本轮头提交**：PR #17（`muse-006/integration`，base `integration/p2-full-center`），第一集成提交 `3ba6d9dba432cc90bb7ac6a3321c418caee0afbd`；浏览器复核后的三项小修复另成后续提交（见 PR）。本地整合提交由 T1–T5 五个 lane 提交 cherry-pick 而成，另加主整合提交（来源登记、导航、公式标记、进度更新与三处校验修复）。
**云端验收**：run `48202863949`（PR #13，`bcbe883`），经浏览器实读确认为 **Success**：工作流 `Knowledge and site checks`，24 秒，全部步骤通过，仅 1 条 Node.js 20 废弃警告。
**状态**：本报告为独立验收记录；全部内容仍为 M3 候审，待 ChatGPT 收口、所有者审批。未合并 main、未发布 V0.1.0、未部署网站、未执行真实设备实验、未新增费用。Gemini 继续暂停。

## 一、完成成果（对照六项任务）

### 任务一：知识体系全面建设（T1，commit `1b468cf`，33 文件）
- 20 篇教材 RES-0001–RES-0020 全部独立审核：14 篇通过，6 篇发现错误并已修复（见第四节）。
- 53 个硬件身份、31 个模型档案已核验：KV 重算 27/27 通过（3 条架构全 null 无法重算）；硬件抽查 14 条中 11 条全一致、1 条部分一致、2 条全 null 但 null 有依据；无记录值与来源矛盾。
- 闭合 MUSE-005 遗留缺口 4 项：BR100 填入 Hot Chips 34 厂商演示文稿规格（有效规格档案 50→**51**）；Qwen3-235B 以 2507 公开替代入库为 MDL-0031（94 层、4096、64/4 头、262144 上下文，KV 192,512 B/token 已复算；params_total_b 与 revision 留 null）；DeepSeek 系 index 成因确定（index ≈ 参数数×2 字节，FP8 参数按 BF16 宽度计，分片和差值 0.026%）；Kimi-K2“约 2 倍”前提已证伪（差值 0.0017%）；GLM-4.5 反向异常确认（index = 参数数本身）。
- 新增 8 篇教材 RES-0021–RES-0028（基础数学、计算机体系结构、操作系统、存储、服务器与数据中心、AI 安全、RAG、Agent，共 541 行），**全部待独立审核**。
- 新增分层知识点体系与量化缺口台账 `docs/research/knowledge-gap-ledger.md`：K01–K12 逐学科量化，不计算覆盖率百分比（治理规定学科索引尚非完整细分目录，无分母，不得倒算）。最薄学科：K05（1 来源）、K02（5 来源）、K04（5 来源）、K08（3 来源）。
- Registry 新增 SRC-0302–SRC-0310（9 条）。

### 任务二：学习学院完整验收（T2，commit `1e26c95`，11 文件）
- 7 门课逐课审核（难度/顺序/深度/参考答案）：难度定位全部准确；顺序上 L02、L04 有缺口已修补；深度达标；参考答案全部用 `tools/capacity.py` 或 Python 独立复算通过。
- 修复 7 处问题（见第四节），含两处题干缺失推导条件、一处约数未标注、一处答案过泛、一处阅读与目标不匹配、一处缺先修关系说明。
- 新增 21 道练习、7 个真实案例、7 份能力考核说明；新增 `docs/academy/assessment.md`（难度矩阵、先修图、缺口台账 G1–G9）。
- 七门课仍为 M3 候审；教学效果未经真实学习者试用。

### 任务三：工具及网站产品验收（T3，commit `0487b17`，11 文件）
- 新增硬件对比工具（`compare.html`/`compare.js`，2–4 硬件并排比较 + 派生行）与模型硬件适配工具（`fit.html`，输出权重/KV/激活/预留/总足迹/余量/最大 batch，结论 FITS / DOES_NOT_FIT / UNKNOWN，另有 TPOT Roofline 下界）。
- 新增 Node 测试 `tools/browser/test_compare.js`（17 项，全部通过），含手算锚点：Qwen2.5-7B BF16 batch16 seq4096 在 A100 上 FITS（权重 15,240,000,000 B、KV 3,758,096,384 B、总计 20,998,096,384 B、最大 batch 267）；DeepSeek-V3 在 T4 上 DOES_NOT_FIT；Llama-4（无 KV 数据）与 DGX Spark（共享内存）均为 UNKNOWN 且说明原因。
- 容量/TCO/能耗/网络公式逐项手算核对；JS 与 Python 逐行一致；3425 条内链 0 缺失；移动端三页加 560px 断点。
- 五项检查结论：中文搜索（MkDocs tinyseg 切分有误切，如“注意力机制”→“注意/力机/制”；目录为纯子串匹配，硬件 0/53、模型 0/30 含中文字符，属数据缺中文别名，不是检索实现 bug）；数学公式未渲染（见第五节第 6 项）；导航与跳转静态验证通过；异常输入纯函数层全部测试覆盖，DOM 层仅代码复核。

### 任务四：研究与实验体系（T4，commit `5114273`，13 文件）
- EXP-001 v2 缺口 G1–G6 **结构已闭合，证据仍需真实设备**：manifest v2 区分 `ngl_requested`/`ngl_actual`/来源/未验证原因；预检按分片分组并报告 complete/missing；包装器运行前核对全部分片字节数与 SHA256；manifest 补齐预检引用、环境、退出码、原始输出/stderr 文件 SHA256、执行人、墙钟时长；ngl/pp/tg 一致性、GGUF 魔数、预检 tool/version 校验；通过的运行写 `performance.json`，失败只写 manifest。
- 新增 `docs/research/experiment-standards.md`（140 行）、`docs/research/reproducibility-guide.md`（129 行）、`data/experiment-manifest.schema.json`（584 行，draft 2020-12，schema 自检通过）。
- 模拟验证覆盖成功、缺失字段、空输出、引擎失败、超时（mock 睡 120 秒，包装器 `--timeout 1` 杀死）、样本不稳定（stddev/mean 0.494 > 0.20）、ngl 不一致、offload-log 等场景；新增 31 个测试，全套 106/106 通过。
- 协议状态仍为 **BLOCKED / 未执行 / 未实测**；旧入口 `run_decode_bench.py` 保持 BLOCKED，未恢复执行。加载日志 offload 行解析正则为占位模式，未经真实 llama.cpp 日志核对。

### 任务五：产业商业与社区生态（T5，commit `912e4bf`，17 文件）
- 新增产业研究 5 篇（全球厂商、产业链与供应链、产品生命周期、软件生态、可核验的价格资料，共 1,311 行中的大部）与社区文档 2 篇（贡献流程、知识纠错机制，含 P0/P1/P2 分级与处理时限目标，明确标注为管理目标、不是服务承诺）。
- 3 个企业方案扩充为完整方案（SOL-0001 内部知识问答、SOL-0002 多设备分片、SOL-0003 三年成本决策），每方案含背景、架构、容量计算、成本口径、风险、验收标准、回退方案、未知项、复核记录；算术全部复核通过。
- 价格资料：Lambda 与 OpenAI 定价页由 T5 直读、由我独立打开来源页复核一致（Lambda B200 $7.69、H100 $4.59、A100 80GB $3.19；OpenAI gpt-6.2-sol $2/$10、gpt-6.2-astra $8/$40、区域 +10%、私有推理 +40%）；AWS/TPU/Anthropic 价格为多家第三方核对记录互相印证，未直读厂商原文（已在来源 access 字段如实注明）。无公开来源的价格一律未写。
- 24 条新来源已由主整合登记为 SRC-0311–SRC-0334（类型 `third-party` 按 schema 映射为 `industry`，见第四节）。

### 任务六：整体项目验收（主整合）
- 五路成果 cherry-pick 合并（85 文件，+8532/−144，相对 `bcbe883`），无冲突；加上主整合提交后合计 91 文件，+9574/−162。
- 主整合另做：登记 T5 的 24 条来源并同步 sources.md 与知识表；补 mkdocs 导航 22 条（T1 9 条、T2 1 条、T4 2 条、T5 10 条）；加数学公式标记（见第五节第 6 项）；更新 `docs/progress.md` 与 `CHANGELOG.md`；修复三处校验失败（见第四节）。
- 本报告即整体验收结论。

## 二、验证证据（全部实测，非声明）

本地验证（2026-12-09，Python 3.12.3，Node v24，整合后最终状态）：

- Python 测试：**106/106 通过**（基线 75 + T4 新增 31）。
- `check_registry.py`：PASS（**334 条**，12 学科）。
- `check_consistency.py`：PASS（registry、sources.md、知识表一致，334 条）。
- `check_catalogs.py`：PASS（硬件 46+7、有效规格身份 51、模型 31+3）。
- `check_unified_catalog.py`：PASS（53 硬件身份、31 模型身份）。
- `check_completion_assets.py`：PASS（工作包证据路径、硬件/模型状态、七门课结构）。
- `check_catalog_snapshot.py`：PASS（浏览器目录快照与 canonical 数据一致）。
- Node：`test_consistency.js` PASS；`test_planning.js` PASS；`test_compare.js` PASS（17 项）。
- `maintenance_report.py`：运行通过，来源 334 条。
- `mkdocs build --strict`：通过，**83 页**（基线 58 + T1 9 + T2 1 + T3 2 + T4 2 + T5 10 + 本报告 1）。
- `precheck_v2.py`：本机无 GPU 时正确 blocked（退出码 2），不写文件。

云端验证：run `48202863949`（PR #13，`bcbe883`）经浏览器实读确认为 Success，全部步骤通过，仅 Node.js 20 废弃警告。本轮新头提交的云端运行待 PR 创建后由 CI 触发，届时须另行核对（本报告不预先声称通过）。

真实浏览器验证（2026-12-09，raw.githack 渲染镜像，基线 `bcbe883`，只读）：
- `capacity.html`：7B BF16 权重 14,000,000,000 B、MHA KV 171,798,691,840 B、组合 187,798,691,840 B；仅改 70B 后组合 313,798,691,840 B；MHA 头数不匹配时正确报错。全部数字经我独立复算一致。
- `catalog.html`：默认匹配 53 条；搜 H100 出 2 条；搜中文“英伟达”0 条（数据缺中文别名，见第五节第 5 项）。
- `planning.html`：默认值自建三年总成本 371,318.4、外部 252、自建每百万输出 token 10,314.4、外部 7；全部数字经我独立复算一致。

真实浏览器复核（2026-12-09 10:52–10:55 CST，raw.githack 渲染镜像，新头提交 `3ba6d9db`，只读；完整记录见 `evidence-muse006-browser/browser-verification-3ba6d9db.log`）：
- `compare.html`：H100 SXM / A100 80GB / RTX 4090 对比表正常渲染，含派生行；无效选择（1 项、5 项）正确报错并清空表格。逐格数字以 Node 直跑 `compareHardware`（同一快照、同一选择）为准：内存 [80,80,24]、带宽 [3350,2039,1008] 最高均为 H100 SXM；FP16 [—,312,330]、BF16 [—,312,330]、FP8 [—,—,661]、INT8 [—,624,661] 最高均为 RTX 4090；TDP [—,400,450] 最低 A100；带宽/TDP [—,5.0975,2.24]、BF16/TDP [—,0.78,0.7333] 最高 A100。浏览器回读的逐格转录与直算结果存在多处出入（▲ 为 CSS 伪元素，文本抽取易错位；另把 H100 SXM 的真实规格值读入了 null 字段），未采信。H100 SXM 除内存/带宽外算力与 TDP 均为 null，属数据缺失而非工具错误。
- `fit.html`：Qwen2.5-7B BF16 batch16 seq4096 在 A100 上 FITS，总足迹 20,998,096,384 B、最大 batch 267、TPOT 上限 7.47 ms，与 T3 手算锚点完全一致；DeepSeek-V3 在 T4 上 DOES_NOT_FIT；Llama-4-Scout UNKNOWN。
- `capacity.html` 回归：组合 187,798,691,840 B、fits=false，与预期完全一致；无效输入正确报错。
- `catalog.html`：类型资料下“索引标签”186 条；“量化”各类型均为 0 条；硬件默认 53 条。
- `planning.html`：默认结果与独立复算一致；币种仍未标注（见第五节第 9 项）；链路传输预算按钮未测试。
- 360px 真实渲染未验证（浏览器视口固定 1920px）；源码核对：五页均有 viewport meta 与 560px 断点，未发现必然导致横向溢出的样式，compare 表在 360px 下 4 硬件对比会被压窄。
- 导航：工具索引页已列出 compare/fit 链接，相对路径可达。

## 三、八大领域逐项评估（实际交付能力，不以数量代替完成率）

权重为 `docs/progress.md` 的建议值，尚未批准；以下评估只说能力状态，不倒算百分比。

1. **战略与治理**：基线已批准；本轮未改许可与战略，AGENTS.md 规则得到遵守；逐源许可仍绝大多数为 NOASSERTION/pending，link-only 不等于转载授权。能力：治理框架可用，版权台账仍为待核验状态。
2. **平台与自动化**：本地全套校验与云端基线运行均通过；发现程序与手动工作流已编写但尚未真实运行；`check.yml` 接入 `test_compare.js` 的改动待特权方应用（见第五节第 8 项）。能力：校验流水线可用，自动化发现未实证。
3. **全球知识**：20/28 篇教材已独立审核，6 处错误已修复；新增 8 篇待审核；缺口台账已量化；K05（1 来源）仍最薄，K02/K04 各 5 来源。能力：核心教材可复核使用，新增教材与薄弱学科仍待审核。
4. **学习与考核**：7 门课已审计且答案全部复算，7 处错误已修复，新增 21 练/7 案例/7 考核；无真实学习者试用、无自动判题、无动手实验环节。能力：课程内容可自学使用，教学效果未经验证。
5. **自主研究与实验**：协议结构缺口已闭合，标准、规范、schema 与 31 个新测试齐备；零真实设备证据，状态仍为 blocked。能力：可模拟验证、不可声称实测。
6. **工具与方案**：5 个浏览器工具均有 Node 测试；5 页已真实浏览器验证且数字复算一致（compare 逐格数字以 Node 直跑为准）；360px 真实渲染未验证；数学公式标记已加、渲染待定；目录中文检索缺中文别名。能力：计算类工具可用，公式排版与中文检索未达标。
7. **产业与商业**：5 篇产业研究、价格资料（部分直读核验、部分第三方印证）、3 个完整方案齐备；价格有效期以天计，决策前须重核；代工/CoWoS/HBM 合同价、部分单卡售价无公开来源，未写入。能力：可作研究参考，不可作采购报价依据。
8. **创新与社区**：贡献流程与纠错机制已建立（含分级与时限目标）；正式社区开放未授权；此前两项创新课题（带宽感知批处理准入、时延流量分解测量）保留为提案，未实测。本轮未新增创新课题宣称。

## 四、本轮发现并修复的错误（直接修复，不只列报告）

教材（T1）：
- RES-0009：Gaudi 2 vs MI300X 对比口径错配——MI300X 128 GB/s 是每链路带宽，单卡 7 链路聚合 896 GB/s，高于 Gaudi 2 整卡 300 GB/s，原文隐含结论相反，已改为聚合对聚合比较；H100 900 GB/s 注明 SXM 版。
- RES-0010：案例四判定标签错——batch=16 应为 INFEASIBLE--capacity（足迹 91.47 GB > 80 GB），batch=4 才是 INFEASIBLE--bound（足迹 75.37 GB，TPOT 20.90 ms > SLO 5 ms）；已补齐参数。两档判定经选择器实测复核。
- RES-0013：Intel 20A 加时效注——20A 后已取消产品化，18A 成为首个量产集成 PowerVia + RibbonFET 的节点。
- RES-0016：Gopher 数据量由反推 0.35T（1.25 token/参数）更正为论文 Table 1 实值 300B（1.07 token/参数）。
- RES-0017（实质错误）：GQA 下 v_proj 为 3584×512 而非 3584×3584；LoRA 可训参数总量 3,211,264 → **2,523,136**（约 2.5M，0.036% 按名义 7B 计），原值高估约 27%；显存明细 0.0064/0.0128/0.0257/14.0449 GB → 0.0050/0.0101/0.0202/**14.0353 GB**；r=16 时 6.4M → 5.0M。已由我独立复算：每层 q+v 为 90,112，×28 层 = 2,523,136。
- RES-0020：月成本 999.83 与三年总成本 35,993.76 的 $0.12 差额已注明——三年总成本按未四舍五入月成本 999.8267×36 计算；盈亏平衡点重算为 4,823,090,690 token/月、160,769,690 token/天。
- 口径披露：名义 7B（7,000,000,000 参数、BF16 14.0 GB）vs 真实 Qwen2.5-7B（7,615,616,512 参数、BF16 15.23 GB，高约 8.8%）的披露行已加入 RES-0012、0014、0015、0017、0019、0020；`/tmp/muse004-selector.py` 引用已全部消除，改为可运行的 `tools/selector.py` API 调用，均经实测复现。

课程（T2）：
- L02 单元 3 题干缺 KV 与预留条件（答案 21.758GB 无法推导），已补齐“KV 每 Token 57,344 字节、另计 4GB 运行时预留”（已复算：14 + 3.758096384 + 4 = 21.758096384 GB）。
- L04 综合项目题干缺模型形状（答案 KV 21.475GB 无法推导），已补齐“80 层、8 KV 头、128 维”（已复算：327,680 B/token × 65,536 = 21.47483648 GB）。
- L03 单元 3 答案“13B 激活参数”加注为约数（12.9B）；L06 单元 4 答案补具体实验规格（上下文 1024/2048/4096/8192、各 5 次重复、相对标准差超 20% 停下排查）；L07 单元 2 阅读改为企业选型与 TCO 教材；`index.md` 新增先修关系一节。

浏览器复核后修复（三项小修复，代码级验证：Node 测试 17/17 通过，中文报错经 Node 直跑验证，capacity 内联 JS 语法已校验；浏览器端复核待另行安排）：
- `compare.js` 报错文案改为中文（“至少选择 2 个硬件 / 最多选择 4 个硬件 / 未知的硬件或模型 id / 重复的 id”等，含 fitModel 校验文案），`test_compare.js` 断言同步更新。
- `fit.html` 模型下拉标签“模型（30 个）”改为“模型（31 个）”（MDL-0031 入库后未同步）。
- `capacity.html` 权重/KV 孤立报错时把组合结果区清回“—”，不再残留旧值。
- 未采信、不修复：浏览器称 fit 下拉简称选择报 `option_ambiguous`，页面代码中不存在该字符串，页面用原生 `<select>`，该报错为浏览器自动化自身的选项歧义提示，非页面缺陷；并列最高只标记首个（`bestIndex` 严格 `>`，单优胜者规则），属既定行为，未改。

整合时修复：
- BR100（HW-0019）：T1 填入规格后统一索引状态仍为 `existence-only`，致 `check_completion_assets.py` 失败；已改为 `candidate` 并补来源 SRC-0302（Hot Chips 34 厂商演示文稿）。
- `docs/tools/browser/catalog-data.js` 快照过期（T1 新增 MDL-0031 与 9 条来源后未同步）；已用 `check_catalog_snapshot.py --write` 重新生成，校验通过。
- `docs/tools/browser/compare-data.js` 快照过期（T1 数据变更后）；已用 `tools/browser/generate_compare_data.py` 重新生成（53 硬件、31 模型），新鲜度测试通过。
- `tools/browser/test_compare.js` 硬编码模型数 30 → 31（MDL-0031 新增所致，非放宽断言）。
- T5 来源登记：21 条 `type: third-party` 不在 schema 枚举内，按 schema 映射为 `industry`（access 字段保留第三方印证 provenance）；SRC-0323 的 URL 由 `http://` 改为 `https://`（同一 NotebookCheck 页面，schema 要求 `^https://`）；两处 focus 文案与 8 处 access 文案中的 `T5-SRC-xxx` 临时编号改为正式 SRC 编号（原编号会使 `check_consistency.py` 误认多余 ID，已修复并通过校验）。
- mkdocs 导航补 22 条；`docs/progress.md` 与 `CHANGELOG.md` 更新。

## 五、未闭合事项

1. RES-0021–RES-0028 八篇新教材待独立审核；RES-0002/0004/0014/0015/0017/0019 的个别细节仍未逐字核对（MXFP8 正文数字、Hot Chips 细节、CANN/HIP/Intel 文档引用、llama.cpp v0.9.0 行数、DPO/GRPO 正文对照、引擎版本号未固定），正文已自披露。
2. 5 条 Llama 模型 revision 待定（HF 429 未取回，未重试、未绕过）；MDL-0021/0022/0027 架构字段全 null；910B 全 null（二级数字互相冲突）；Max 1550 算力 839 TFLOPS 仍为推导值（无 Intel 官方页）；H100 PCIe 数据表仍为 Cisco 托管副本；模型统一索引 ID 未统一（MDL-0001/0002/0006 被 3 个 catalog 别名 ID 替代，实体未丢失，属既有设计，待 ChatGPT 定夺）；HW-0021 编号空缺（仅编号）。
3. 161 条 MUSE-005 新登记来源标题未逐页复核；本轮 24 条新来源中 21 条为第三方印证，未直读厂商原文。
4. EXP-001 v2：加载日志 offload 行解析正则为占位模式，未经真实 llama.cpp 日志核对；真实多分片 GGUF 模型未跑通；真实 `--help` SHA256 冻结值未登记；真实 ngl_actual 未知；阶段 C 并发、TTFT、实测内存带宽、功耗不在 v2 中。
5. 目录中文检索缺中文别名：硬件 0/53、模型 0/30 的记录含任何中文字符；搜“英伟达”0 命中。需在 catalog-index/快照处补中文别名数据，由 T1 或 ChatGPT 定夺。
6. 数学公式未渲染：`mkdocs.yml` 已加 `pymdownx.arithmatex`（generic），构建产物现为标准 `\(...\)`/`\[...\]` 标记；客户端渲染仍需 MathJax/KaTeX，是否引入 CDN 由治理定夺（离线原则），此前三处 `$$...$$` 仍显示为字面文本。
7. 新增 compare/fit 两页的真实浏览器复核已在新头提交 `3ba6d9db` 上完成（见第二节）；仍未验证：360px 真实渲染（仅源码核对）、planning 链路传输预算按钮；DOM 层异常输入的复核仅覆盖 capacity/compare/fit 的报错路径。
8. `check.yml` 接入 `node tools/browser/test_compare.js` 的改动无法经连接器推送（Muse GitHub App 无 workflow 权限，写 `.github/workflows/` 会返回 403），须由特权方应用。精确改动如下，待 ChatGPT/所有者应用：
   ```diff
         - run: node tools/browser/test_consistency.js
         - run: node tools/browser/test_planning.js
   +     - run: node tools/browser/test_compare.js
         - run: python scripts/check_completion_assets.py
   ```
9. 规划工具（planning.html）成本数字未标注币种单位：默认值电价 0.8（疑似人民币）与 token 单价美元混用，标注币种需先定口径，本轮未擅自标注。
10. 4 条早期 `rolling` 版本不可复现问题仍在（SRC-0005/0006/0007/0009 WARN）；Zensical 未迁移；Pages 未正式部署验收；V0.1.0 暂不发布（真实可复现实验一项仍缺）。
11. 课程缺口 G1–G9（见 `docs/academy/assessment.md`）：无 RAG/Agent/AI 安全/提示工程课、无数学基础课、无操作系统/存储/服务器基础课、七门课共用同一套评分模板、综合项目无满分样例、无自动判题路径、无动手实验环节、课程引用未标 registry 编号。其中 G1–G3、G7 需 T1 或后续轮次处理。
12. 价格有效期以天计（核对日期 2026-12-09），决策前须重核；DGX Spark 128GB 当前价、H100/B200 单卡标价、AMD/Intel/华为单卡售价、代工/CoWoS/HBM 合同价均无公开来源，未写入。

## 六、边界

未合并 main、未发布 V0.1.0、未部署网站、未执行真实设备实验、未新增费用。Gemini 继续暂停。待 ChatGPT 收口、所有者审批。
