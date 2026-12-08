# RES-0003 注意力变体与 KV Cache：MHA → MQA → GQA → MLA

状态：M3 候审教材，未独立审核、未实测。所有数字要么由本仓库计算器算出（命令见“计算案例”），要么引自下列原始资料；未引用的数字一律不写。

原始资料：

- Ainslie 等，《GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints》，arXiv:2305.13245v3（2023-05-22 提交，2023-12-23 修订）：把已有的 MHA 检查点用原预训练算力的 5% 提升训练（uptraining）为 MQA/GQA；GQA 用介于 1 与查询头数之间的 KV 头数，质量接近 MHA、速度接近 MQA。论文表 1（T5-XXL，8 块 TPUv4）：MHA 每样本 1.51 秒、7 项基准平均 47.2；GQA-8 每样本 0.28 秒、平均 47.1（约 5.4 倍，质量差 0.1）。
- Shazeer，《Fast Transformer Decoding: One Write-Head is All You Need》，arXiv:1911.02150（2019）：MQA 只用一个 KV 头，解码大幅加速但质量下降。
- DeepSeek-AI 等，《DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model》，arXiv:2405.04434v5（2024-05-07 提交，2024-06-19 修订）：236B 总参数、每 token 激活 21B、128K 上下文；MLA 把 KV 压缩进潜向量；相对 DeepSeek 67B，训练成本省 42.5%、KV Cache 减少 93.3%、最大生成吞吐为 5.76 倍。论文 §3.1.2：60 层、128 个注意力头、每头维度 128、KV 压缩维度 d_c=512、查询压缩维度 1536、解耦 RoPE 每头维度 64。
- Dao 等，FlashAttention，arXiv:2205.14135（已入 registry，SRC-0012）：注意力计算本身可分块重算以减少 HBM 读写，与 KV Cache 压缩互补，不改变 KV Cache 体积。

## 学习目标

理解 KV Cache 是解码时的第二笔内存流量（第一笔是权重）；能按注意力变体算出每 token 的 KV 体积与长上下文总账；能说出 GQA 与 MLA 各自压缩了什么、付出了什么。前置：RES-0001、容量计算器文档。

## 原理

在全注意力、无额外缓存复用且 Dense 完整读权重的简化解码模型中，每步读权重及所需历史 K/V；滑动窗口、缓存命中、稀疏注意力和 MoE 会改变流量。对 batch=1、序列长 S 的请求，KV 流量约为每 token KV 体积 × S。MHA 每 token 每层存 2 × H × d 个元素（K 与 V 各一份）；GQA 把 KV 头数从 H 降到 G，体积缩小 H/G 倍；MQA 是 G=1 的特例；MLA 不存 K/V 本身，只存一个压缩潜向量（DeepSeek-V2 为 d_c=512 加解耦 RoPE 键 64，共 576 个元素），解码时再由潜向量重建 K/V——省的是**存储与读取**，其计算实现可能通过矩阵吸收等方式避免显式重建完整 K/V；不能仅凭论文推断所有 MHA 检查点都无法转换为 MLA。

本仓库计算器的口径：MHA/GQA/MQA 每 token 每层元素数 = 2 × kv_heads × head_dim；MLA 每 token 每层元素数 = latent_dim（调用者负责填入完整存储元素数，例如 DeepSeek-V2 的 576 = 512 + 64）。

## 计算案例（由本仓库计算器算出，非硬件实测）

命令（在仓库根目录，Python 3.12）：

```bash
python -c "
import sys; sys.path.insert(0, 'tools')
from capacity import *
for fam, kv in [('mha', 64), ('gqa', 8)]:
    s = KVSpec(layers=80, family=fam, q_heads=64, kv_heads=kv, head_dim=128, dtype='bf16')
    print(fam, 'per-token', kv_bytes_per_token(s), 'B; batch16 seq4096', kv_bytes(s, seq_len=4096, batch=16)['bytes'] / 1e9, 'GB')
s = KVSpec(layers=60, family='mla', latent_dim=576, dtype='bf16')
print('MLA-DeepSeek-V2 per-token', kv_bytes_per_token(s), 'B; batch16 seq4096', kv_bytes(s, seq_len=4096, batch=16)['bytes'] / 1e9, 'GB')"
```

结果（BF16，2 字节/元素）：

| 变体（80 层，64 查询头，d=128） | 每 token | batch 16 × 4096 token |
|---|---|---|
| MHA（64 KV 头） | 2,621,440 B | 171.80 GB |
| GQA-8（8 KV 头） | 327,680 B | 21.47 GB |
| MLA（DeepSeek-V2：60 层，latent 576） | 69,120 B | 4.53 GB |

GQA-8 相对 MHA 缩小恰好 8 倍（= 64/8）。MLA 相对同形状 MHA（128 头，60 层：每 token 3,932,160 B）缩小到 1.76%，即减少 98.2%——注意这与论文报告的 93.3% 不是同一比较：93.3% 是 DeepSeek-V2 相对 DeepSeek 67B 的整模型 KV 减少，两个模型结构不同，不能混用。

工程含义：长上下文下 KV 经常比权重更大。80 层 MHA 模型、batch 16、4K 上下文，KV 要 171.80 GB——超过单卡显存，batch 根本开不起来；换 GQA-8 后 21.47 GB，batch 才有空间。选模型时先看 `num_key_value_heads`，再看上下文长度。

## 工程价值

- 读模型卡三秒判断法：`num_attention_heads` 与 `num_key_value_heads` 之比就是 KV 相对 MHA 的缩小倍数；MLA 模型看 latent 维度。
- 选型器里 KV 决定 `max_batch`：权重装得下 ≠ 能跑大 batch，KV 才是长上下文的瓶颈。
- 迁移注意：GQA 可由 MHA 检查点提升训练得到（5% 算力，论文结论）；MLA 涉及模型结构与权重转换，不能直接把 MHA 的 KV 参数改成 MLA；具体转换或继续训练路线需单独验证。

## 考核

1. 80 层、64 查询头、d=128、BF16 的 MHA 模型，每 token KV 多少字节？GQA-8 呢？答：2,621,440 B；327,680 B。
2. GQA-8 相对 MHA 缩小几倍？依据是什么？答：8 倍，KV 头数 64→8。
3. MLA 压缩的是什么？DeepSeek-V2 每 token 每层存多少元素？答：把 K/V 压缩进潜向量再加解耦 RoPE 键；576 个元素（512 + 64）。
4. 论文的 93.3% 与本教材算的 98.2% 为什么不同？答：比较对象不同——93.3% 是 DeepSeek-V2 相对 DeepSeek 67B 的整模型减少；98.2% 是相对同形状 MHA 的每 token 减少。

## 已知边界

本教材不包含任何硬件实测：GQA 的 0.28 秒/样本是论文在 8 块 TPUv4 上的 T5-XXL 数字，不是 GPU 推理速度；DeepSeek-V2 的 5.76 倍吞吐是论文相对 DeepSeek 67B 的最大生成吞吐，不是相对同规模模型的加速比；FlashAttention 减少的是注意力计算的 HBM 读写，不减少 KV Cache 体积，两者不要混为一谈。

资料索引：SRC-0025、SRC-0026、SRC-0027。论文表格精确数值由 Muse 报告已核对；本轮 ChatGPT 仅独立核验摘要及版本，尚未复核原表。
