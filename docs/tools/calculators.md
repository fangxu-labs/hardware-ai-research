# 模型权重容量与 KV Cache 计算器（MUSE-001 独立设计）

状态：已测试的工具（`tools/capacity.py`，17 个单测全过），不是部署可行性判定。
实现：纯标准库，无网络，不读取模型权重。命令行见文末。

## 1. 权重容量

### 公式

$$W = P \times b \times (1 + m)$$

- $P$：权重文件实际存储的参数量。MoE 用**总参数量**，不是每 token 激活量。
- $b$：每参数存储字节数：FP32 4、BF16/FP16 2、FP8/INT8 1、INT4/NF4 0.5。
- $m$：量化元数据占比（scales / zero-points / 分组表），无量化时为 0，分组量化典型 0.005–0.03，必须显式给出，不能藏进 $b$。

### 单位（永不混用）

- GB = $10^9$ 字节（十进制，厂商与论文常用）。
- GiB = $2^{30}$ 字节（二进制，`nvidia-smi`、操作系统常用）。
- 换算：1 GiB = 1.0737 GB。70B INT4 = 35 GB = 32.60 GiB，二者是同一大小的不同写法。

### 适用范围

- Dense、MoE（总参数）、多模态语言模型（文本塔参数按上述公式，视觉塔另算再相加）。
- 不适用：未说明存储精度的参数量、稀疏剪枝后非零参数占比未知的模型、权重分片跨文件且有重复分片的情形（须先去重）。

### 误差

| 来源 | 量级 | 处理 |
|---|---|---|
| 量化元数据 | +0.5%–3% | 用 $m$ 显式计入 |
| tied embedding 重复计数 | 一份 embedding 大小 | 显式减去，见代码 `tied_embedding_params` |
| 配置参数量与文件实际参数量不一致 | 可达数 % | 以文件头 / `config.json` 实测为准，不以宣传数字为准 |
| 分片、索引、tokenizer 文件 | 通常 < 1% | 不计入 $W$，另列 |

### 测试用例（已跑通，见 `tools/test_capacity.py`）

| 用例 | 输入 | 期望 |
|---|---|---|
| 7B BF16 | 7e9 × 2 | 14 GB / 13.04 GiB |
| 70B INT4 | 70e9 × 0.5 | 35 GB / 32.60 GiB（与 `tools/index.md` 原例一致，单位已补） |
| 70B FP8 | 70e9 × 1 | 70 GB |
| Mixtral 8x7B | 总 46.7B BF16 | 93.4 GB（激活量 12.9B 在此公式中是错的） |
| INT4 + 2% 元数据 | 7B × 0.5 × 1.02 | 3.57 GB |

## 2. KV Cache

### 通用公式

$$KV = B \times S_{eff} \times L \times e \times b$$

- $B$：batch，并发序列数。
- $S_{eff}$：有效序列长，滑动窗口时 $S_{eff} = \min(S, window)$。
- $L$：层数。$b$：KV 元素存储字节数（BF16 2，FP8 1）。
- $e$：每 token 每层存储的元素数，**按架构不同**：

| 架构 | $e$ | 说明 |
|---|---|---|
| MHA | $2 \times d_{model}$ | K、V 各一份，$d_{model}$ = q_heads × head_dim |
| GQA | $2 \times n_{kv} \times d_{head}$ | 只存 KV 头 |
| MQA | $2 \times 1 \times d_{head}$ | GQA 在 $n_{kv}=1$ 的特例 |
| MLA | $d_{latent}$（无 ×2） | 只存一条压缩 latent 向量，不存 K、V 两份 |

MLA 是最容易算错的一项：DeepSeek MLA 每 token 每层存 latent 512 + RoPE key 64 = 576 个元素，不是 $2 \times 576$。

### 适用范围

- 解码期 KV Cache；预填充期同一公式按**已处理且保留**的
  token 数计：已处理并保留在缓存中的输入 token + 已保留的
  输出 token。只按“已生成长度”计是错的（MUSE-002，ChatGPT
  收口意见）；被逐出或被滑动窗口丢弃的 token 不计。
- GQA / MQA / MLA 须从 `config.json` 取 `num_key_value_heads`、`head_dim`、`kv_lora_rank` 等实测字段，不可按 q_heads 猜。
- 不适用：未公开注意力结构的闭源模型、带跨层共享 KV（如 Cross-Layer Attention）且共享系数未知的模型、KV 被卸载到 CPU/磁盘的情形（须另算传输）。

### 误差

| 来源 | 量级 | 处理 |
|---|---|---|
| PagedAttention 分块浪费 | 每序列最多浪费 block−1 个 token（block=16 时 ≤15） | 代码按最坏情况计入 |
| 分配器碎片、预留 | 5%–15% | `paging_overhead_fraction` 显式计入 |
| 前缀缓存共享 | 可省整段共享前缀 | 按共享后的独立 token 数计，不按名义 batch 计 |
| KV 量化（FP8 KV） | 减半 | 改 $b$，不改结构公式 |
| Chunked prefill /  speculative decoding | 临时 KV 波动 | 按峰值时刻计，不按均值计 |

### 测试用例（已跑通）

| 用例 | 输入 | 期望 |
|---|---|---|
| Llama-3-70B GQA | L80, kv8, head128, BF16, B16, S4096 | 每 token 327,680 B；总量 21.47 GB / 20 GiB |
| MHA 参照 | L32, d4096, BF16, B8, S8192 | 每 token 524,288 B；总量 32 GiB |
| GQA/MHA 同模型对比 | kv8 vs kv32 | GQA 为 MHA 的 1/4 |
| DeepSeek MLA | L61, latent576, BF16, B32, S8192 | 每 token 70,272 B；总量 18,421,383,168 B |
| 滑动窗口 | S32768, window4096 | 按 S=4096 计 |
| PagedAttention | block16, B4, S100 | 最多浪费 60 token |
| 最大 batch | 上述 Llama 配置，20 GiB 预算，S4096 | 16（1,000,000,000 B 预算时为 0，即一条都装不下） |

## 3. 组合足迹与“不能判定”规则

$$Total = W + KV + Activations + RuntimeReserve$$

- 权重 alone 能装进显存 ≠ 能部署。`deployment_verdict()` 只给 weights-only 结论，且返回值里写明警告。
- 部署判定必须用 `total_footprint()`，四项分开列，任何一项未知时结论写“未知”，不写“可行”。
- 典型 RuntimeReserve：CUDA context + 框架约 1–2 GB，碎片另计。

## 4. 命令行

```bash
python tools/capacity.py weights --params 70000000000 --dtype int4
python tools/capacity.py kv --layers 80 --family gqa --q-heads 64 \
  --kv-heads 8 --head-dim 128 --batch 16 --seq-len 4096
python tools/capacity.py maxbatch --layers 80 --family gqa --q-heads 64 \
  --kv-heads 8 --head-dim 128 --seq-len 32768 --sliding-window 4096 \
  --kv-budget-bytes 21474836480
python -m unittest discover -s tools -v
```

## 5. 浏览器版（MUSE-002，无后端）

`tools/browser/capacity.html`（站内路径 `tools/browser/capacity.html`）
是同一计算器的浏览器实现：无后端、无网络请求，全部计算在本页
`capacity.js` 中完成。共享用例见
`tools/browser/consistency.json`（由 Python 生成），Node 校验
`node tools/browser/test_consistency.js` 须全过；Python 侧测试
`tools/test_browser_consistency.py` 还会校验该用例文件是否过期、
页面是否引用本地 JS、以及 `mkdocs build` 是否把工具原样发布到
`site/tools/browser/`。两边打印的 GB/GiB 数字相同（均为
round-half-up 到 4 位小数，见 `capacity.py::_round4`）。

## 6. MUSE-002 修订（ChatGPT 收口，Issue #1 评论 7508291681）

- `tied_embedding_params`：负值拒收；超过 `params` 拒收。
- `sliding_window`：负值拒收（旧版会算出负 KV）；0 表示无窗口。
- GQA：须提供 `q_heads`；要求 `1 <= kv_heads <= q_heads` 且
  `q_heads % kv_heads == 0`（每组 KV 头服务的 query 头数相等）。
  MHA 要求 `kv_heads == q_heads`；MQA 要求 `kv_heads == 1`。
- `max_batch_for_kv`：与 `kv_bytes` 共用同一 per-sequence 成本
  （滑动窗口 + 分页浪费 + 开销比例），旧版只用原始 `seq_len`
  会高估可行 batch。新增 `maxbatch` 子命令；输入错误时 CLI
  以 exit 2 + 一行信息退出，不打印 traceback。
- 原始 17 个测试保留（期望值不变；4 处补上真实模型的
  `q_heads`），新增 `tools/test_capacity_boundaries.py` 23 个
  测试：负向输入与跨函数一致性（`kv_bytes` vs `max_batch`、
  库函数 vs CLI）。
