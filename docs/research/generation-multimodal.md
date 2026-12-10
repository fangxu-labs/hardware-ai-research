# RES-0042 生成采样、多模态表征与评估统计

M3 候审。知识点 K08-04、K08-05、K08-06。本篇为原创工程解释、计算情景及验收练习；来源仅核验公开入口及有关摘录，不声称全文独立审核，不引用未测性能。

## 采样不是知识质量开关
生成模型输出logits，温度T>0时可用softmax(z/T)得到概率；较低T通常集中分布，较高T趋于平坦。greedy选最大值；top-k保留有限候选，top-p按概率累计阈值截断；对保留候选重新归一。不同框架组合顺序与停止规则需冻结。概率[0.5,0.3,0.15,0.05]、top-p=0.8的理想数学例保留前两项，归一为[0.625,0.375]；实际浮点、边界实现和采样配置可能变化。seed不是跨硬件完全可复现的保证。

## 多模态
CLIP以图像与文本编码器学习共享表示，通过配对监督进行对比学习；它不是原生生成式视觉语言模型的等价物。视觉输入常被切分、编码、投影到语言模型可接收的表示。假设224×224图像、16×16非重叠patch，则14×14=196个patch；不计CLS或其他特殊token。实际动态分辨率、合并、裁剪和投影决定输入长度与缓存账。不能从图像像素直接推断某模型token数。

## 质量与不确定性
固定任务集与留出集分离，防止评测数据泄漏。评价任务准确性、格式、拒答、权限、成本和延迟；不同任务比例会改变总体均值。若合成A组100题80对、B组100题85对，5个百分点差异不是自动显著；同题对照应保留配对结果。独立近似正态的重复样本均值置信区间可按均值±t×s/√n；假设n=5，均值12ms、样本标准差2ms，t约2.776，区间约[9.52,14.48]ms。它是均值估计的不确定性，不是请求p95的范围；样本相关或分布异常时需另选方法。

## 练习
384×384、16×16 patch得到576个patch；若视觉编码器再合并4个为一个，理论144个，不含特殊token，需实际模型确认。给出固定采样参数、同一数据和评分器的评测方案；将失败案例及不确定性保留，不挑最好一轮。

## 原始资料入口

- SRC-0365：[Hugging Face Transformers Generation](https://huggingface.co/docs/transformers/v4.56.0/en/main_classes/text_generation)（4.56.0）
- SRC-0366：[Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/abs/2103.00020)（2021 paper entry）
- SRC-0367：[NIST Confidence Limits for the Mean](https://itl.nist.gov/div898/handbook/eda/section3/eda352.htm)（handbook; observed 2026-12-10）
- 已登记 SRC-0011，见 [来源台账](../sources.md)。
