# 硬件产品档案（M3 候审）

下表为原厂标称值，不是实测。GB 与 GB/s 采用厂商显示的十进制口径作比较；真正可用字节以设备核验为准。整机统一内存和独立加速卡内存不能直接等价。不同精度、稀疏性、功耗及软件支持不作排名。

| 产品 | 类型 | 内存 GB | 内存类型 | 标称带宽 GB/s | 来源 |
|---|---|---:|---|---:|---|
| NVIDIA DGX Spark (GB10) | 整机共享 | 128 | LPDDR5x | 273 | [SRC-0028](https://docs.nvidia.com/dgx/dgx-spark/hardware.html) |
| NVIDIA H100 SXM | 单加速卡专用 | 80 | HBM3 | 3350 | [SRC-0032](https://docs.nvidia.com/reference-architectures/hgx-ai-factory-h100-h200-b200/components) |
| NVIDIA H200 SXM | 单加速卡专用 | 141 | HBM3e | 4800 | [SRC-0032](https://docs.nvidia.com/reference-architectures/hgx-ai-factory-h100-h200-b200/components) |
| NVIDIA B200 SXM | 单加速卡专用 | 180 | HBM3e | 8000 | [SRC-0032](https://docs.nvidia.com/reference-architectures/hgx-ai-factory-h100-h200-b200/components) |
| AMD Instinct MI300X | 单加速卡专用 | 192 | HBM3 | 5300 | [SRC-0033](https://www.amd.com/en/products/accelerators/instinct/mi300/mi300x.html) |
| AMD Radeon RX 7900 XTX | 单加速卡专用 | 24 | GDDR6 | 960 | [SRC-0034](https://www.amd.com/en/products/graphics/desktops/radeon/7000-series/amd-radeon-rx-7900xtx.html) |
| Intel Gaudi 3 accelerator | 单加速卡专用 | 128 | HBM2e | 3700 | [SRC-0035](https://www.intel.com/content/www/us/en/newsroom/news/vision-2024-gaudi-3-ai-accelerator.html) |

- NVIDIA DGX Spark (GB10)：统一内存为整机共享，不是专用 GPU 显存
- NVIDIA H100 SXM：仅 SXM 80GB 规格，不混用 PCIe 或 NVL
- NVIDIA H200 SXM：仅 SXM，非八卡总量
- NVIDIA B200 SXM：带宽为最高值，非实测
- AMD Instinct MI300X：厂商标称峰值，未核验真实负载
- AMD Radeon RX 7900 XTX：物理标称带宽；不采用厂商 3500 GB/s effective bandwidth
- Intel Gaudi 3 accelerator：架构通用内存规格；板型、功耗及接口待独立核验

结构化数据：仓库 data/hardware/catalog.json。CPU、独立 NPU、国产产品与历史版本缺口继续研究。
