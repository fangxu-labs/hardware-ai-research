# 企业基础设施产品目录

16 个身份，覆盖交换机、网卡/DPU、服务器、企业SSD、存储系统和光模块。与 GPU/CPU 容量选择器隔离，不把存储容量、端口带宽或主机DIMM当作GPU显存；厂商规格并非本项目实测。型号家族与具体订货SKU区别保留。

| ID | 产品 | 类型 | 核对字段 | 来源 | 边界 |
|---|---|---|---|---|---|
| INF-0001 | MikroTik CRS812-8DS-2DQ-2DDQ-RM | switch | ports=2×400G QSFP56-DD、2×200G QSFP56、8×50G SFP56、2×10G RJ45 | [SRC-0377](https://mikrotik.com/product/crs812_ddq) | 物理端口，不含拆分逻辑；不把管理端口计作400G |
| INF-0002 | NVIDIA SN5600 | switch | ports=64×800G OSFP；rack_u=2 | [SRC-0379](https://www.nvidia.com/en-us/networking/ethernet-switching0/) | 额外SFP28管理/辅助端口不计入主数据口；拆分模式另审 |
| INF-0003 | NVIDIA SN5400 | switch | ports=64×400G QSFP-DD；rack_u=2 | [SRC-0379](https://www.nvidia.com/en-us/networking/ethernet-switching0/) | 额外SFP28不计入主数据口；线缆、NOS与固件另审 |
| INF-0004 | NVIDIA SN4700 | switch | ports=32×400G QSFP-DD；rack_u=1 | [SRC-0379](https://www.nvidia.com/en-us/networking/ethernet-switching0/) | 主数据物理口 |
| INF-0005 | NVIDIA BlueField-3 B3140H | adapter | port_count=1；port_rate_gbps=400 | [SRC-0380](https://docs.nvidia.com/reference-architectures/hgx-ai-factory-h100-h200-b200/networking-hardware) | 参考架构中指定变体；具体订货号及PCIe拓扑待核验 |
| INF-0006 | NVIDIA BlueField-3 B3220 | adapter | port_count=2；port_rate_gbps=200 | [SRC-0380](https://docs.nvidia.com/reference-architectures/hgx-ai-factory-h100-h200-b200/networking-hardware) | 两个物理端口，不等于单流400G |
| INF-0007 | NVIDIA ConnectX-8 C8240 | adapter | port_count=2；port_rate_gbps=400 | [SRC-0380](https://docs.nvidia.com/reference-architectures/hgx-ai-factory-h100-h200-b200/networking-hardware) | 双端口并不证明单主机可持续800G；主机与负载限制另审 |
| INF-0008 | Dell PowerEdge R760 | server | rack_u=2；socket_count=2；dimm_slots=32 | [SRC-0381](https://www.dell.com/en-ie/shop/ipovw/poweredge-r760) | 平台上限/槽位，非实配；核验CPU、DIMM及背板 |
| INF-0009 | Dell PowerEdge R7625 | server | socket_count=2；dimm_slots=24；max_memory_vendor_tb=6 | [SRC-0382](https://www.dell.com/support/manuals/en-na/oth-xlr7625/per7625_ism_pub/memory-specifications?guid=guid-0cc590c9-522e-407f-a4f4-1a2ae8c04399&lang=en-us) | 双处理器256GB Octa Rank模块组合的厂商表格值；不是所有CPU/配置可达 |
| INF-0010 | Solidigm D5-P5336 | ssd | interface=PCIe 4.0；capacity_tb=未知；sequential_read_gb_s=未知；sequential_write_gb_s=未知 | [SRC-0383](https://www.solidigm.com/products/data-center/d5/p5336.html) | 网页SKU表未可靠取回，容量/读写暂不填，不视为零 |
| INF-0011 | Samsung PM1743 | ssd | interface=PCIe 5.0；capacity_tb=未知；sequential_read_gb_s=14；sequential_write_gb_s=未知 | [SRC-0384](https://semiconductor.samsung.com/ssd/enterprise-ssd/pm1743/) | 厂商读取上限，未核验具体容量与测试条件 |
| INF-0012 | Micron 9550 | ssd | interface=PCIe 5.0；capacity_tb=未知；sequential_read_gb_s=14；sequential_write_gb_s=10 | [SRC-0385](https://www.micron.com/products/storage/ssd/data-center-ssd/9550-ssd) | 产品家族标称顺序值，具体SKU、队列深度和稳态另审 |

## 选型与验收方法

- 网络：先核对端点协议、每端口协商速率、物理连接器、分拆线缆、NOS/固件和RDMA模式；再核对拥塞控制、端到端MTU与集体通信。不同线速不能直接视作有效应用吞吐。[MikroTik集群指南](https://manual.mikrotik.com/docs/bridging-and-switching/user-guides/nvidia-dgx-spark/)为候选配置参考，不替代实际兼容验证。
- 服务器：核对CPU支持矩阵、DIMM每通道人口、PCIe拓扑、背板/RAID/HBA、功率、散热、保修；所有配置上限都不是交付BOM。
- SSD：以具体SKU、容量、读写比例、块大小、队列深度、稳态、耐久和掉电保护评价，顺序峰值不等价于数据库随机I/O。

离线检索：`python tools/extended_catalog.py hardware --kind switch`；该目录不改变既有53个计算硬件身份计数，不进入GPU适配工具。许可证仍待资产级核验。


## 扩展：服务器、存储及光互联（2026-12-10）

| ID | 原厂观察 | 已核对字段 | 关键限制 |
|---|---|---|---|
| INF-0013 | [Lenovo ThinkSystem SR675 V3](https://lenovopress.lenovo.com/lp1611-thinksystem-sr675-v3-server) | 3U、双CPU配置24 DIMM；不同配置支持最多8 PCIe GPU或4 SXM5 GPU；机型7D9Q/7D9R | 不能相加GPU数，背板、散热、电源和实际订货配置必须逐项确认 |
| INF-0014 | [NetApp AFF A90](https://docs.netapp.com/us-en/ontap-systems/a70-90/a90-key-specifications.html) | 单机箱HA对、4U、2控制器、48盘位；平台最大原始容量6.6096 PB | 最大原始容量含扩展，不等于净可用容量或单机箱盘位乘积；完整支持以HWU为准 |
| INF-0015 | [NVIDIA B300参考设计](https://docs.nvidia.com/dgx-superpod/reference-architecture/scalable-infrastructure-b300/latest/components.html) | 400G光模块料号980-9I693-F4NS00 | 仅该设计的用途和料号，连接器、距离及其他端口兼容性未知 |
| INF-0016 | [NVIDIA B300参考设计](https://docs.nvidia.com/dgx-superpod/reference-architecture/scalable-infrastructure-b300/latest/components.html) | 100G DR1光模块料号980-9I042-00C000 | 不推断任意100G设备兼容；仍须核对具体线缆与固件 |

共16个基础设施档案、六类产品；候审原厂观察并非交付确认。光模块的未知字段保留null。网页目录支持按类别筛选和中英文关键词检索。
