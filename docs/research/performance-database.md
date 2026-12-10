# RES-0044 性能数据库与公开基准比较

M3候审；外部发布者报告，非方序实测。固定MLPerf Inference v5.1提交 5ea4f62ef62536e6bf4d78a9b440fb9035ddfb4a，直接核对四套系统原始结果表，仅登记必要事实数值及证据链接。Llama2-70B-99、Closed，Server/Offline分别存储。

| 提交者 | 系统加速器 | 数量 | Server tokens/s | Offline tokens/s |
|---|---|---:|---:|---:|
| Cisco | NVIDIA H100 SXM 80GB | 32 | 122274 | 124879 |
| AMD | AMD MI300X 192GB | 8 | 24593.8 | 27803.9 |
| AMD | AMD MI325X 256GB | 8 | 32027.6 | 34520.4 |
| NVIDIA | NVIDIA B200 SXM 180GB | 8 | 99123 | 101527 |

## 比较边界
同一benchmark、版本、division、scenario、unit才允许比较报告系统吞吐；仍需核对数量、主机、精度、引擎、拓扑及服务约束。即使同为8卡，也不是受控硬件因果实验。禁止将总吞吐倒数当单请求TPOT，不用TDP估算实测功耗。实际完整日志及规则仍待独立审核。

## 研究和验收
本地实验单独存储模型权重哈希、软件、硬件、负载、原始输出、授权和失败证据。外部报告不升级为本项目E4/E5。公开结果8条四个系统，本项目真实设备记录0。运行 `python tools/benchmark_catalog.py` 校验来源。K11-05已具备外部数据库候选产品，但真实跨设备验证仍未闭合；K11-06功耗和质量未获本地实测。

[查询固定版本原始报告](../tools/browser/benchmarks.html)。来源 SRC-0371、SRC-0372、SRC-0373、SRC-0374，见[资料索引](../sources.md)。