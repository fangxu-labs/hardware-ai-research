# RES-0008 Dense 与 MoE 的参数、计算和内存开销

状态：M3 候审教材，未独立审核、未实测。所有数字要么由本仓库计算器算出（命令见“计算案例”），要么引自下列原始资料；未引用的数字一律不写。

原始资料：

- Fedus、Zoph、Shazeer，《Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity》，arXiv:2101.03961v3（2022-06-16，摘要 2026-12-08 阅读）：MoE 对每个输入选择不同的参数，稀疏激活、参数量极大但计算成本恒定；Switch 简化路由、降低通信与计算成本，首次用 bfloat16 训练大稀疏模型；基于 T5-Base/Large 的模型在相同计算资源下预训练速度最高提升 7 倍；万亿参数模型在 C4 上预训练，相对 T5-XXL 加速 4 倍。
- DeepSeek，《DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model》，arXiv:2405.04434v5（2024-06-19）：236B 总参数、每 token 激活 21B、128K 上下文；MLA + DeepSeekMoE；相对 DeepSeek 67B，KV 缓存减少 93.3%、最大生成吞吐提升 5.76 倍、训练成本降低 42.5%；预训练 8.1T token。
- Mistral AI，Mixtral 8x7B 发布说明（2023-12-11）与模型文档（docs.mistral.ai/models/mixtral-8x7b-0-1，2026-12-08 阅读）：8 个专家、每 token 路由到其中 2 个；发布说明给总参数 46.7B、激活 12.9B；文档页四舍五入为 47B / 13B；Apache 2.0 开源；上下文 32K。
- Qwen，Qwen2.5-7B-Instruct config.json（huggingface.co/Qwen/Qwen2.5-7B-Instruct，提交 d1e200fcf95ef0d4326873ddf63e5562d5f1fdbb，SRC-0029）：28 层、28 个 Q 头、4 个 KV 头、隐藏维度 3584、最大上下文 32768、BF16、词表 152064；safetensors 索引总大小 15,231,233,024 字节。

## 学习目标

能区分总参数、激活参数、每 token 计算量三者的关系；能算出 MoE 模型的权重体积（按总参数）与解码流量（按激活参数，batch=1 时）；能说出为什么 batch 增大时 MoE 的流量优势会缩水；能判断一个 MoE 模型单卡装不装得下、以及 KV 在其中占多大头。前置：RES-0002（量化）、RES-0003（注意力与 KV）、RES-0006（GPU 微架构）。

## 原理

Dense 模型每 token 用全部参数：总参数 = 激活参数，权重体积与计算量都由同一个数决定。MoE 把前馈层换成一组专家（expert），每 token 由路由器（router）选其中少数几个（如 8 选 2）计算：总参数是全部专家之和，激活参数只是被选中的专家加共享部分。Switch 论文的摘要把这一点写成一句话：稀疏激活、参数量极大、但计算成本恒定。

三个账要分开算，因为它们由不同的参数数决定：

- **容量账由总参数决定**。权重文件存的是全部专家，推理时整份权重必须在显存里（或能被换入）。46.7B 的 Mixtral BF16 是 93.4 GB，不是 25.8 GB；236B 的 DeepSeek-V2 BF16 是 472 GB，不是 42 GB。把激活参数当容量算，单卡选型会错一个数量级。
- **计算账由激活参数决定**（batch=1 时）。每 token 的矩阵乘法只发生在被选中的专家上，FLOPs/token ≈ 2 × 激活参数。Mixtral 每 token 约 2 × 12.9B = 25.8 GFLOP，相对同等总参数的 Dense 模型省约 3.6 倍。
- **流量账由激活参数决定，但只在 batch=1 时成立**。解码每步要读被选中专家的权重；batch 增大后，不同序列可能路由到不同专家，一步之内被触及的专家集合扩大，流量向总参数靠拢。8 选 2 的模型在 batch=16 时，一步最多触及全部 8 个专家，可能减少权重流量优势，但取决于路由分布、专家重用与实际缓存。这是 MoE 推理最容易算错的地方：激活参数只提供特定完整读取假设下的流量估算，不是实测定值。

KV 账与路由无关，只与注意力结构有关：Mixtral 用 GQA（8 个 KV 头），DeepSeek-V2 用 MLA（每 token 每层只存 576 个元素的压缩隐向量），两者都把 KV 压到 MHA 的零头。KV 的计算见案例二。

路由本身有代价：负载不均时某个专家分到远超平均的 token，成为瓶颈；训练要加负载均衡手段，推理要处理专家切换的调度。Switch 论文摘要明确把“复杂性、通信成本与训练不稳定性”列为 MoE 迟迟难以普及的原因，Switch 的贡献正是简化路由、降低通信与计算成本。

## 计算案例

### 案例一：权重体积——容量看总参数（由本仓库计算器算出）

```bash
python3 tools/capacity.py weights --params 46700000000 --dtype bf16
# {"bytes": 93400000000, "GB": 93.4, ...}
python3 tools/capacity.py weights --params 12900000000 --dtype bf16
# {"bytes": 25800000000, "GB": 25.8, ...}
python3 tools/capacity.py weights --params 236000000000 --dtype bf16
# {"bytes": 472000000000, "GB": 472.0, ...}
python3 tools/capacity.py weights --params 21000000000 --dtype bf16
# {"bytes": 42000000000, "GB": 42.0, ...}
```

| 模型 | 总参数 | 激活参数/ token | BF16 总重 | BF16 激活权重 |
|---|---|---|---|---|
| Mixtral 8x7B | 46.7B | 12.9B | 93.4 GB | 25.8 GB |
| DeepSeek-V2 | 236B | 21B | 472.0 GB | 42.0 GB |
| Dense 70B（对照） | 70B | 70B | 140.0 GB | 140.0 GB |

结论：Mixtral BF16 总重 93.4 GB，单块 80 GB 卡装不下；FP8 总重 46.7 GB（计算器 `weights --params 46700000000 --dtype fp8` 结果）才装得下。DeepSeek-V2 BF16 472 GB 需要多卡或量化（FP8 总重 236 GB，计算器结果），与其 42 GB 的激活权重无关。

### 案例二：KV 体积——注意力结构决定，与路由无关（由本仓库计算器算出）

```bash
python3 tools/capacity.py kv --layers 32 --family gqa --kv-heads 8 --q-heads 32 --head-dim 128 --dtype bf16 --batch 16 --seq-len 4096
# {"bytes": 8589934592, "GB": 8.5899, "per_token_bytes": 131072, ...}
python3 tools/capacity.py kv --layers 60 --family mla --latent-dim 576 --dtype bf16 --batch 16 --seq-len 4096
# {"bytes": 4529848320, "GB": 4.5298, "per_token_bytes": 69120, ...}
python3 tools/capacity.py kv --layers 80 --family mha --kv-heads 64 --q-heads 64 --head-dim 128 --dtype bf16 --batch 16 --seq-len 4096
# {"bytes": 171798691840, "GB": 171.7987, "per_token_bytes": 2621440, ...}
python3 tools/capacity.py kv --layers 28 --family gqa --kv-heads 4 --q-heads 28 --head-dim 128 --dtype bf16 --batch 16 --seq-len 4096
# {"bytes": 3758096384, "GB": 3.7581, "per_token_bytes": 57344, ...}
```

batch=16、序列 4096、BF16 时：Mixtral（GQA-8，32 层）KV 8.59 GB，每 token 131,072 字节；DeepSeek-V2（MLA，60 层）KV 4.53 GB，每 token 69,120 字节；70B 风格 MHA（64 头，80 层）KV 171.80 GB，每 token 2,621,440 字节；Qwen2.5-7B（GQA-4，28 层）KV 3.76 GB，每 token 57,344 字节。MLA 的 KV 只有同规模 MHA 的约 1/38——这是 DeepSeek-V2 论文“KV 减少 93.3%”的同类机制在另一基线上的体现，两个百分比的基线不同（论文相对 DeepSeek 67B，本处相对 70B 风格 MHA），不得混用。

### 案例三：解码时延下界——batch=1 时看激活权重（手工 Roofline 计算，选择器拒绝对 MoE 建模）

本仓库选择器只支持 Dense 同步解码，`model_family="moe"` 会抛错（本轮实测：`ValueError: selector supports dense synchronous decode only; MoE requires a separate active-parameter and traffic model`）。因此 MoE 的时延下界用与选择器相同的 Roofline 思路手工计算：batch=1 时 TPOT ≥ 激活权重字节 ÷ 带宽。

- Mixtral，H100 SXM（3.35 TB/s）：25.8 GB ÷ 3.35 TB/s = 7.70 ms/token。
- DeepSeek-V2，H100 SXM：42.0 GB ÷ 3.35 TB/s = 12.54 ms/token。
- Dense 70B FP8 对照（选择器 S2 实测）：70 GB ÷ 3.35 TB/s = 20.90 ms/token，与选择器输出的 `tpot_bound_ms_peak: 20.9` 一致——手工算法与选择器同口径。

三点提醒：其一，这是**下界**，只计激活权重流量，不计 KV、算子与调度开销；其二，batch 增大时流量向总参数靠拢，上界随之恶化，batch=16 的 Mixtral 若触及全部专家，一步流量可达 93.4 GB 量级；其三，DeepSeek-V2 的 12.54 ms 只在“每 token 只读 21B 激活权重”的假设下成立，共享专家与路由开销未计入。

### 案例四：负载不均的算术（示例算术，非论文数字）

1024 个 token、8 个专家、每 token 选 1 个专家，平均每专家 128 个 token。若路由器把 80% 的 token（819 个）送给同一个专家，该专家的负载是平均值的 6.4 倍，其余专家空转——这一步的耗时由最忙的专家决定。这就是路由负载均衡要解决的问题；具体均衡算法（容量因子、辅助损失）因实现而异，本篇不引未经核对的公式。

## 工程价值

- 容量、计算、流量三本账分开算：容量看总参数，batch=1 的计算与流量看激活参数，大 batch 的流量要按“一步触及的专家集合”重算。
- 选型检查单：MoE 模型先问总重装不装得下，再问激活权重对应的时延下界，最后问 batch 增大后的流量退化与 KV 占比。只看激活参数做容量决策是典型错误。
- KV 是 MoE 的第二战场：MLA/GQA 把 KV 压下来之后，长上下文的瓶颈才回到权重流量；反之 MHA 的 MoE 模型 KV 可能比权重更早撑爆显存（案例二的 171.80 GB）。
- 论文数字要对基线：DeepSeek-V2 的“KV −93.3%”“吞吐 5.76×”“训练成本 −42.5%”都是相对 DeepSeek 67B 的，不是相对一切 Dense 模型；Switch 的“7×”是相对同等计算资源的 T5-Base/Large 预训练速度。

## 考核

1. Mixtral 8x7B BF16 总重多少？激活权重多少？单块 80 GB 卡装得下吗？答：总重 93.4 GB，激活权重 25.8 GB；装不下，因为容量由总参数决定。
2. batch=16、序列 4096 时，Mixtral、DeepSeek-V2、70B 风格 MHA 的 KV 各是多少？答：8.59 GB、4.53 GB、171.80 GB。
3. 为什么 batch 增大时 MoE 的流量优势会缩水？答：不同序列路由到不同专家，一步内被触及的专家集合扩大，流量向总参数靠拢。
4. 选择器能直接评估 MoE 模型吗？答：不能，只支持 Dense 同步解码，`model_family="moe"` 会抛错；本篇案例三因此用同一 Roofline 思路手工计算。

## 已知边界

本教材不包含任何硬件实测：全部时延是带宽下界，不是实测 TPOT；Switch 的 7× 与 DeepSeek-V2 的 5.76× 是论文在各自硬件与工作负载上的测量结果，不是本仓库的复现。Mixtral 的 46.7B/12.9B 取自发布说明，Mistral 文档页四舍五入为 47B/13B，两处数字的舍入口径不同，未深究。Switch-C 的 1.6T 参数/2048 专家、专家容量因子与辅助损失公式未在本轮重读论文正文（arXiv PDF 本轮无法拉取），文中未引用。Qwen2.5-7B 的 7,615,616,512 参数总数引自其 config 与 safetensors 索引（计算器 BF16 结果 15,231,233,024 字节，与索引总大小逐字节一致），但“7B”这一简称与精确参数数的换算关系见 RES-0004。

资料索引：SRC-0027（DeepSeek-V2）、SRC-0029（Qwen2.5-7B-Instruct config）。
