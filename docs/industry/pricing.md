# 可核验的价格资料（候审）

状态 M3。本页只收录带公开来源 URL 与核对日期的价格；没有公开来源
的价格一律不写。价格会过期：任何预算决策前须重新打开来源页核对
当日价。本页不是报价单，不构成采购承诺。

## 价格记录规则

每条价格必须同时记录：SKU/配置、地区、币种、税费口径、计费单位、
报价日期、来源 URL。缺少可比配置的价格不得排序；不同币种、不同
税费口径、不同计费单位的价格不得直接比较。

- “按 GPU 小时”与“按实例小时”是两种计费单位：8 卡实例的
  实例小时价除以 8 才是单卡等效价，单卡等效价不是厂商的单独标价。
- 云厂商价格不含存储、网络流出、数据传输等附加费用，除非来源
  明确说明包含。
- API 价格不含缓存、批量、区域处理等附加费用时，须单独列出。

## GPU 云租赁价（按 GPU 小时，美元，不含税）

### Lambda（来源页直读，2026-12-09）

来源：Lambda GPU 云定价页，https://lambda.ai/pricing，
2026-12-09 直读。价格为按 GPU 小时，另加适用销售税/VAT/GST；
实例按分钟计费。

| 配置 | 显存/卡 | 价格/GPU 小时 |
|---|---|---|
| NVIDIA HGX B200 | 180GB | 7.69 |
| NVIDIA HGX H100 | 80GB | 4.59 |
| NVIDIA HGX A100 | 80GB | 3.19 |
| NVIDIA HGX A100 | 40GB | 1.99 |
| NVIDIA Tesla V100 | 16GB | 0.79 |

1-Click Clusters（B200，2 周–1 年租期）：16 卡 9.86、64 卡 9.36、
256 卡以上 8.87 美元/GPU 小时。注意集群价高于单实例价，
因为包含互联与预留容量；不要把两者直接比较。

### AWS EC2（AWS 价目，经第三方镜像核对）

来源：AWS EC2 按需价目；核对页
https://trucost.cloud/instances/ec2/us-east-1/p5.48xlarge
与 https://www.spheron.network/blog/aws-h100-pricing-2026/
（核对日期 2026-11-18 至 2026-12-07）。

| 实例 | 配置 | 地区 | 按需价/实例小时 |
|---|---|---|---|
| p5.48xlarge | 8×H100 SXM 80GB，192 vCPU，2TB 内存 | us-east-1，Linux | 55.04 |
| p5.4xlarge | 1×H100 SXM 80GB | us-east-1，Linux | 6.88 |

单卡等效价：55.04÷8 = 6.88 美元/GPU 小时（算术值，不是 AWS
的单独标价）。1 年期 EC2 节省计划（无预付）为 34.6752 美元/
实例小时（同一价目核对）。其他地区通常比 us-east-1 高 5%–15%。
p5e/p5en 机型未在标准定价页直接列出，须向 AWS 销售或控制台查询。

### Google Cloud TPU（Google Cloud 价目，经第三方核对）

来源：Google Cloud TPU 价目页；核对页
https://physicalailab.io/en/google-tpu-price-2026-ironwood-trillium-v5p-v5e-per-chip-hour/
（2026-12-04 核对）与
https://leanopstech.com/blog/google-cloud-tpu-pricing/
（2026-12-09 核对）。

| TPU | 美国区按需价/芯片小时 | 1 年承诺 | 3 年承诺 |
|---|---|---|---|
| v5e | 1.20 | 0.84 | 0.54 |
| Trillium（v6e） | 2.70 | 1.89 | 1.22 |
| v5p | 4.20 | 2.94 | 1.89 |
| Ironwood（TPU 7x） | 12.00 | 8.40 | 5.40 |

TPU 按芯片小时计费，只租不卖；费用在 TPU 节点处于 READY 状态时
计收；存储、数据传输等另计。v5p-8（8 芯片）按需价为
8×4.20 = 33.60 美元/小时。TPU 8t/8i 截至 2026-12-09 仍为
“即将推出”，价目表上无价格。

## API Token 价（按百万 Token，美元）

### OpenAI（来源页直读，2026-12-09）

来源：OpenAI API 定价页，
https://developers.openai.com/api/docs/pricing，2026-12-09 直读。

| 模型 | 输入/百万 | 输出/百万 | 缓存输入/百万 |
|---|---|---|---|
| gpt-6.2-sol | 2.00 | 10.00 | 0.10 |
| gpt-6.1-sol | 2.00 | 10.00 | 0.10 |
| gpt-6.2-astra | 8.00 | 40.00 | 0.40 |
| gpt-6-astra | 10.00 | 50.00 | 1.00 |
| chat-latest | 5.00 | 30.00 | 0.50 |

附加口径（同一价目页）：2026-03-05 及之后发布的模型，区域处理
（数据驻留）端点加收 10%；私有推理加收 40%。原记录提及2026-12-11退役，但相对2026-12-10仍是未来日期，且具体模型及接口范围需核对官方弃用公告。本页不据此断言已退役，也不使用旧价格进行新预算。

### Anthropic Claude（Anthropic 价目，经第三方核对）

来源：Anthropic 定价页 claude.com/pricing；核对页
https://underclassic.com/claude-api-pricing.html
（2026-12-08 复核）与
https://reflektlab.ai/blog/claude-api-pricing/
（2026-12-07 核对）。

| 模型 | 输入/百万 | 输出/百万 | 缓存读取/百万 |
|---|---|---|---|
| Haiku 5.5（提示 ≤10 万 Token） | 0.10 | 0.50 | 0.01 |
| Haiku 5.5（提示 >10 万 Token） | 0.50 | 2.50 | 0.05 |
| Sonnet 5.5 | 2.00 | 10.00 | 0.10 |
| Opus 5.5 | 4.00 | 20.00 | 0.20 |
| Fable 5.2 | 8.00 | 40.00 | 0.20 |

Batch API 为标准价的 50%。订阅计划（同一价目核对）：
Pro 20 美元/月（年付 17 美元/月）、Max 100 美元/月、
Ultra 200 美元/月、Team 标准席位 20–25 美元/席位/月；
订阅与 API 按 Token 计费是两套不同的购买方式，不要混算。

## 桌面 AI 整机价：DGX Spark 价格史

NVIDIA 未在其产品页公布 DGX Spark 128GB 机型的当前售价；
以下为经多家第三方报道核对的价格史，不是当日价：

| 日期 | 配置 | 价格（美元） | 来源性质 |
|---|---|---|---|
| 2025-10-15 | 128GB 创始版上市 | 3,999 | 多家第三方报道 |
| 2026-02-23 | 128GB 创始版建议价上调 | 4,699 | NVIDIA 开发者论坛帖子（经第三方报道） |
| 2026-10-02 | 64GB OEM 专供配置宣布 | 4,999 起 | NVIDIA 官方博客（经多家第三方报道） |
| 2026-10-23 | 64GB OEM 专供配置起售 | 4,999 起 | 同上；Acer、ASUS、Dell、Gigabyte、HP、MSI 专供 |
| 2026-10-03 | 128GB 机型市场价报道 | 约 6,950 | ServeTheHome 报道（经第三方引用） |

核对页：
https://explainx.ai/blog/nvidia-dgx-spark-4999-memory-cut-october-2026、
https://www.layer3labs.io/guides/dgx-spark-explained、
https://www.aquanode.io/blog/nvidia-dgx-spark-guide。
64GB 配置为 OEM 专供，无创始版；64GB 机型单机支持约 100B 参数
模型，128GB 机型约 200B（NVIDIA 官方口径，经第三方报道）。
购买前须向 OEM 或渠道实时询价，不得以本页历史价下单。

## 演示算例（以本页核实价为输入，非报价）

以下算例只演示口径；输入价以核对日期为准，过期须重算。

- 8×H100 跑 100 小时：Lambda 8×4.59×100 = 3,672.00 美元；
  AWS p5.48xlarge 55.04×100 = 5,504.00 美元。两者差价包含
  实例配置、网络、存储与服务条款差异，不是单纯的“谁更便宜”。
- TPU v5p-8 跑 100 小时：8×4.20×100 = 3,360.00 美元
  （按需价，不含存储与传输）。
- API 输出 3,600 万 Token：gpt-6.2-sol 输出 36×10.00 = 360.00 美元；
  Sonnet 5.5 输出 36×10.00 = 360.00 美元（均未含输入 Token、
  缓存、批量折扣与区域附加费）。
- 单卡 H100 租赁三年（365 天×3×24 小时 = 26,280 小时，
  满负荷假设）：Lambda 4.59×26,280 = 120,625.20 美元；
  AWS p5.4xlarge 6.88×26,280 = 180,806.40 美元。
  满负荷假设不等于实际利用率；实际成本须乘以利用率并加上
  存储、网络、运维与停机成本。

## 未收录的价格

以下价格无公开来源，本页不写数字，列入缺口台账：

- NVIDIA H100/B200 单卡官方标价（NVIDIA 未公布单卡标价）。
- AMD MI300X/MI325X、Intel Gaudi 3、华为昇腾的单卡售价。
- 代工报价、CoWoS 封装报价、HBM 合同价。
- DGX Spark 128GB 当前实际成交价（NVIDIA 未公布）。
- 任何渠道商的口头报价（无公开来源 URL 的一律不收录）。

## 原始资料

- 新增来源：见 evidence-muse006-t5/sources-to-register.json
  （Lambda、OpenAI、Anthropic、TPU、AWS、DGX Spark 价格来源）。
- 商业方案与成本口径见 [企业 AI 工程解决方案库](../solutions/index.md)。

## 已知边界

- 价格有效期以天计；本页每条价格的核对日期即其有效期起点，
  决策前必须重新打开来源页核对。
- 本页不预测价格走势；DGX Spark 与 HBM 的价格波动与内存供给
  有关，见 [产业链与供应链](supply-chain.md)。
- 考核：任选本页两条价格，说明其计费单位、地区、税费口径、
  核对日期与来源，并指出为什么不能直接比较。


> 联合技术复核（2026-12-10）：修订上述口径与条件；本次为针对性技术复核，不等于逐条来源独立审核。

## 机器可读价格观察（2026-12-10）

新增 `data/industry-observations.json` 中9条发布者直接价格观察（Lambda 5条、Google Cloud TPU 4条）。运行 `python tools/industry_observations.py --as-of 2026-12-10` 查看完整原始来源与新鲜度状态。Lambda 地域未按行注明，Google TPU按明确地域记录且税费未知；不能因币种相同就直接比较GPU小时与芯片小时。内部复核周期暂设7天，非商家有效期，报价有效期未知时保留null。新数据不覆盖旧历史证据，也不承诺可购买、可用库存或最终成本。

Google Cloud原始地区费率入口：[Cloud TPU pricing](https://cloud.google.com/tpu/pricing)（SRC-0390）；Lambda原始入口：[Lambda pricing](https://lambda.ai/pricing)（SRC-0311，已观察跳转至lambda.com）。
