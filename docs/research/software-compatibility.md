# RES-0033 软硬件兼容矩阵与部署证据

M3 候审；版本案例刻意冻结于历史文档，不称最新支持列表。来源 SRC-0347、SRC-0348、SRC-0349。

## 六层兼容检查
硬件架构与指令能力 → 主机架构/OS/内核 → 设备驱动与运行时 → 框架及算子 → 模型格式、量化与注意力 → 服务功能、通信及业务验收。任意一层未知不能用另一层满足替代。驱动展示的CUDA版本代表驱动支持能力，不等于当前应用安装的toolkit或容器运行时版本。

CUDA 12.9.0 release notes 给出的 Linux x86-64 CUDA 12.x minor compatibility 最低驱动525.60.13，是指定兼容机制的必要条件之一；并不保证新特性、PTX JIT、架构、实际容器及引擎均可运行。ROCm 7.0.0 兼容表明确列出 GPU 和 OS 组合；MI300A 支持的发行版列表不应外推到 RX 7900 XTX。vLLM 0.11.2 的 AMD 安装说明以 ROCm 6.3+、torch 2.8+ 为条件，仍须核对确切GPU、OS、wheel、模型及量化。

## 工程案例
客户提供某NVIDIA设备、Linux驱动525.50、CUDA12.x 应用，若按上述历史最低条件判断，驱动未达门槛；不要自动安装或升级。另一个驱动满足条件的客户仍应核对具体toolkit、设备架构、框架与应用。AMD组合若仅能确认GPU系列，而OS及驱动版本不明，结论为UNKNOWN而不是兼容。

## 采购与验收
配置矩阵逐行记录产品、架构、版本、来源、适用范围、官方说明与真实验证分别标注。以同一模型、同一业务数据和精度确认加载、正确性、流式接口、资源峰值及请求级时延。维护旧版本和回滚方案。未知与不支持分开；没有官方证据不等于一定不支持。

原始文档：[CUDA12.9](https://docs.nvidia.com/cuda/archive/12.9.0/cuda-toolkit-release-notes/index.html)、[ROCm7.0.0](https://rocm.docs.amd.com/en/docs-7.0.0/compatibility/compatibility-matrix.html)、[vLLM0.11.2](https://docs.vllm.ai/en/v0.11.2/getting_started/installation/gpu/)。