# 硬件统一目录（M3 候审）

28 个产品身份，2 条只有存在性证据，不计有效规格档案。CPU 最大支持内存、SoC 共享内存与 GPU 专用内存不可混比。

| ID | 产品 | 容量归属 | 状态 | 来源 |
|---|---|---|---|---|
| HW-NVIDIA-DGX-SPARK | NVIDIA DGX Spark (GB10) | shared-system | candidate | SRC-0028 |
| HW-NVIDIA-H100-SXM | NVIDIA H100 SXM | dedicated-per-accelerator | candidate | SRC-0032 |
| HW-NVIDIA-H200-SXM | NVIDIA H200 SXM | dedicated-per-accelerator | candidate | SRC-0032 |
| HW-NVIDIA-B200-SXM | NVIDIA B200 SXM | dedicated-per-accelerator | candidate | SRC-0032 |
| HW-AMD-MI300X | AMD Instinct MI300X | dedicated-per-accelerator | candidate | SRC-0033 |
| HW-AMD-RX7900XTX | AMD Radeon RX 7900 XTX | dedicated-per-accelerator | candidate | SRC-0034 |
| HW-INTEL-GAUDI3 | Intel Gaudi 3 accelerator | dedicated-per-accelerator | candidate | SRC-0035 |
| HW-0001 | A100 80GB | device-or-board; verify variant | candidate | SRC-0040、SRC-0041 |
| HW-0002 | L40S | device-or-board; verify variant | candidate | SRC-0042、SRC-0043、SRC-0044 |
| HW-0003 | RTX 4090 | device-or-board; verify variant | candidate | SRC-0043、SRC-0045、SRC-0046 |
| HW-0004 | T4 | device-or-board; verify variant | candidate | SRC-0047、SRC-0048 |
| HW-0005 | V100 SXM 32GB | device-or-board; verify variant | candidate | SRC-0049、SRC-0050 |
| HW-0006 | Grace CPU (GH200) | host-memory-or-maximum-supported | candidate | SRC-0051、SRC-0052、SRC-0053 |
| HW-0007 | MI325X | device-or-board; verify variant | candidate | SRC-0054、SRC-0055、SRC-0056 |
| HW-0008 | MI250X | device-or-board; verify variant | candidate | SRC-0057、SRC-0058 |
| HW-0009 | MI210 | device-or-board; verify variant | candidate | SRC-0059、SRC-0060、SRC-0058 |
| HW-0010 | EPYC 9965 | host-memory-or-maximum-supported | candidate | SRC-0061、SRC-0062 |
| HW-0011 | Gaudi 2 | device-or-board; verify variant | candidate | SRC-0063、SRC-0064、SRC-0065、SRC-0066、SRC-0067 |
| HW-0012 | Max 1550 | device-or-board; verify variant | candidate | SRC-0068、SRC-0069、SRC-0070 |
| HW-0013 | Xeon 6 6980P | host-memory-or-maximum-supported | candidate | SRC-0071 |
| HW-0014 | M4 Max | shared-system | candidate | SRC-0072 |
| HW-0015 | M4 | shared-system | candidate | SRC-0073、SRC-0072 |
| HW-0016 | Altra Q80-30 | host-memory-or-maximum-supported | candidate | SRC-0074、SRC-0075 |
| HW-0017 | Ascend 910B | device-or-board; verify variant | existence-only | SRC-0076 |
| HW-0018 | MLU370-S4 | device-or-board; verify variant | candidate | SRC-0077、SRC-0078、SRC-0079 |
| HW-0019 | BR100 | device-or-board; verify variant | existence-only | SRC-0080 |
| HW-0020 | MTT S4000 | device-or-board; verify variant | candidate | SRC-0081 |
| HW-0022 | 3A6000 | host-memory-or-maximum-supported | candidate | SRC-0082、SRC-0083、SRC-0084 |

[原始 Muse 规格档案](../research/hardware-database.md)。原始观察分别保留在 data/hardware.json 与 data/hardware/catalog.json；统一索引 data/catalog-index.json。
