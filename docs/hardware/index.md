# 硬件统一目录（M3 候审）

70个产品身份，68个至少有一项数值规格，其余仅存在性证据。数值规格不代表完整审核；不同内存归属不可混比。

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
| HW-0014 | M4 Max | shared-system; verify configuration | candidate | SRC-0072 |
| HW-0015 | M4 | shared-system; verify configuration | candidate | SRC-0073、SRC-0072 |
| HW-0016 | Altra Q80-30 | host-memory-or-maximum-supported | candidate | SRC-0074、SRC-0075 |
| HW-0017 | Ascend 910B | device-or-board; verify variant | existence-only | SRC-0076 |
| HW-0018 | MLU370-S4 | device-or-board; verify variant | candidate | SRC-0077、SRC-0078、SRC-0079 |
| HW-0019 | BR100 | device-or-board; verify variant | candidate | SRC-0080、SRC-0302 |
| HW-0020 | MTT S4000 | device-or-board; verify variant | candidate | SRC-0081 |
| HW-0022 | 3A6000 | host-memory-or-maximum-supported | candidate | SRC-0082、SRC-0083、SRC-0084 |
| HW-0023 | H100 PCIe 80GB | device-or-board; verify variant | candidate | SRC-0129、SRC-0127、SRC-0130、SRC-0128 |
| HW-0024 | L4 | device-or-board; verify variant | candidate | SRC-0133、SRC-0131、SRC-0043、SRC-0132 |
| HW-0025 | A10 | device-or-board; verify variant | candidate | SRC-0138、SRC-0137、SRC-0136、SRC-0135、SRC-0134 |
| HW-0026 | RTX 6000 Ada | device-or-board; verify variant | candidate | SRC-0140、SRC-0043、SRC-0139 |
| HW-0027 | Jetson AGX Orin 64GB | shared-system; verify configuration | candidate | SRC-0143、SRC-0141、SRC-0142 |
| HW-0028 | RTX A6000 | device-or-board; verify variant | candidate | SRC-0145、SRC-0135、SRC-0144 |
| HW-0029 | Apple M3 Max | shared-system; verify configuration | candidate | SRC-0146、SRC-0147、SRC-0148 |
| HW-0030 | MI300A | device-or-board; verify variant | candidate | SRC-0149 |
| HW-0031 | MI100 | device-or-board; verify variant | candidate | SRC-0150 |
| HW-0032 | EPYC 9654 | host-memory-or-maximum-supported | candidate | SRC-0152、SRC-0151 |
| HW-0033 | Xeon Max 9480 | host-memory-or-maximum-supported | candidate | SRC-0155、SRC-0154、SRC-0153 |
| HW-0034 | Arc A770 16GB | device-or-board; verify variant | candidate | SRC-0156、SRC-0157 |
| HW-0035 | A64FX | host-memory-or-maximum-supported | candidate | SRC-0159、SRC-0158 |
| HW-0036 | AmpereOne A192-32X | host-memory-or-maximum-supported | candidate | SRC-0160、SRC-0161 |
| HW-0037 | TPU v5p | device-or-board; verify variant | candidate | SRC-0162 |
| HW-0038 | TPU v4 | device-or-board; verify variant | candidate | SRC-0163 |
| HW-0039 | AWS Trainium2 | device-or-board; verify variant | candidate | SRC-0165、SRC-0164 |
| HW-0040 | AWS Inferentia2 | device-or-board; verify variant | candidate | SRC-0166 |
| HW-0041 | Meta MTIA v2 | device-or-board; verify variant | candidate | SRC-0167 |
| HW-0042 | AWS Graviton4 | host-memory-or-maximum-supported | existence-only | SRC-0168 |
| HW-0043 | Ascend 910 | device-or-board; verify variant | candidate | SRC-0169 |
| HW-0044 | MTT S2000 | device-or-board; verify variant | candidate | SRC-0171、SRC-0170 |
| HW-0045 | MetaX C500 | device-or-board; verify variant | candidate | SRC-0172 |
| HW-0046 | Google TPU v6e | device-or-board; verify variant | candidate | SRC-0173 |
| HW-0047 | NVIDIA A30 | device-or-board; verify variant | candidate | SRC-0174、SRC-0175 |

| HW-0048 | MI350X | device-or-board; verify variant | candidate | SRC-0400 |
| HW-0049 | MI355X | device-or-board; verify variant | candidate | SRC-0401 |
| HW-0050 | RTX PRO 6000 Blackwell Server Edition | device-or-board; verify variant | candidate | SRC-0402 |
| HW-0051 | RTX PRO 6000 Blackwell Workstation Edition | device-or-board; verify variant | candidate | SRC-0403 |
| HW-0052 | B300 (DGX B300 nominal GPU) | device-or-board; verify variant | candidate | SRC-0404 |

[原始规格记录](../research/hardware-database.md)；机器索引 data/catalog-index.json。

- [企业基础设施目录](infrastructure.md)：16个非GPU产品身份；单独统计，不参与显存比较。

## 2026-12-14 新增桌面计算硬件

| ID | 产品 | 范围 | 状态 | 来源 |
|---|---|---|---|---|
| HW-0053 | GeForce RTX 5090 | device-or-board; verify variant | candidate | SRC-0417 |
| HW-0054 | GeForce RTX 5080 | device-or-board; verify variant | candidate | SRC-0417 |
| HW-0055 | GeForce RTX 5070 Ti | device-or-board; verify variant | candidate | SRC-0417 |
| HW-0056 | GeForce RTX 5070 | device-or-board; verify variant | candidate | SRC-0417 |
| HW-0057 | GeForce RTX 5060 Ti 16GB | device-or-board; verify variant | candidate | SRC-0417 |
| HW-0058 | GeForce RTX 5060 Ti 8GB | device-or-board; verify variant | candidate | SRC-0417 |
| HW-0059 | GeForce RTX 5060 | device-or-board; verify variant | candidate | SRC-0417 |
| HW-0060 | GeForce RTX 5050 | device-or-board; verify variant | candidate | SRC-0417 |
| HW-0061 | Radeon AI PRO R9700 | device-or-board; verify variant | candidate | SRC-0418 |
| HW-0062 | Radeon RX 9070 XT | device-or-board; verify variant | candidate | SRC-0419 |
| HW-0063 | Arc B580 | device-or-board; verify variant | candidate | SRC-0420 |
| HW-0064 | Arc B570 | device-or-board; verify variant | candidate | SRC-0421 |

## 历史GPU及服务器CPU扩展（2026-12-14）

| ID | 产品 | 范围 | 状态 | 来源 |
|---|---|---|---|---|
| HW-0065 | GeForce RTX 3090 Ti | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0066 | GeForce RTX 3090 | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0067 | GeForce RTX 3080 Ti | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0068 | GeForce RTX 3080 12GB | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0069 | GeForce RTX 3080 10GB | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0070 | GeForce RTX 3070 Ti | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0071 | GeForce RTX 3070 | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0072 | GeForce RTX 3060 Ti GDDR6 | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0073 | GeForce RTX 3060 Ti GDDR6X | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0074 | GeForce RTX 3060 12GB | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0075 | GeForce RTX 3060 8GB | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0076 | GeForce RTX 3050 8GB | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0077 | GeForce RTX 3050 6GB | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0078 | GeForce RTX 4080 SUPER | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0079 | GeForce RTX 4080 | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0080 | GeForce RTX 4070 Ti SUPER | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0081 | GeForce RTX 4070 Ti | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0082 | GeForce RTX 4070 SUPER | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0083 | GeForce RTX 4070 GDDR6 | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0084 | GeForce RTX 4070 GDDR6X | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0085 | GeForce RTX 4060 Ti 16GB | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0086 | GeForce RTX 4060 Ti 8GB | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0087 | GeForce RTX 4060 | device-or-board; verify variant | candidate | SRC-0438 |
| HW-0088 | EPYC 9845 | shared-system; CPU socket memory channels; not GPU memory | candidate | SRC-0439 |
| HW-0089 | EPYC 9755 | shared-system; CPU socket memory channels; not GPU memory | candidate | SRC-0439 |
| HW-0090 | EPYC 9745 | shared-system; CPU socket memory channels; not GPU memory | candidate | SRC-0439 |
| HW-0091 | EPYC 9655 | shared-system; CPU socket memory channels; not GPU memory | candidate | SRC-0439 |
| HW-0092 | EPYC 9655P | shared-system; CPU socket memory channels; not GPU memory | candidate | SRC-0439 |
| HW-0093 | EPYC 9575F | shared-system; CPU socket memory channels; not GPU memory | candidate | SRC-0439 |
| HW-0094 | EPYC 9555 | shared-system; CPU socket memory channels; not GPU memory | candidate | SRC-0439 |
| HW-0095 | EPYC 9555P | shared-system; CPU socket memory channels; not GPU memory | candidate | SRC-0439 |
| HW-0096 | EPYC 9455 | shared-system; CPU socket memory channels; not GPU memory | candidate | SRC-0439 |
| HW-0097 | EPYC 9355P | shared-system; CPU socket memory channels; not GPU memory | candidate | SRC-0439 |
| HW-0098 | EPYC 9255 | shared-system; CPU socket memory channels; not GPU memory | candidate | SRC-0439 |
