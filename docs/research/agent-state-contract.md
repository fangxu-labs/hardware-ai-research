# RES-0066 Agent状态机、工具边界与可恢复执行

状态 M3 候审。主学科 K10；先修：[已有基础教材](ai-agents.md)。本章使用原创推导和合成算例，不声称执行真实硬件实验或通过独立审核。

## 基础：关键概念

Agent系统的核心不是增加智能体数量，而是明确任务输入、工具权限、可观察状态与结果责任。工具调用产生真实外部副作用时，网络重试不能默认安全。

## 进阶：模型、公式与前提

状态机以任务ID关联计划、工具请求、可核验结果和最终交付。对只读动作可重试，对写入使用提供者支持的幂等键或先查询实际结果；不自行假设所有工具幂等。

## 工程：完整 worked example

合成任务先查资料、再生成候选文档、最后提交到独立分支。若提交已成功但响应丢失，先按预期SHA或任务标识核对，不直接重复提交或覆盖其他分支。

## 科研：可证伪练习与验收

绘制成功、失败、超时、权限拒绝、工具返回不可信内容的状态迁移；用可审计记录明确何处人工批准，不创建额外常驻调度框架。

提交计算过程、原始输入、单位、可观察结果、至少一个反例或失效条件，并区分假设与已核验事实。评分：概念20、推导30、工程过程30、证据与限制20。真实设备、数据或部署另行授权。

## 原始阅读入口

- [SRC-0018 Model Context Protocol Specification](https://modelcontextprotocol.io/specification/2025-11-25)（登记版本：2025-11-25）
- [SRC-0305 ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)（登记版本：arXiv:2210.03629v3）
- [SRC-0350 OWASP Prompt Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)（登记版本：rolling; observed 2026-12-10）

上述引用为既有注册表记录；本章不是来源全文复现，逐章独立复核仍待完成。
