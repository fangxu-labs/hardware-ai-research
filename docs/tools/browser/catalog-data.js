window.HarCatalog = {
  "infrastructure": [
    {
      "id": "INF-0001",
      "name": "CRS812-8DS-2DQ-2DDQ-RM",
      "category": "switch",
      "status": "candidate",
      "scope": "publisher-reported",
      "source_ids": [
        "SRC-0377"
      ],
      "aliases": [
        "MikroTik",
        "交换机",
        "400G",
        "CRS812"
      ],
      "specs": {
        "ports": [
          {
            "connector": "QSFP56-DD",
            "count": 2,
            "rate_gbps": 400
          },
          {
            "connector": "QSFP56",
            "count": 2,
            "rate_gbps": 200
          },
          {
            "connector": "SFP56",
            "count": 8,
            "rate_gbps": 50
          },
          {
            "connector": "RJ45",
            "count": 2,
            "rate_gbps": 10
          }
        ]
      },
      "note": "物理端口，不含拆分逻辑；不把管理端口计作400G",
      "vendor": "MikroTik"
    },
    {
      "id": "INF-0002",
      "name": "SN5600",
      "category": "switch",
      "status": "candidate",
      "scope": "publisher-reported",
      "source_ids": [
        "SRC-0379"
      ],
      "aliases": [
        "英伟达",
        "交换机",
        "800G"
      ],
      "specs": {
        "ports": [
          {
            "connector": "OSFP",
            "count": 64,
            "rate_gbps": 800
          }
        ],
        "rack_u": 2
      },
      "note": "额外SFP28管理/辅助端口不计入主数据口；拆分模式另审",
      "vendor": "NVIDIA"
    },
    {
      "id": "INF-0003",
      "name": "SN5400",
      "category": "switch",
      "status": "candidate",
      "scope": "publisher-reported",
      "source_ids": [
        "SRC-0379"
      ],
      "aliases": [
        "英伟达",
        "交换机",
        "400G"
      ],
      "specs": {
        "ports": [
          {
            "connector": "QSFP-DD",
            "count": 64,
            "rate_gbps": 400
          }
        ],
        "rack_u": 2
      },
      "note": "额外SFP28不计入主数据口；线缆、NOS与固件另审",
      "vendor": "NVIDIA"
    },
    {
      "id": "INF-0004",
      "name": "SN4700",
      "category": "switch",
      "status": "candidate",
      "scope": "publisher-reported",
      "source_ids": [
        "SRC-0379"
      ],
      "aliases": [
        "英伟达",
        "交换机",
        "400G"
      ],
      "specs": {
        "ports": [
          {
            "connector": "QSFP-DD",
            "count": 32,
            "rate_gbps": 400
          }
        ],
        "rack_u": 1
      },
      "note": "主数据物理口",
      "vendor": "NVIDIA"
    },
    {
      "id": "INF-0005",
      "name": "BlueField-3 B3140H",
      "category": "adapter",
      "status": "candidate",
      "scope": "publisher-reported",
      "source_ids": [
        "SRC-0380"
      ],
      "aliases": [
        "英伟达",
        "智能网卡",
        "DPU"
      ],
      "specs": {
        "port_count": 1,
        "port_rate_gbps": 400
      },
      "note": "参考架构中指定变体；具体订货号及PCIe拓扑待核验",
      "vendor": "NVIDIA"
    },
    {
      "id": "INF-0006",
      "name": "BlueField-3 B3220",
      "category": "adapter",
      "status": "candidate",
      "scope": "publisher-reported",
      "source_ids": [
        "SRC-0380"
      ],
      "aliases": [
        "英伟达",
        "智能网卡",
        "DPU"
      ],
      "specs": {
        "port_count": 2,
        "port_rate_gbps": 200
      },
      "note": "两个物理端口，不等于单流400G",
      "vendor": "NVIDIA"
    },
    {
      "id": "INF-0007",
      "name": "ConnectX-8 C8240",
      "category": "adapter",
      "status": "candidate",
      "scope": "publisher-reported",
      "source_ids": [
        "SRC-0380"
      ],
      "aliases": [
        "英伟达",
        "网卡",
        "400G"
      ],
      "specs": {
        "port_count": 2,
        "port_rate_gbps": 400
      },
      "note": "双端口并不证明单主机可持续800G；主机与负载限制另审",
      "vendor": "NVIDIA"
    },
    {
      "id": "INF-0008",
      "name": "PowerEdge R760",
      "category": "server",
      "status": "candidate",
      "scope": "publisher-reported",
      "source_ids": [
        "SRC-0381"
      ],
      "aliases": [
        "戴尔",
        "服务器"
      ],
      "specs": {
        "rack_u": 2,
        "socket_count": 2,
        "dimm_slots": 32
      },
      "note": "平台上限/槽位，非实配；核验CPU、DIMM及背板",
      "vendor": "Dell"
    },
    {
      "id": "INF-0009",
      "name": "PowerEdge R7625",
      "category": "server",
      "status": "candidate",
      "scope": "publisher-reported",
      "source_ids": [
        "SRC-0382"
      ],
      "aliases": [
        "戴尔",
        "服务器"
      ],
      "specs": {
        "socket_count": 2,
        "dimm_slots": 24,
        "max_memory_vendor_tb": 6
      },
      "note": "双处理器256GB Octa Rank模块组合的厂商表格值；不是所有CPU/配置可达",
      "vendor": "Dell"
    },
    {
      "id": "INF-0010",
      "name": "D5-P5336",
      "category": "ssd",
      "status": "candidate",
      "scope": "publisher-reported",
      "source_ids": [
        "SRC-0383"
      ],
      "aliases": [
        "企业级固态硬盘",
        "存储",
        "SSD"
      ],
      "specs": {
        "interface": "PCIe 4.0",
        "capacity_tb": null,
        "sequential_read_gb_s": null,
        "sequential_write_gb_s": null
      },
      "note": "网页SKU表未可靠取回，容量/读写暂不填，不视为零",
      "vendor": "Solidigm"
    },
    {
      "id": "INF-0011",
      "name": "PM1743",
      "category": "ssd",
      "status": "candidate",
      "scope": "publisher-reported",
      "source_ids": [
        "SRC-0384"
      ],
      "aliases": [
        "三星",
        "企业级固态硬盘",
        "存储"
      ],
      "specs": {
        "interface": "PCIe 5.0",
        "capacity_tb": null,
        "sequential_read_gb_s": 14,
        "sequential_write_gb_s": null
      },
      "note": "厂商读取上限，未核验具体容量与测试条件",
      "vendor": "Samsung"
    },
    {
      "id": "INF-0012",
      "name": "9550",
      "category": "ssd",
      "status": "candidate",
      "scope": "publisher-reported",
      "source_ids": [
        "SRC-0385"
      ],
      "aliases": [
        "美光",
        "企业级固态硬盘",
        "存储"
      ],
      "specs": {
        "interface": "PCIe 5.0",
        "capacity_tb": null,
        "sequential_read_gb_s": 14,
        "sequential_write_gb_s": 10
      },
      "note": "产品家族标称顺序值，具体SKU、队列深度和稳态另审",
      "vendor": "Micron"
    },
    {
      "id": "INF-0013",
      "name": "ThinkSystem SR675 V3",
      "category": "server",
      "status": "candidate",
      "scope": "publisher-reported",
      "source_ids": [
        "SRC-0392"
      ],
      "aliases": [
        "联想",
        "GPU服务器",
        "SR675"
      ],
      "specs": {
        "rack_u": 3,
        "socket_count": 2,
        "dimm_slots": 24,
        "machine_types": [
          "7D9Q",
          "7D9R"
        ],
        "max_gpu_pcie": 8,
        "max_gpu_sxm5": 4
      },
      "note": "双CPU配置24 DIMM；8 PCIe GPU与4 SXM5为不同机型配置，不能相加；7D9Q/7D9R是机型编号，非完整订货BOM。",
      "vendor": "Lenovo"
    },
    {
      "id": "INF-0014",
      "name": "AFF A90 single chassis HA pair",
      "category": "storage",
      "status": "candidate",
      "scope": "publisher-reported",
      "source_ids": [
        "SRC-0393"
      ],
      "aliases": [
        "存储阵列",
        "全闪存",
        "HA",
        "NetApp"
      ],
      "specs": {
        "rack_u": 4,
        "controllers": 2,
        "drive_slots": 48,
        "max_raw_pb": 6.6096,
        "min_ontap": "9.15.1RC2"
      },
      "note": "原厂HA对最大原始容量（含扩展），非48槽单机箱净容量；具体盘柜、协议、许可证与兼容矩阵须核对。",
      "vendor": "NetApp"
    },
    {
      "id": "INF-0015",
      "name": "400G transceiver 980-9I693-F4NS00",
      "category": "optics",
      "status": "candidate",
      "scope": "publisher-reported",
      "source_ids": [
        "SRC-0394"
      ],
      "aliases": [
        "英伟达",
        "光模块",
        "400G"
      ],
      "specs": {
        "sku": "980-9I693-F4NS00",
        "rate_gbps": 400,
        "connector": null,
        "reach_m": null,
        "reference_role": "DGX B300 reference design Ethernet storage fabric"
      },
      "note": "仅原厂参考架构的订货号和400G角色；连接器、波长、光纤距离、与其他端口兼容性未知。",
      "vendor": "NVIDIA"
    },
    {
      "id": "INF-0016",
      "name": "100G DR1 transceiver 980-9I042-00C000",
      "category": "optics",
      "status": "candidate",
      "scope": "publisher-reported",
      "source_ids": [
        "SRC-0394"
      ],
      "aliases": [
        "英伟达",
        "光模块",
        "100G"
      ],
      "specs": {
        "sku": "980-9I042-00C000",
        "rate_gbps": 100,
        "connector": null,
        "reach_m": null,
        "reference_role": "DGX B300 reference design SN2201 OOB"
      },
      "note": "参考架构标注100G DR1；连接器、距离及具体支持组合未核对，不推断任意100G设备可用。",
      "vendor": "NVIDIA"
    }
  ],
  "modalities": [
    {
      "id": "MOD-0001",
      "name": "openai/whisper-large-v3",
      "category": "automatic-speech-recognition",
      "status": "revision-located",
      "scope": "audio → text",
      "revision": "06f233fe06e710322aca913c1bc4249a0d71fce1",
      "source_ids": [
        "SRC-0386",
        "SRC-0395"
      ],
      "aliases": [
        "语音识别",
        "ASR",
        "转写"
      ],
      "note": "WER/CER、实时因子、语言和噪声条件；public metadata; fixed config inaccessible in this review",
      "license": "Apache-2.0",
      "specs": null
    },
    {
      "id": "MOD-0002",
      "name": "google/siglip-base-patch16-224",
      "category": "image-text-representation",
      "status": "pinned-config-observed",
      "scope": "image+text → embedding/scores",
      "revision": "7fd15f0689c79d79e38b1c2e2e2370a7bf2761ed",
      "source_ids": [
        "SRC-0387",
        "SRC-0396"
      ],
      "aliases": [
        "谷歌",
        "视觉表征",
        "图文检索"
      ],
      "note": "检索Recall@K、零样本准确率、图像预处理；fixed config visible; weight dtype and full component license unverified",
      "license": "Apache-2.0",
      "specs": {
        "architecture": "SiglipModel",
        "text_hidden_size": 768,
        "text_intermediate_size": 3072,
        "text_attention_heads": 12,
        "text_vocab_size": 32000,
        "vision_patch_size": 16,
        "config_dtype": "float32"
      }
    },
    {
      "id": "MOD-0003",
      "name": "black-forest-labs/FLUX.1-schnell",
      "category": "text-to-image",
      "status": "revision-located",
      "scope": "text → image",
      "revision": "169573f54945f633efbe126a40a5676b4228363c",
      "source_ids": [
        "SRC-0388",
        "SRC-0397"
      ],
      "aliases": [
        "文生图",
        "图像生成"
      ],
      "note": "固定分辨率、采样步数、种子、质量与显存峰值；public metadata; gated=auto; fixed model_index not retrieved; no gate bypass",
      "license": "Apache-2.0",
      "specs": null
    },
    {
      "id": "MOD-0004",
      "name": "Wan-AI/Wan2.1-T2V-1.3B",
      "category": "text-to-video",
      "status": "pinned-config-observed",
      "scope": "text → video",
      "revision": "37ec512624d61f7aa208f7ea8140a131f93afc9a",
      "source_ids": [
        "SRC-0389",
        "SRC-0398",
        "SRC-0399"
      ],
      "aliases": [
        "万相",
        "文生视频",
        "视频生成"
      ],
      "note": "固定帧数、尺寸、帧率、采样步数、质量与生成耗时；fixed config and license file visible; dependency licenses, weights, actual runtime unverified",
      "license": "Apache-2.0",
      "specs": {
        "architecture": "WanModel",
        "dim": 1536,
        "ffn_dim": 8960,
        "num_heads": 12,
        "num_layers": 30,
        "in_dim": 16,
        "out_dim": 16,
        "text_len": 512
      }
    },
    {
      "id": "MOD-0005",
      "name": "BAAI/bge-m3",
      "category": "text-embedding",
      "status": "pinned-config-observed",
      "scope": "text → dense/sparse/multi-vector representations",
      "revision": "5617a9f61b028005a4858fdac845db406aefb181",
      "source_ids": [
        "SRC-0422",
        "SRC-0423"
      ],
      "aliases": [
        "文本向量"
      ],
      "note": "Recall@K、nDCG、语言分层、截断；fixed config visible; license label not full component license",
      "license": "MIT",
      "specs": {
        "architecture": "XLMRobertaModel",
        "hidden_size": 1024,
        "num_hidden_layers": 24,
        "num_attention_heads": 16,
        "max_position_embeddings": 8194,
        "config_dtype": "float32"
      }
    },
    {
      "id": "MOD-0006",
      "name": "sentence-transformers/all-MiniLM-L6-v2",
      "category": "text-embedding",
      "status": "revision-located",
      "scope": "text → embedding",
      "revision": "1110a243fdf4706b3f48f1d95db1a4f5529b4d41",
      "source_ids": [
        "SRC-0424"
      ],
      "aliases": [
        "文本向量"
      ],
      "note": "Recall@K、语义相似度、截断；public metadata only; fixed config not verified",
      "license": "Apache-2.0",
      "specs": null
    },
    {
      "id": "MOD-0007",
      "name": "google-bert/bert-base-uncased",
      "category": "masked-language-model",
      "status": "pinned-config-observed",
      "scope": "masked text → token scores",
      "revision": "86b5e0934494bd15c9632b12f734a8a67f723594",
      "source_ids": [
        "SRC-0425",
        "SRC-0426"
      ],
      "aliases": [
        "掩码语言模型"
      ],
      "note": "mask准确率、分词与大小写；fixed config visible; license label not full component license",
      "license": "Apache-2.0",
      "specs": {
        "architecture": "BertForMaskedLM",
        "hidden_size": 768,
        "num_hidden_layers": 12,
        "num_attention_heads": 12,
        "max_position_embeddings": 512,
        "vocab_size": 30522
      }
    },
    {
      "id": "MOD-0008",
      "name": "openai/clip-vit-base-patch32",
      "category": "image-text-representation",
      "status": "revision-located",
      "scope": "image+text → embedding/scores",
      "revision": "3d74acf9a28c67741b2f4f2ea7635f0aaf6f0268",
      "source_ids": [
        "SRC-0427"
      ],
      "aliases": [
        "图文表征"
      ],
      "note": "固定类别提示词与图像预处理；public metadata only; fixed config not verified",
      "license": "本次元数据未见明确标签",
      "specs": null
    },
    {
      "id": "MOD-0009",
      "name": "google/flan-t5-base",
      "category": "encoder-decoder-generation",
      "status": "revision-located",
      "scope": "text → text",
      "revision": "7bcac572ce56db69c1ea7c8af255c5d7c9672fc2",
      "source_ids": [
        "SRC-0428"
      ],
      "aliases": [
        "编码器解码器"
      ],
      "note": "输入输出长度、任务质量与编码解码内存；public metadata only; fixed config not verified",
      "license": "Apache-2.0",
      "specs": null
    },
    {
      "id": "MOD-0010",
      "name": "FacebookAI/roberta-base",
      "category": "masked-language-model",
      "status": "revision-located",
      "scope": "masked text → token scores",
      "revision": "e2da8e2f811d1448a5b465c236feacd80ffbac7b",
      "source_ids": [
        "SRC-0429"
      ],
      "aliases": [
        "掩码语言模型"
      ],
      "note": "固定mask位置与文本预处理；public metadata only; fixed config not verified",
      "license": "MIT",
      "specs": null
    },
    {
      "id": "MOD-0011",
      "name": "facebook/wav2vec2-base-960h",
      "category": "automatic-speech-recognition",
      "status": "unfrozen-model-card",
      "scope": "audio → text",
      "revision": null,
      "source_ids": [
        "SRC-0440"
      ],
      "aliases": [
        "语音识别"
      ],
      "note": "固定英文语料、采样率、WER及实时因子；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "Apache-2.0",
      "specs": null
    },
    {
      "id": "MOD-0012",
      "name": "microsoft/speecht5_tts",
      "category": "text-to-speech",
      "status": "unfrozen-model-card",
      "scope": "text+speaker conditioning → audio",
      "revision": null,
      "source_ids": [
        "SRC-0441"
      ],
      "aliases": [
        "语音合成"
      ],
      "note": "自然度、可懂度、实时因子；声码器与说话人数据另审；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "MIT",
      "specs": null
    },
    {
      "id": "MOD-0013",
      "name": "facebook/detr-resnet-50",
      "category": "object-detection",
      "status": "unfrozen-model-card",
      "scope": "image → boxes+labels",
      "revision": null,
      "source_ids": [
        "SRC-0442"
      ],
      "aliases": [
        "目标检测"
      ],
      "note": "固定类别、尺寸、IoU阈值与mAP；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "Apache-2.0",
      "specs": null
    },
    {
      "id": "MOD-0014",
      "name": "facebook/sam-vit-base",
      "category": "prompted-segmentation",
      "status": "unfrozen-model-card",
      "scope": "image+prompt → masks",
      "revision": null,
      "source_ids": [
        "SRC-0443"
      ],
      "aliases": [
        "图像分割"
      ],
      "note": "固定点/框提示、IoU、边界质量、交互耗时；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "Apache-2.0",
      "specs": null
    },
    {
      "id": "MOD-0015",
      "name": "google/vit-base-patch16-224",
      "category": "image-classification",
      "status": "unfrozen-model-card",
      "scope": "image → labels",
      "revision": null,
      "source_ids": [
        "SRC-0444"
      ],
      "aliases": [
        "图像分类"
      ],
      "note": "固定预处理、Top-1/Top-5、分类延迟；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "Apache-2.0",
      "specs": null
    },
    {
      "id": "MOD-0016",
      "name": "BAAI/bge-reranker-v2-m3",
      "category": "text-reranking",
      "status": "unfrozen-model-card",
      "scope": "query+document → relevance scores",
      "revision": null,
      "source_ids": [
        "SRC-0445"
      ],
      "aliases": [
        "重排"
      ],
      "note": "固定候选集、nDCG@k、重排延迟和语言分层；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "Apache-2.0",
      "specs": null
    },
    {
      "id": "MOD-0017",
      "name": "FacebookAI/xlm-roberta-base",
      "category": "masked-language-model",
      "status": "unfrozen-model-card",
      "scope": "masked text → token scores",
      "revision": null,
      "source_ids": [
        "SRC-0446"
      ],
      "aliases": [
        "多语言编码器"
      ],
      "note": "固定遮盖位置、语言分层、分词与准确率；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "MIT",
      "specs": null
    },
    {
      "id": "MOD-0018",
      "name": "openai/whisper-small",
      "category": "automatic-speech-recognition",
      "status": "unfrozen-model-card",
      "scope": "audio → text",
      "revision": null,
      "source_ids": [
        "SRC-0447"
      ],
      "aliases": [
        "语音识别"
      ],
      "note": "固定语言与噪声条件，WER/CER及延迟；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "Apache-2.0",
      "specs": null
    },
    {
      "id": "MOD-0019",
      "name": "Helsinki-NLP/opus-mt-en-zh",
      "category": "translation",
      "status": "unfrozen-model-card",
      "scope": "English text → Chinese text",
      "revision": null,
      "source_ids": [
        "SRC-0448"
      ],
      "aliases": [
        "机器翻译"
      ],
      "note": "固定平行语料、chrF、BLEU及人工术语评审；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "Apache-2.0",
      "specs": null
    },
    {
      "id": "MOD-0020",
      "name": "facebook/nllb-200-distilled-600M",
      "category": "translation",
      "status": "unfrozen-model-card",
      "scope": "source text+language → target text",
      "revision": null,
      "source_ids": [
        "SRC-0449"
      ],
      "aliases": [
        "多语言翻译"
      ],
      "note": "固定语言对、FLORES切分、chrF；非商用标签须重点审查；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "CC-BY-NC-4.0",
      "specs": null
    },
    {
      "id": "MOD-0021",
      "name": "microsoft/trocr-base-printed",
      "category": "ocr",
      "status": "unfrozen-model-card",
      "scope": "printed text image → text",
      "revision": null,
      "source_ids": [
        "SRC-0450"
      ],
      "aliases": [
        "文字识别"
      ],
      "note": "CER/WER、版式及图像清晰度；许可先核验；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "本轮未见明确许可标签",
      "specs": null
    },
    {
      "id": "MOD-0022",
      "name": "microsoft/layoutlmv3-base",
      "category": "document-representation",
      "status": "unfrozen-model-card",
      "scope": "text+layout+image → representations",
      "revision": null,
      "source_ids": [
        "SRC-0451"
      ],
      "aliases": [
        "文档理解"
      ],
      "note": "固定下游任务及标注，字段F1；非商用与相同方式共享标签另审；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "CC-BY-NC-SA-4.0",
      "specs": null
    },
    {
      "id": "MOD-0023",
      "name": "Salesforce/blip-image-captioning-base",
      "category": "image-captioning",
      "status": "unfrozen-model-card",
      "scope": "image → text",
      "revision": null,
      "source_ids": [
        "SRC-0452"
      ],
      "aliases": [
        "图像描述"
      ],
      "note": "固定图像语料、语义正确性及幻觉评审；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "BSD-3-Clause",
      "specs": null
    },
    {
      "id": "MOD-0024",
      "name": "facebook/dinov2-base",
      "category": "image-feature-extraction",
      "status": "unfrozen-model-card",
      "scope": "image → features",
      "revision": null,
      "source_ids": [
        "SRC-0453"
      ],
      "aliases": [
        "视觉表征"
      ],
      "note": "冻结特征与下游分类/检索协议，预处理一致；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "Apache-2.0",
      "specs": null
    },
    {
      "id": "MOD-0025",
      "name": "microsoft/resnet-50",
      "category": "image-classification",
      "status": "unfrozen-model-card",
      "scope": "image → labels",
      "revision": null,
      "source_ids": [
        "SRC-0454"
      ],
      "aliases": [
        "卷积网络"
      ],
      "note": "固定图像预处理、Top-1/Top-5、边缘推理延迟；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "Apache-2.0",
      "specs": null
    },
    {
      "id": "MOD-0026",
      "name": "nvidia/segformer-b0-finetuned-ade-512-512",
      "category": "semantic-segmentation",
      "status": "unfrozen-model-card",
      "scope": "image → semantic masks",
      "revision": null,
      "source_ids": [
        "SRC-0455"
      ],
      "aliases": [
        "语义分割"
      ],
      "note": "固定分辨率、类别映射与mIoU；具体条款待审；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "other（未核具体文本）",
      "specs": null
    },
    {
      "id": "MOD-0027",
      "name": "facebook/bart-large-cnn",
      "category": "summarization",
      "status": "unfrozen-model-card",
      "scope": "text → summary",
      "revision": null,
      "source_ids": [
        "SRC-0456"
      ],
      "aliases": [
        "摘要"
      ],
      "note": "ROUGE、事实一致性、长文本截断及人工评价；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "MIT",
      "specs": null
    },
    {
      "id": "MOD-0028",
      "name": "distilbert/distilbert-base-uncased-finetuned-sst-2-english",
      "category": "text-classification",
      "status": "unfrozen-model-card",
      "scope": "English text → sentiment labels",
      "revision": null,
      "source_ids": [
        "SRC-0457"
      ],
      "aliases": [
        "情感分类"
      ],
      "note": "固定测试切分、准确率、F1及领域迁移；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "Apache-2.0",
      "specs": null
    },
    {
      "id": "MOD-0029",
      "name": "amazon/chronos-t5-small",
      "category": "time-series-forecasting",
      "status": "unfrozen-model-card",
      "scope": "numeric history → forecast samples",
      "revision": null,
      "source_ids": [
        "SRC-0458"
      ],
      "aliases": [
        "时间序列"
      ],
      "note": "滚动时间切分、预测期、MASE与分位数损失；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "Apache-2.0",
      "specs": null
    },
    {
      "id": "MOD-0030",
      "name": "MIT/ast-finetuned-audioset-10-10-0.4593",
      "category": "audio-classification",
      "status": "unfrozen-model-card",
      "scope": "audio → label scores",
      "revision": null,
      "source_ids": [
        "SRC-0459"
      ],
      "aliases": [
        "音频分类"
      ],
      "note": "固定采样、片段与类别映射，mAP/F1；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "BSD-3-Clause",
      "specs": null
    },
    {
      "id": "MOD-0031",
      "name": "stabilityai/stable-diffusion-xl-base-1.0",
      "category": "text-to-image",
      "status": "unfrozen-model-card",
      "scope": "text → image",
      "revision": null,
      "source_ids": [
        "SRC-0460"
      ],
      "aliases": [
        "图像生成"
      ],
      "note": "固定种子、分辨率与采样器；文本编码器、VAE、权重许可独立审查；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "OpenRAIL++（自定义条款）",
      "specs": null
    },
    {
      "id": "MOD-0032",
      "name": "openai/clip-vit-large-patch14",
      "category": "image-text-representation",
      "status": "unfrozen-model-card",
      "scope": "image+text → embedding/scores",
      "revision": null,
      "source_ids": [
        "SRC-0461"
      ],
      "aliases": [
        "图文表征"
      ],
      "note": "固定提示词模板、预处理与零样本准确率；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "本轮未见明确许可标签",
      "specs": null
    },
    {
      "id": "MOD-0033",
      "name": "MCG-NJU/videomae-base-finetuned-kinetics",
      "category": "video-classification",
      "status": "unfrozen-model-card",
      "scope": "video → labels",
      "revision": null,
      "source_ids": [
        "SRC-0462"
      ],
      "aliases": [
        "视频理解"
      ],
      "note": "固定帧采样、视频切分、Top-1及非商用限制；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "CC-BY-NC-4.0",
      "specs": null
    },
    {
      "id": "MOD-0034",
      "name": "naver-clova-ix/donut-base-finetuned-docvqa",
      "category": "document-question-answering",
      "status": "unfrozen-model-card",
      "scope": "document image+question → answer text",
      "revision": null,
      "source_ids": [
        "SRC-0463"
      ],
      "aliases": [
        "文档问答"
      ],
      "note": "固定文档问答集、ANLS及字段正确性；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "MIT",
      "specs": null
    },
    {
      "id": "MOD-0035",
      "name": "google/matcha-base",
      "category": "visual-question-answering",
      "status": "unfrozen-model-card",
      "scope": "chart image+question → answer text",
      "revision": null,
      "source_ids": [
        "SRC-0464"
      ],
      "aliases": [
        "图表理解"
      ],
      "note": "图表数据与数值答案准确率、输入分辨率；Publisher model card observed; fixed revision/config/asset license not checked; no commercial clearance",
      "license": "Apache-2.0",
      "specs": null
    }
  ],
  "hardware": [
    {
      "id": "HW-NVIDIA-DGX-SPARK",
      "name": "NVIDIA DGX Spark (GB10)",
      "category": "system",
      "status": "candidate",
      "scope": "shared-system",
      "source_ids": [
        "SRC-0028"
      ],
      "aliases": [
        "英伟达",
        "统一内存",
        "GB10"
      ]
    },
    {
      "id": "HW-NVIDIA-H100-SXM",
      "name": "NVIDIA H100 SXM",
      "category": "accelerator",
      "status": "candidate",
      "scope": "dedicated-per-accelerator",
      "source_ids": [
        "SRC-0032"
      ],
      "aliases": [
        "英伟达"
      ]
    },
    {
      "id": "HW-NVIDIA-H200-SXM",
      "name": "NVIDIA H200 SXM",
      "category": "accelerator",
      "status": "candidate",
      "scope": "dedicated-per-accelerator",
      "source_ids": [
        "SRC-0032"
      ],
      "aliases": [
        "英伟达"
      ]
    },
    {
      "id": "HW-NVIDIA-B200-SXM",
      "name": "NVIDIA B200 SXM",
      "category": "accelerator",
      "status": "candidate",
      "scope": "dedicated-per-accelerator",
      "source_ids": [
        "SRC-0032"
      ],
      "aliases": [
        "英伟达"
      ]
    },
    {
      "id": "HW-AMD-MI300X",
      "name": "AMD Instinct MI300X",
      "category": "accelerator",
      "status": "candidate",
      "scope": "dedicated-per-accelerator",
      "source_ids": [
        "SRC-0033"
      ],
      "aliases": [
        "超微半导体",
        "AMD"
      ]
    },
    {
      "id": "HW-AMD-RX7900XTX",
      "name": "AMD Radeon RX 7900 XTX",
      "category": "graphics-card",
      "status": "candidate",
      "scope": "dedicated-per-accelerator",
      "source_ids": [
        "SRC-0034"
      ],
      "aliases": [
        "超微半导体",
        "AMD"
      ]
    },
    {
      "id": "HW-INTEL-GAUDI3",
      "name": "Intel Gaudi 3 accelerator",
      "category": "accelerator",
      "status": "candidate",
      "scope": "dedicated-per-accelerator",
      "source_ids": [
        "SRC-0035"
      ],
      "aliases": [
        "英特尔"
      ]
    },
    {
      "id": "HW-0001",
      "name": "A100 80GB",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0040",
        "SRC-0041"
      ],
      "aliases": [
        "英伟达",
        "NVIDIA"
      ]
    },
    {
      "id": "HW-0002",
      "name": "L40S",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0042",
        "SRC-0043",
        "SRC-0044"
      ],
      "aliases": [
        "英伟达",
        "NVIDIA"
      ]
    },
    {
      "id": "HW-0003",
      "name": "RTX 4090",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0043",
        "SRC-0045",
        "SRC-0046"
      ],
      "aliases": [
        "英伟达",
        "NVIDIA"
      ]
    },
    {
      "id": "HW-0004",
      "name": "T4",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0047",
        "SRC-0048"
      ],
      "aliases": [
        "英伟达",
        "NVIDIA"
      ]
    },
    {
      "id": "HW-0005",
      "name": "V100 SXM 32GB",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0049",
        "SRC-0050"
      ],
      "aliases": [
        "英伟达",
        "NVIDIA"
      ]
    },
    {
      "id": "HW-0006",
      "name": "Grace CPU (GH200)",
      "category": "cpu",
      "status": "candidate",
      "scope": "host-memory-or-maximum-supported",
      "source_ids": [
        "SRC-0051",
        "SRC-0052",
        "SRC-0053"
      ],
      "aliases": [
        "英伟达",
        "NVIDIA"
      ]
    },
    {
      "id": "HW-0007",
      "name": "MI325X",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0054",
        "SRC-0055",
        "SRC-0056"
      ],
      "aliases": [
        "超微半导体",
        "AMD"
      ]
    },
    {
      "id": "HW-0008",
      "name": "MI250X",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0057",
        "SRC-0058"
      ],
      "aliases": [
        "超微半导体",
        "AMD"
      ]
    },
    {
      "id": "HW-0009",
      "name": "MI210",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0059",
        "SRC-0060",
        "SRC-0058"
      ],
      "aliases": [
        "超微半导体",
        "AMD"
      ]
    },
    {
      "id": "HW-0010",
      "name": "EPYC 9965",
      "category": "cpu",
      "status": "candidate",
      "scope": "host-memory-or-maximum-supported",
      "source_ids": [
        "SRC-0061",
        "SRC-0062"
      ],
      "aliases": [
        "超微半导体",
        "AMD"
      ]
    },
    {
      "id": "HW-0011",
      "name": "Gaudi 2",
      "category": "accelerator",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0063",
        "SRC-0064",
        "SRC-0065",
        "SRC-0066",
        "SRC-0067"
      ],
      "aliases": [
        "英特尔",
        "Intel"
      ]
    },
    {
      "id": "HW-0012",
      "name": "Max 1550",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0068",
        "SRC-0069",
        "SRC-0070"
      ],
      "aliases": [
        "英特尔",
        "Intel"
      ]
    },
    {
      "id": "HW-0013",
      "name": "Xeon 6 6980P",
      "category": "cpu",
      "status": "candidate",
      "scope": "host-memory-or-maximum-supported",
      "source_ids": [
        "SRC-0071"
      ],
      "aliases": [
        "英特尔",
        "Intel"
      ]
    },
    {
      "id": "HW-0014",
      "name": "M4 Max",
      "category": "soc",
      "status": "candidate",
      "scope": "shared-system; verify configuration",
      "source_ids": [
        "SRC-0072"
      ],
      "aliases": [
        "苹果",
        "Apple"
      ]
    },
    {
      "id": "HW-0015",
      "name": "M4",
      "category": "soc",
      "status": "candidate",
      "scope": "shared-system; verify configuration",
      "source_ids": [
        "SRC-0073",
        "SRC-0072"
      ],
      "aliases": [
        "苹果",
        "Apple"
      ]
    },
    {
      "id": "HW-0016",
      "name": "Altra Q80-30",
      "category": "cpu",
      "status": "candidate",
      "scope": "host-memory-or-maximum-supported",
      "source_ids": [
        "SRC-0074",
        "SRC-0075"
      ],
      "aliases": []
    },
    {
      "id": "HW-0017",
      "name": "Ascend 910B",
      "category": "accelerator",
      "status": "existence-only",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0076"
      ],
      "aliases": [
        "华为",
        "昇腾"
      ]
    },
    {
      "id": "HW-0018",
      "name": "MLU370-S4",
      "category": "accelerator",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0077",
        "SRC-0078",
        "SRC-0079"
      ],
      "aliases": [
        "寒武纪"
      ]
    },
    {
      "id": "HW-0019",
      "name": "BR100",
      "category": "accelerator",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0080",
        "SRC-0302"
      ],
      "aliases": [
        "壁仞"
      ]
    },
    {
      "id": "HW-0020",
      "name": "MTT S4000",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0081"
      ],
      "aliases": [
        "摩尔线程"
      ]
    },
    {
      "id": "HW-0022",
      "name": "3A6000",
      "category": "cpu",
      "status": "candidate",
      "scope": "host-memory-or-maximum-supported",
      "source_ids": [
        "SRC-0082",
        "SRC-0083",
        "SRC-0084"
      ],
      "aliases": [
        "龙芯"
      ]
    },
    {
      "id": "HW-0023",
      "name": "H100 PCIe 80GB",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0129",
        "SRC-0127",
        "SRC-0130",
        "SRC-0128"
      ],
      "aliases": [
        "英伟达",
        "NVIDIA"
      ]
    },
    {
      "id": "HW-0024",
      "name": "L4",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0133",
        "SRC-0131",
        "SRC-0043",
        "SRC-0132"
      ],
      "aliases": [
        "英伟达",
        "NVIDIA"
      ]
    },
    {
      "id": "HW-0025",
      "name": "A10",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0138",
        "SRC-0137",
        "SRC-0136",
        "SRC-0135",
        "SRC-0134"
      ],
      "aliases": [
        "英伟达",
        "NVIDIA"
      ]
    },
    {
      "id": "HW-0026",
      "name": "RTX 6000 Ada",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0140",
        "SRC-0043",
        "SRC-0139"
      ],
      "aliases": [
        "英伟达",
        "NVIDIA"
      ]
    },
    {
      "id": "HW-0027",
      "name": "Jetson AGX Orin 64GB",
      "category": "soc",
      "status": "candidate",
      "scope": "shared-system; verify configuration",
      "source_ids": [
        "SRC-0143",
        "SRC-0141",
        "SRC-0142"
      ],
      "aliases": [
        "英伟达",
        "NVIDIA"
      ]
    },
    {
      "id": "HW-0028",
      "name": "RTX A6000",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0145",
        "SRC-0135",
        "SRC-0144"
      ],
      "aliases": [
        "英伟达",
        "NVIDIA"
      ]
    },
    {
      "id": "HW-0029",
      "name": "Apple M3 Max",
      "category": "soc",
      "status": "candidate",
      "scope": "shared-system; verify configuration",
      "source_ids": [
        "SRC-0146",
        "SRC-0147",
        "SRC-0148"
      ],
      "aliases": [
        "苹果",
        "Apple"
      ]
    },
    {
      "id": "HW-0030",
      "name": "MI300A",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0149"
      ],
      "aliases": [
        "超微半导体",
        "AMD"
      ]
    },
    {
      "id": "HW-0031",
      "name": "MI100",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0150"
      ],
      "aliases": [
        "超微半导体",
        "AMD"
      ]
    },
    {
      "id": "HW-0032",
      "name": "EPYC 9654",
      "category": "cpu",
      "status": "candidate",
      "scope": "host-memory-or-maximum-supported",
      "source_ids": [
        "SRC-0152",
        "SRC-0151"
      ],
      "aliases": [
        "超微半导体",
        "AMD"
      ]
    },
    {
      "id": "HW-0033",
      "name": "Xeon Max 9480",
      "category": "cpu",
      "status": "candidate",
      "scope": "host-memory-or-maximum-supported",
      "source_ids": [
        "SRC-0155",
        "SRC-0154",
        "SRC-0153"
      ],
      "aliases": [
        "英特尔",
        "Intel"
      ]
    },
    {
      "id": "HW-0034",
      "name": "Arc A770 16GB",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0156",
        "SRC-0157"
      ],
      "aliases": [
        "英特尔",
        "Intel"
      ]
    },
    {
      "id": "HW-0035",
      "name": "A64FX",
      "category": "cpu",
      "status": "candidate",
      "scope": "host-memory-or-maximum-supported",
      "source_ids": [
        "SRC-0159",
        "SRC-0158"
      ],
      "aliases": [
        "富士通"
      ]
    },
    {
      "id": "HW-0036",
      "name": "AmpereOne A192-32X",
      "category": "cpu",
      "status": "candidate",
      "scope": "host-memory-or-maximum-supported",
      "source_ids": [
        "SRC-0160",
        "SRC-0161"
      ],
      "aliases": []
    },
    {
      "id": "HW-0037",
      "name": "TPU v5p",
      "category": "accelerator",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0162"
      ],
      "aliases": [
        "谷歌",
        "Google"
      ]
    },
    {
      "id": "HW-0038",
      "name": "TPU v4",
      "category": "accelerator",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0163"
      ],
      "aliases": [
        "谷歌",
        "Google"
      ]
    },
    {
      "id": "HW-0039",
      "name": "AWS Trainium2",
      "category": "accelerator",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0165",
        "SRC-0164"
      ],
      "aliases": [
        "亚马逊",
        "AWS"
      ]
    },
    {
      "id": "HW-0040",
      "name": "AWS Inferentia2",
      "category": "accelerator",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0166"
      ],
      "aliases": [
        "亚马逊",
        "AWS"
      ]
    },
    {
      "id": "HW-0041",
      "name": "Meta MTIA v2",
      "category": "accelerator",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0167"
      ],
      "aliases": [
        "Meta"
      ]
    },
    {
      "id": "HW-0042",
      "name": "AWS Graviton4",
      "category": "cpu",
      "status": "existence-only",
      "scope": "host-memory-or-maximum-supported",
      "source_ids": [
        "SRC-0168"
      ],
      "aliases": [
        "亚马逊",
        "AWS"
      ]
    },
    {
      "id": "HW-0043",
      "name": "Ascend 910",
      "category": "accelerator",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0169"
      ],
      "aliases": [
        "华为",
        "昇腾"
      ]
    },
    {
      "id": "HW-0044",
      "name": "MTT S2000",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0171",
        "SRC-0170"
      ],
      "aliases": [
        "摩尔线程"
      ]
    },
    {
      "id": "HW-0045",
      "name": "MetaX C500",
      "category": "accelerator",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0172"
      ],
      "aliases": [
        "沐曦"
      ]
    },
    {
      "id": "HW-0046",
      "name": "Google TPU v6e",
      "category": "accelerator",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0173"
      ],
      "aliases": [
        "谷歌",
        "Google"
      ]
    },
    {
      "id": "HW-0047",
      "name": "NVIDIA A30",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0174",
        "SRC-0175"
      ],
      "aliases": [
        "英伟达",
        "NVIDIA"
      ]
    },
    {
      "id": "HW-0048",
      "name": "MI350X",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0400"
      ],
      "aliases": [
        "超威",
        "GPU",
        "CDNA4"
      ]
    },
    {
      "id": "HW-0049",
      "name": "MI355X",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0401"
      ],
      "aliases": [
        "超威",
        "GPU",
        "CDNA4"
      ]
    },
    {
      "id": "HW-0050",
      "name": "RTX PRO 6000 Blackwell Server Edition",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0402"
      ],
      "aliases": [
        "英伟达",
        "服务器版",
        "Blackwell"
      ]
    },
    {
      "id": "HW-0051",
      "name": "RTX PRO 6000 Blackwell Workstation Edition",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0403"
      ],
      "aliases": [
        "英伟达",
        "工作站版",
        "Blackwell"
      ]
    },
    {
      "id": "HW-0052",
      "name": "B300 (DGX B300 nominal GPU)",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0404"
      ],
      "aliases": [
        "英伟达",
        "GPU",
        "Blackwell Ultra"
      ]
    },
    {
      "id": "HW-0053",
      "name": "GeForce RTX 5090",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0417"
      ],
      "aliases": [
        "英伟达",
        "Blackwell",
        "桌面GPU"
      ]
    },
    {
      "id": "HW-0054",
      "name": "GeForce RTX 5080",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0417"
      ],
      "aliases": [
        "英伟达",
        "Blackwell",
        "桌面GPU"
      ]
    },
    {
      "id": "HW-0055",
      "name": "GeForce RTX 5070 Ti",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0417"
      ],
      "aliases": [
        "英伟达",
        "Blackwell",
        "桌面GPU"
      ]
    },
    {
      "id": "HW-0056",
      "name": "GeForce RTX 5070",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0417"
      ],
      "aliases": [
        "英伟达",
        "Blackwell",
        "桌面GPU"
      ]
    },
    {
      "id": "HW-0057",
      "name": "GeForce RTX 5060 Ti 16GB",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0417"
      ],
      "aliases": [
        "英伟达",
        "Blackwell",
        "桌面GPU"
      ]
    },
    {
      "id": "HW-0058",
      "name": "GeForce RTX 5060 Ti 8GB",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0417"
      ],
      "aliases": [
        "英伟达",
        "Blackwell",
        "桌面GPU"
      ]
    },
    {
      "id": "HW-0059",
      "name": "GeForce RTX 5060",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0417"
      ],
      "aliases": [
        "英伟达",
        "Blackwell",
        "桌面GPU"
      ]
    },
    {
      "id": "HW-0060",
      "name": "GeForce RTX 5050",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0417"
      ],
      "aliases": [
        "英伟达",
        "Blackwell",
        "桌面GPU"
      ]
    },
    {
      "id": "HW-0061",
      "name": "Radeon AI PRO R9700",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0418"
      ],
      "aliases": [
        "超威",
        "RDNA 4",
        "桌面GPU"
      ]
    },
    {
      "id": "HW-0062",
      "name": "Radeon RX 9070 XT",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0419"
      ],
      "aliases": [
        "超威",
        "RDNA 4",
        "桌面GPU"
      ]
    },
    {
      "id": "HW-0063",
      "name": "Arc B580",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0420"
      ],
      "aliases": [
        "英特尔",
        "Xe2",
        "桌面GPU"
      ]
    },
    {
      "id": "HW-0064",
      "name": "Arc B570",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0421"
      ],
      "aliases": [
        "英特尔",
        "Xe2",
        "桌面GPU"
      ]
    },
    {
      "id": "HW-0065",
      "name": "GeForce RTX 3090 Ti",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ampere"
      ]
    },
    {
      "id": "HW-0066",
      "name": "GeForce RTX 3090",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ampere"
      ]
    },
    {
      "id": "HW-0067",
      "name": "GeForce RTX 3080 Ti",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ampere"
      ]
    },
    {
      "id": "HW-0068",
      "name": "GeForce RTX 3080 12GB",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ampere"
      ]
    },
    {
      "id": "HW-0069",
      "name": "GeForce RTX 3080 10GB",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ampere"
      ]
    },
    {
      "id": "HW-0070",
      "name": "GeForce RTX 3070 Ti",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ampere"
      ]
    },
    {
      "id": "HW-0071",
      "name": "GeForce RTX 3070",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ampere"
      ]
    },
    {
      "id": "HW-0072",
      "name": "GeForce RTX 3060 Ti GDDR6",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ampere"
      ]
    },
    {
      "id": "HW-0073",
      "name": "GeForce RTX 3060 Ti GDDR6X",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ampere"
      ]
    },
    {
      "id": "HW-0074",
      "name": "GeForce RTX 3060 12GB",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ampere"
      ]
    },
    {
      "id": "HW-0075",
      "name": "GeForce RTX 3060 8GB",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ampere"
      ]
    },
    {
      "id": "HW-0076",
      "name": "GeForce RTX 3050 8GB",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ampere"
      ]
    },
    {
      "id": "HW-0077",
      "name": "GeForce RTX 3050 6GB",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ampere"
      ]
    },
    {
      "id": "HW-0078",
      "name": "GeForce RTX 4080 SUPER",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ada Lovelace"
      ]
    },
    {
      "id": "HW-0079",
      "name": "GeForce RTX 4080",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ada Lovelace"
      ]
    },
    {
      "id": "HW-0080",
      "name": "GeForce RTX 4070 Ti SUPER",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ada Lovelace"
      ]
    },
    {
      "id": "HW-0081",
      "name": "GeForce RTX 4070 Ti",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ada Lovelace"
      ]
    },
    {
      "id": "HW-0082",
      "name": "GeForce RTX 4070 SUPER",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ada Lovelace"
      ]
    },
    {
      "id": "HW-0083",
      "name": "GeForce RTX 4070 GDDR6",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ada Lovelace"
      ]
    },
    {
      "id": "HW-0084",
      "name": "GeForce RTX 4070 GDDR6X",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ada Lovelace"
      ]
    },
    {
      "id": "HW-0085",
      "name": "GeForce RTX 4060 Ti 16GB",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ada Lovelace"
      ]
    },
    {
      "id": "HW-0086",
      "name": "GeForce RTX 4060 Ti 8GB",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ada Lovelace"
      ]
    },
    {
      "id": "HW-0087",
      "name": "GeForce RTX 4060",
      "category": "gpu",
      "status": "candidate",
      "scope": "device-or-board; verify variant",
      "source_ids": [
        "SRC-0438"
      ],
      "aliases": [
        "英伟达",
        "桌面GPU",
        "Ada Lovelace"
      ]
    },
    {
      "id": "HW-0088",
      "name": "EPYC 9845",
      "category": "cpu",
      "status": "candidate",
      "scope": "shared-system; CPU socket memory channels; not GPU memory",
      "source_ids": [
        "SRC-0439"
      ],
      "aliases": [
        "超威",
        "霄龙",
        "服务器CPU",
        "Turin"
      ]
    },
    {
      "id": "HW-0089",
      "name": "EPYC 9755",
      "category": "cpu",
      "status": "candidate",
      "scope": "shared-system; CPU socket memory channels; not GPU memory",
      "source_ids": [
        "SRC-0439"
      ],
      "aliases": [
        "超威",
        "霄龙",
        "服务器CPU",
        "Turin"
      ]
    },
    {
      "id": "HW-0090",
      "name": "EPYC 9745",
      "category": "cpu",
      "status": "candidate",
      "scope": "shared-system; CPU socket memory channels; not GPU memory",
      "source_ids": [
        "SRC-0439"
      ],
      "aliases": [
        "超威",
        "霄龙",
        "服务器CPU",
        "Turin"
      ]
    },
    {
      "id": "HW-0091",
      "name": "EPYC 9655",
      "category": "cpu",
      "status": "candidate",
      "scope": "shared-system; CPU socket memory channels; not GPU memory",
      "source_ids": [
        "SRC-0439"
      ],
      "aliases": [
        "超威",
        "霄龙",
        "服务器CPU",
        "Turin"
      ]
    },
    {
      "id": "HW-0092",
      "name": "EPYC 9655P",
      "category": "cpu",
      "status": "candidate",
      "scope": "shared-system; CPU socket memory channels; not GPU memory",
      "source_ids": [
        "SRC-0439"
      ],
      "aliases": [
        "超威",
        "霄龙",
        "服务器CPU",
        "Turin"
      ]
    },
    {
      "id": "HW-0093",
      "name": "EPYC 9575F",
      "category": "cpu",
      "status": "candidate",
      "scope": "shared-system; CPU socket memory channels; not GPU memory",
      "source_ids": [
        "SRC-0439"
      ],
      "aliases": [
        "超威",
        "霄龙",
        "服务器CPU",
        "Turin"
      ]
    },
    {
      "id": "HW-0094",
      "name": "EPYC 9555",
      "category": "cpu",
      "status": "candidate",
      "scope": "shared-system; CPU socket memory channels; not GPU memory",
      "source_ids": [
        "SRC-0439"
      ],
      "aliases": [
        "超威",
        "霄龙",
        "服务器CPU",
        "Turin"
      ]
    },
    {
      "id": "HW-0095",
      "name": "EPYC 9555P",
      "category": "cpu",
      "status": "candidate",
      "scope": "shared-system; CPU socket memory channels; not GPU memory",
      "source_ids": [
        "SRC-0439"
      ],
      "aliases": [
        "超威",
        "霄龙",
        "服务器CPU",
        "Turin"
      ]
    },
    {
      "id": "HW-0096",
      "name": "EPYC 9455",
      "category": "cpu",
      "status": "candidate",
      "scope": "shared-system; CPU socket memory channels; not GPU memory",
      "source_ids": [
        "SRC-0439"
      ],
      "aliases": [
        "超威",
        "霄龙",
        "服务器CPU",
        "Turin"
      ]
    },
    {
      "id": "HW-0097",
      "name": "EPYC 9355P",
      "category": "cpu",
      "status": "candidate",
      "scope": "shared-system; CPU socket memory channels; not GPU memory",
      "source_ids": [
        "SRC-0439"
      ],
      "aliases": [
        "超威",
        "霄龙",
        "服务器CPU",
        "Turin"
      ]
    },
    {
      "id": "HW-0098",
      "name": "EPYC 9255",
      "category": "cpu",
      "status": "candidate",
      "scope": "shared-system; CPU socket memory channels; not GPU memory",
      "source_ids": [
        "SRC-0439"
      ],
      "aliases": [
        "超威",
        "霄龙",
        "服务器CPU",
        "Turin"
      ]
    }
  ],
  "models": [
    {
      "id": "MDL-QWEN2.5-7B-INSTRUCT-D1E200F",
      "name": "Qwen2.5-7B-Instruct",
      "category": "dense",
      "status": "frozen-config-recorded",
      "scope": "gqa",
      "revision": "d1e200fcf95ef0d4326873ddf63e5562d5f1fdbb",
      "source_ids": [
        "SRC-0029",
        "SRC-0038",
        "SRC-0085",
        "SRC-0086",
        "SRC-0087"
      ],
      "aliases": [
        "通义千问",
        "稠密模型",
        "分组查询注意力"
      ]
    },
    {
      "id": "MDL-QWEN2.5-72B-INSTRUCT-F073433",
      "name": "Qwen2.5-72B-Instruct",
      "category": "dense",
      "status": "frozen-config-recorded",
      "scope": "gqa",
      "revision": "f073433cb484002b27d7a84e8bce1c7435e14a1c",
      "source_ids": [
        "SRC-0036",
        "SRC-0039",
        "SRC-0088",
        "SRC-0089",
        "SRC-0087",
        "SRC-0090"
      ],
      "aliases": [
        "通义千问",
        "稠密模型",
        "分组查询注意力"
      ]
    },
    {
      "id": "MDL-0003",
      "name": "Qwen3-32B",
      "category": "dense",
      "status": "reported-config-observation",
      "scope": "gqa",
      "revision": "9216db5781bf21249d130ec9da846c4624c16137",
      "source_ids": [
        "SRC-0091",
        "SRC-0092",
        "SRC-0093",
        "SRC-0256",
        "SRC-0255",
        "SRC-0257"
      ],
      "aliases": [
        "通义千问",
        "稠密模型",
        "分组查询注意力"
      ]
    },
    {
      "id": "MDL-0004",
      "name": "Llama-3.1-8B-Instruct",
      "category": "dense",
      "status": "restricted-config",
      "scope": "gqa",
      "revision": "0e9e39f249a16976918f6564b8830bc894c89659",
      "source_ids": [
        "SRC-0094",
        "SRC-0095",
        "SRC-0096",
        "SRC-0258",
        "SRC-0260",
        "SRC-0259"
      ],
      "aliases": [
        "稠密模型",
        "分组查询注意力"
      ]
    },
    {
      "id": "MDL-0005",
      "name": "Llama-3.3-70B-Instruct",
      "category": "dense",
      "status": "restricted-config",
      "scope": "gqa",
      "revision": "6f6073b423013f6a7d4d9f39144961bfbfbc386b",
      "source_ids": [
        "SRC-0094",
        "SRC-0097",
        "SRC-0096",
        "SRC-0261",
        "SRC-0263",
        "SRC-0262"
      ],
      "aliases": [
        "稠密模型",
        "分组查询注意力"
      ]
    },
    {
      "id": "MDL-DEEPSEEK-V2-D734100",
      "name": "DeepSeek-V2",
      "category": "moe",
      "status": "frozen-config-recorded",
      "scope": "mla",
      "revision": "d7341000df4bf20ca2b0935b29c929305e7ece6e",
      "source_ids": [
        "SRC-0037",
        "SRC-0027",
        "SRC-0098",
        "SRC-0099",
        "SRC-0100"
      ],
      "aliases": [
        "深度求索",
        "混合专家",
        "多头潜在注意力"
      ]
    },
    {
      "id": "MDL-0007",
      "name": "DeepSeek-V3",
      "category": "moe",
      "status": "reported-config-observation",
      "scope": "mla",
      "revision": "e815299b0bcbac849fa540c768ef21845365c9eb",
      "source_ids": [
        "SRC-0101",
        "SRC-0102",
        "SRC-0103",
        "SRC-0104",
        "SRC-0126",
        "SRC-0264",
        "SRC-0266",
        "SRC-0265"
      ],
      "aliases": [
        "深度求索",
        "混合专家",
        "多头潜在注意力"
      ]
    },
    {
      "id": "MDL-0008",
      "name": "DeepSeek-R1",
      "category": "moe",
      "status": "reported-config-observation",
      "scope": "mla",
      "revision": "56d4cbbb4d29f4355bab4b9a39ccb717a14ad5ad",
      "source_ids": [
        "SRC-0105",
        "SRC-0106",
        "SRC-0103",
        "SRC-0267",
        "SRC-0269",
        "SRC-0268"
      ],
      "aliases": [
        "深度求索",
        "混合专家",
        "多头潜在注意力"
      ]
    },
    {
      "id": "MDL-0009",
      "name": "Mistral-7B-Instruct-v0.3",
      "category": "dense",
      "status": "reported-config-observation",
      "scope": "gqa",
      "revision": "c170c708c41dac9275d15a8fff4eca08d52bab71",
      "source_ids": [
        "SRC-0107",
        "SRC-0108",
        "SRC-0109",
        "SRC-0270",
        "SRC-0272",
        "SRC-0271"
      ],
      "aliases": [
        "稠密模型",
        "分组查询注意力"
      ]
    },
    {
      "id": "MDL-0010",
      "name": "Mixtral-8x7B-Instruct-v0.1",
      "category": "moe",
      "status": "reported-config-observation",
      "scope": "gqa",
      "revision": "602298b38fe326f77cfaa480a57cd0494aaf3bfb",
      "source_ids": [
        "SRC-0110",
        "SRC-0111",
        "SRC-0112",
        "SRC-0273",
        "SRC-0275",
        "SRC-0274"
      ],
      "aliases": [
        "混合专家",
        "分组查询注意力"
      ]
    },
    {
      "id": "MDL-0011",
      "name": "Gemma-2-9b-it",
      "category": "dense",
      "status": "restricted-config",
      "scope": "gqa",
      "revision": "11c9b309abf73637e4b6f9a3fa1e92e615547819",
      "source_ids": [
        "SRC-0113",
        "SRC-0114",
        "SRC-0276",
        "SRC-0278",
        "SRC-0277"
      ],
      "aliases": [
        "谷歌",
        "稠密模型",
        "分组查询注意力"
      ]
    },
    {
      "id": "MDL-0012",
      "name": "gpt-oss-120b",
      "category": "moe",
      "status": "reported-config-observation",
      "scope": "gqa",
      "revision": "b5c939de8f754692c1647ca79fbf85e8c1e70f8a",
      "source_ids": [
        "SRC-0115",
        "SRC-0116",
        "SRC-0117",
        "SRC-0279",
        "SRC-0281",
        "SRC-0280"
      ],
      "aliases": [
        "混合专家",
        "分组查询注意力"
      ]
    },
    {
      "id": "MDL-0013",
      "name": "OPT-6.7b",
      "category": "dense",
      "status": "reported-config-observation",
      "scope": "mha",
      "revision": "a45aa65bbeb77c1558bc99bedc6779195462dab0",
      "source_ids": [
        "SRC-0118",
        "SRC-0119",
        "SRC-0120",
        "SRC-0121",
        "SRC-0282",
        "SRC-0284",
        "SRC-0283"
      ],
      "aliases": [
        "稠密模型"
      ]
    },
    {
      "id": "MDL-0014",
      "name": "Falcon-7B-Instruct",
      "category": "dense",
      "status": "reported-config-observation",
      "scope": "mqa",
      "revision": "8782b5c5d8c9290412416618f36a133653e85285",
      "source_ids": [
        "SRC-0122",
        "SRC-0123",
        "SRC-0124",
        "SRC-0285",
        "SRC-0287",
        "SRC-0286"
      ],
      "aliases": [
        "稠密模型"
      ]
    },
    {
      "id": "MDL-0015",
      "name": "Qwen3-8B",
      "category": "dense",
      "status": "reported-config-observation",
      "scope": "gqa",
      "revision": "b968826d9c46dd6066d109eabc6255188de91218",
      "source_ids": [
        "SRC-0179",
        "SRC-0176",
        "SRC-0178",
        "SRC-0177",
        "SRC-0093"
      ],
      "aliases": [
        "通义千问",
        "稠密模型",
        "分组查询注意力"
      ]
    },
    {
      "id": "MDL-0016",
      "name": "Qwen2.5-Coder-32B-Instruct",
      "category": "dense",
      "status": "reported-config-observation",
      "scope": "gqa",
      "revision": "381fc969f78efac66bc87ff7ddeadb7e73c218a7",
      "source_ids": [
        "SRC-0184",
        "SRC-0181",
        "SRC-0183",
        "SRC-0182",
        "SRC-0180"
      ],
      "aliases": [
        "通义千问",
        "稠密模型",
        "分组查询注意力"
      ]
    },
    {
      "id": "MDL-0017",
      "name": "Qwen2.5-VL-72B-Instruct",
      "category": "dense",
      "status": "reported-config-observation",
      "scope": "gqa",
      "revision": "89c86200743eec961a297729e7990e8f2ddbc4c5",
      "source_ids": [
        "SRC-0189",
        "SRC-0186",
        "SRC-0188",
        "SRC-0187",
        "SRC-0185"
      ],
      "aliases": [
        "通义千问",
        "稠密模型",
        "分组查询注意力"
      ]
    },
    {
      "id": "MDL-0018",
      "name": "Llama-3.2-1B-Instruct",
      "category": "dense",
      "status": "restricted-config",
      "scope": "gqa",
      "revision": "9213176726f574b556790deb65791e0c5aa438b6",
      "source_ids": [
        "SRC-0094",
        "SRC-0192",
        "SRC-0190",
        "SRC-0193",
        "SRC-0191"
      ],
      "aliases": [
        "稠密模型",
        "分组查询注意力"
      ]
    },
    {
      "id": "MDL-0019",
      "name": "Llama-3.2-3B-Instruct",
      "category": "dense",
      "status": "restricted-config",
      "scope": "gqa",
      "revision": "0cb88a4f764b7a12671c53f0838cd831a0843b95",
      "source_ids": [
        "SRC-0094",
        "SRC-0196",
        "SRC-0194",
        "SRC-0193",
        "SRC-0195"
      ],
      "aliases": [
        "稠密模型",
        "分组查询注意力"
      ]
    },
    {
      "id": "MDL-0020",
      "name": "Llama-3.2-11B-Vision-Instruct",
      "category": "dense",
      "status": "restricted-config",
      "scope": "gqa",
      "revision": "9eb2daaa8597bf192a8b0e73f848f3a102794df5",
      "source_ids": [
        "SRC-0094",
        "SRC-0199",
        "SRC-0197",
        "SRC-0200",
        "SRC-0198"
      ],
      "aliases": [
        "稠密模型",
        "分组查询注意力"
      ]
    },
    {
      "id": "MDL-0021",
      "name": "Llama-4-Scout-17B-16E-Instruct",
      "category": "moe",
      "status": "revision-pending",
      "scope": null,
      "revision": null,
      "source_ids": [
        "SRC-0203",
        "SRC-0204",
        "SRC-0201",
        "SRC-0205",
        "SRC-0202",
        "SRC-0437"
      ],
      "aliases": [
        "混合专家"
      ]
    },
    {
      "id": "MDL-0022",
      "name": "Llama-4-Maverick-17B-128E-Instruct",
      "category": "moe",
      "status": "restricted-config",
      "scope": null,
      "revision": "73d14711bcc77c16df3470856949c3764056b617",
      "source_ids": [
        "SRC-0208",
        "SRC-0204",
        "SRC-0206",
        "SRC-0205",
        "SRC-0207"
      ],
      "aliases": [
        "混合专家"
      ]
    },
    {
      "id": "MDL-0023",
      "name": "DeepSeek-V3.1",
      "category": "moe",
      "status": "reported-config-observation",
      "scope": "mla",
      "revision": "c0781d039fb7a1ba2abc4add0bdc293e92d2b8db",
      "source_ids": [
        "SRC-0213",
        "SRC-0210",
        "SRC-0209",
        "SRC-0212",
        "SRC-0214",
        "SRC-0211",
        "SRC-0103"
      ],
      "aliases": [
        "深度求索",
        "混合专家",
        "多头潜在注意力"
      ]
    },
    {
      "id": "MDL-0024",
      "name": "DeepSeek-V3.2",
      "category": "moe",
      "status": "reported-config-observation",
      "scope": "mla",
      "revision": "a7e62ac04ecb2c0a54d736dc46601c5606cf10a6",
      "source_ids": [
        "SRC-0219",
        "SRC-0217",
        "SRC-0216",
        "SRC-0215",
        "SRC-0220",
        "SRC-0218"
      ],
      "aliases": [
        "深度求索",
        "混合专家",
        "多头潜在注意力"
      ]
    },
    {
      "id": "MDL-0025",
      "name": "Kimi-K2-Instruct",
      "category": "moe",
      "status": "reported-config-observation",
      "scope": "mla",
      "revision": "fd1984e2b7a3350dbf7305fe73a4ede25c14de50",
      "source_ids": [
        "SRC-0225",
        "SRC-0223",
        "SRC-0222",
        "SRC-0221",
        "SRC-0226",
        "SRC-0224"
      ],
      "aliases": [
        "月之暗面",
        "混合专家",
        "多头潜在注意力"
      ]
    },
    {
      "id": "MDL-0026",
      "name": "GLM-4.5",
      "category": "moe",
      "status": "reported-config-observation",
      "scope": "gqa",
      "revision": "cbb2c7cfb52fa128a9660cb1a7a78e017899e115",
      "source_ids": [
        "SRC-0231",
        "SRC-0229",
        "SRC-0228",
        "SRC-0230",
        "SRC-0232",
        "SRC-0227"
      ],
      "aliases": [
        "智谱",
        "混合专家",
        "分组查询注意力"
      ]
    },
    {
      "id": "MDL-0027",
      "name": "Mistral-Large-Instruct-2407",
      "category": "dense",
      "status": "restricted-config",
      "scope": null,
      "revision": "a286006d554cb37a61d13c7ae61bc90cc1d372fc",
      "source_ids": [
        "SRC-0235",
        "SRC-0234",
        "SRC-0238",
        "SRC-0233",
        "SRC-0236",
        "SRC-0237"
      ],
      "aliases": [
        "稠密模型"
      ]
    },
    {
      "id": "MDL-0028",
      "name": "Mixtral-8x22B-Instruct-v0.1",
      "category": "moe",
      "status": "reported-config-observation",
      "scope": "gqa",
      "revision": "cc88a6cc19fbd17d9f1c0ee0b0d70a748dce698d",
      "source_ids": [
        "SRC-0240",
        "SRC-0241",
        "SRC-0239",
        "SRC-0243",
        "SRC-0242"
      ],
      "aliases": [
        "混合专家",
        "分组查询注意力"
      ]
    },
    {
      "id": "MDL-0029",
      "name": "Gemma-3-27b-it",
      "category": "dense",
      "status": "restricted-config",
      "scope": "gqa",
      "revision": "005ad3404e59d6023443cb575daa05336842228a",
      "source_ids": [
        "SRC-0246",
        "SRC-0244",
        "SRC-0248",
        "SRC-0245",
        "SRC-0247"
      ],
      "aliases": [
        "谷歌",
        "稠密模型",
        "分组查询注意力"
      ]
    },
    {
      "id": "MDL-0030",
      "name": "Phi-4",
      "category": "dense",
      "status": "reported-config-observation",
      "scope": "gqa",
      "revision": "2db69c1c3e91a05d2c64a3185acfbaf36f744e25",
      "source_ids": [
        "SRC-0251",
        "SRC-0253",
        "SRC-0250",
        "SRC-0254",
        "SRC-0249",
        "SRC-0252"
      ],
      "aliases": [
        "微软",
        "稠密模型",
        "分组查询注意力"
      ]
    },
    {
      "id": "MDL-0031",
      "name": "Qwen3-235B-A22B-Instruct-2507",
      "category": "moe",
      "status": "pinned-config-fields-verified",
      "scope": "gqa",
      "revision": "850026973460d40368212eb5cc8ac84695bdcd18",
      "source_ids": [
        "SRC-0309",
        "SRC-0310",
        "SRC-0375",
        "SRC-0376"
      ],
      "aliases": [
        "通义千问",
        "混合专家",
        "分组查询注意力"
      ]
    },
    {
      "id": "MDL-0032",
      "name": "Qwen3-4B",
      "category": "dense",
      "status": "pinned-config-fields-verified",
      "scope": "gqa",
      "revision": "9e1b55c76f4b5bf0d14d37da8010110060f512e0",
      "source_ids": [
        "SRC-0430",
        "SRC-0434"
      ],
      "aliases": [
        "通义千问",
        "小型语言模型"
      ]
    },
    {
      "id": "MDL-0033",
      "name": "Qwen3-14B",
      "category": "dense",
      "status": "pinned-config-fields-verified",
      "scope": "gqa",
      "revision": "c321b93f1a796e6c92322019caa857d961b089eb",
      "source_ids": [
        "SRC-0431",
        "SRC-0435"
      ],
      "aliases": [
        "通义千问",
        "小型语言模型"
      ]
    },
    {
      "id": "MDL-0034",
      "name": "Qwen2.5-1.5B-Instruct",
      "category": "dense",
      "status": "revision-located",
      "scope": "gqa",
      "revision": "989aa7980e4cf806f80c7fef2b1adb7bc71aa306",
      "source_ids": [
        "SRC-0432",
        "SRC-0436"
      ],
      "aliases": [
        "通义千问",
        "小型语言模型"
      ]
    },
    {
      "id": "MDL-0035",
      "name": "GPT-2 (openai-community/gpt2)",
      "category": "dense",
      "status": "revision-located",
      "scope": null,
      "revision": "607a30d783dfa663caf39e06633721c8d4cfcd7e",
      "source_ids": [
        "SRC-0433"
      ],
      "aliases": [
        "历史语言模型",
        "GPT2"
      ]
    }
  ],
  "sources": [
    {
      "id": "SRC-0001",
      "name": "MIT 6.004 Computation Structures",
      "category": "K01",
      "status": "publisher-policy-identified",
      "scope": "2017",
      "url": "https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/"
    },
    {
      "id": "SRC-0002",
      "name": "UC Berkeley CS61C",
      "category": "K01",
      "status": "pending",
      "scope": "2026",
      "url": "https://notes.cs61c.org/"
    },
    {
      "id": "SRC-0003",
      "name": "Operating Systems: Three Easy Pieces",
      "category": "K07",
      "status": "pending",
      "scope": "1.10",
      "url": "https://pages.cs.wisc.edu/~remzi/OSTEP/"
    },
    {
      "id": "SRC-0004",
      "name": "Stanford CS336",
      "category": "K09",
      "status": "pending",
      "scope": "2026",
      "url": "https://cs336.stanford.edu/"
    },
    {
      "id": "SRC-0005",
      "name": "Hugging Face LLM Course",
      "category": "K09",
      "status": "publisher-policy-identified",
      "scope": "rolling",
      "url": "https://huggingface.co/learn/llm-course/"
    },
    {
      "id": "SRC-0006",
      "name": "CUDA Programming Guide",
      "category": "K07",
      "status": "pending",
      "scope": "rolling",
      "url": "https://docs.nvidia.com/cuda/cuda-programming-guide/"
    },
    {
      "id": "SRC-0007",
      "name": "AMD ROCm compatibility matrix",
      "category": "K07",
      "status": "pending",
      "scope": "rolling",
      "url": "https://rocm.docs.amd.com/en/latest/compatibility/compatibility-matrix.html"
    },
    {
      "id": "SRC-0008",
      "name": "MLPerf Inference Datacenter",
      "category": "K11",
      "status": "pending",
      "scope": "6.1",
      "url": "https://mlcommons.org/benchmarks/inference-datacenter/"
    },
    {
      "id": "SRC-0009",
      "name": "NVM Express Specifications",
      "category": "K04",
      "status": "pending",
      "scope": "rolling",
      "url": "https://nvmexpress.org/specifications/"
    },
    {
      "id": "SRC-0010",
      "name": "CXL Specification",
      "category": "K04",
      "status": "pending",
      "scope": "4.0 entry",
      "url": "https://computeexpresslink.org/cxl-specification/"
    },
    {
      "id": "SRC-0011",
      "name": "Attention Is All You Need",
      "category": "K08",
      "status": "pending",
      "scope": "arXiv v7",
      "url": "https://arxiv.org/abs/1706.03762"
    },
    {
      "id": "SRC-0012",
      "name": "FlashAttention",
      "category": "K11",
      "status": "pending",
      "scope": "arXiv v2",
      "url": "https://arxiv.org/abs/2205.14135"
    },
    {
      "id": "SRC-0013",
      "name": "MIT 6.004 Computation Structures historical course",
      "category": "K01",
      "status": "publisher-policy-identified",
      "scope": "2009",
      "url": "https://ocw.mit.edu/courses/6-004-computation-structures-spring-2009/"
    },
    {
      "id": "SRC-0014",
      "name": "IEEE IRDS 2024 Edition",
      "category": "K02",
      "status": "pending",
      "scope": "2024",
      "url": "https://irds.ieee.org/editions/irds2024/"
    },
    {
      "id": "SRC-0015",
      "name": "RISC-V Instruction Set Manual: Unprivileged Architecture",
      "category": "K03",
      "status": "publisher-policy-identified",
      "scope": "20240411",
      "url": "https://docs.riscv.org/reference/isa/v20240411/unpriv/unpriv-index.html"
    },
    {
      "id": "SRC-0016",
      "name": "NVIDIA NCCL Networking Troubleshooting",
      "category": "K05",
      "status": "pending",
      "scope": "archive nccl_2326; page heading 2.32.3",
      "url": "https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2326/user-guide/docs/troubleshooting/networking_troubleshooting.html"
    },
    {
      "id": "SRC-0017",
      "name": "Open Compute Project Cooling Environments",
      "category": "K06",
      "status": "pending",
      "scope": "dynamic index observed 2026-12-08",
      "url": "https://www.opencompute.org/projects/cooling-environments/"
    },
    {
      "id": "SRC-0018",
      "name": "Model Context Protocol Specification",
      "category": "K10",
      "status": "pending",
      "scope": "2025-11-25",
      "url": "https://modelcontextprotocol.io/specification/2025-11-25"
    },
    {
      "id": "SRC-0019",
      "name": "SIA 2026 State of the U.S. Semiconductor Industry",
      "category": "K12",
      "status": "pending",
      "scope": "2026",
      "url": "https://www.semiconductors.org/2026-state-of-the-u-s-semiconductor-industry/"
    },
    {
      "id": "SRC-0020",
      "name": "SIA 2025 State of the U.S. Semiconductor Industry",
      "category": "K12",
      "status": "pending",
      "scope": "2025",
      "url": "https://www.semiconductors.org/2025-state-of-the-u-s-semiconductor-industry/"
    },
    {
      "id": "SRC-0021",
      "name": "Roofline: An Insightful Visual Performance Model for Floating-Point Programs and Multicore Architectures",
      "category": "K11",
      "status": "pending",
      "scope": "EECS-2008-134",
      "url": "https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-134.html"
    },
    {
      "id": "SRC-0022",
      "name": "FP8 Formats for Deep Learning",
      "category": "K09",
      "status": "pending",
      "scope": "v2, 2022-09-29",
      "url": "https://arxiv.org/abs/2209.05433v2"
    },
    {
      "id": "SRC-0023",
      "name": "Recipes for Pre-training LLMs with MXFP8",
      "category": "K09",
      "status": "pending",
      "scope": "v2, 2025-08-18",
      "url": "https://arxiv.org/abs/2506.08027v2"
    },
    {
      "id": "SRC-0024",
      "name": "QLoRA: Efficient Finetuning of Quantized LLMs",
      "category": "K09",
      "status": "pending",
      "scope": "v1, 2023-05-23",
      "url": "https://arxiv.org/abs/2305.14314v1"
    },
    {
      "id": "SRC-0025",
      "name": "GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints",
      "category": "K08",
      "status": "pending",
      "scope": "v3, 2023-12-23",
      "url": "https://arxiv.org/abs/2305.13245v3"
    },
    {
      "id": "SRC-0026",
      "name": "Fast Transformer Decoding: One Write-Head is All You Need",
      "category": "K08",
      "status": "pending",
      "scope": "v1, 2019-11-06",
      "url": "https://arxiv.org/abs/1911.02150v1"
    },
    {
      "id": "SRC-0027",
      "name": "DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model",
      "category": "K09",
      "status": "pending",
      "scope": "v5, 2024-06-19",
      "url": "https://arxiv.org/abs/2405.04434v5"
    },
    {
      "id": "SRC-0028",
      "name": "NVIDIA DGX Spark Hardware Overview",
      "category": "K06",
      "status": "pending",
      "scope": "dynamic page observed 2026-12-08",
      "url": "https://docs.nvidia.com/dgx/dgx-spark/hardware.html"
    },
    {
      "id": "SRC-0029",
      "name": "Qwen2.5-7B-Instruct config.json",
      "category": "K09",
      "status": "pending",
      "scope": "d1e200fcf95ef0d4326873ddf63e5562d5f1fdbb",
      "url": "https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/d1e200fcf95ef0d4326873ddf63e5562d5f1fdbb/config.json"
    },
    {
      "id": "SRC-0030",
      "name": "llama.cpp model format documentation",
      "category": "K07",
      "status": "pending",
      "scope": "dynamic master observed 2026-12-08",
      "url": "https://github.com/ggml-org/llama.cpp/blob/master/docs/models.md"
    },
    {
      "id": "SRC-0031",
      "name": "llama-bench README",
      "category": "K11",
      "status": "pending",
      "scope": "dynamic master observed 2026-12-08",
      "url": "https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md"
    },
    {
      "id": "SRC-0032",
      "name": "NVIDIA HGX H100/H200/B200 reference architecture: GPU specifications",
      "category": "K03",
      "status": "pending",
      "scope": "dynamic; Table 1 observed 2026-12-08",
      "url": "https://docs.nvidia.com/reference-architectures/hgx-ai-factory-h100-h200-b200/components"
    },
    {
      "id": "SRC-0033",
      "name": "AMD Instinct MI300X specifications",
      "category": "K03",
      "status": "pending",
      "scope": "MI300X product page observed 2026-12-08",
      "url": "https://www.amd.com/en/products/accelerators/instinct/mi300/mi300x.html"
    },
    {
      "id": "SRC-0034",
      "name": "AMD Radeon RX 7900 XTX specifications",
      "category": "K03",
      "status": "pending",
      "scope": "RX 7900 XTX product page observed 2026-12-08",
      "url": "https://www.amd.com/en/products/graphics/desktops/radeon/7000-series/amd-radeon-rx-7900xtx.html"
    },
    {
      "id": "SRC-0035",
      "name": "Intel Gaudi 3 announcement",
      "category": "K03",
      "status": "pending",
      "scope": "2024 announcement",
      "url": "https://www.intel.com/content/www/us/en/newsroom/news/vision-2024-gaudi-3-ai-accelerator.html"
    },
    {
      "id": "SRC-0036",
      "name": "Qwen2.5-72B-Instruct config.json",
      "category": "K09",
      "status": "pending",
      "scope": "f073433cb484002b27d7a84e8bce1c7435e14a1c",
      "url": "https://huggingface.co/Qwen/Qwen2.5-72B-Instruct/blob/f073433cb484002b27d7a84e8bce1c7435e14a1c/config.json"
    },
    {
      "id": "SRC-0037",
      "name": "DeepSeek-V2 config.json",
      "category": "K09",
      "status": "pending",
      "scope": "d7341000df4bf20ca2b0935b29c929305e7ece6e",
      "url": "https://huggingface.co/deepseek-ai/DeepSeek-V2/blob/d7341000df4bf20ca2b0935b29c929305e7ece6e/config.json"
    },
    {
      "id": "SRC-0038",
      "name": "Qwen2.5-7B-Instruct model card",
      "category": "K09",
      "status": "pending",
      "scope": "dynamic card observed 2026-12-08",
      "url": "https://huggingface.co/Qwen/Qwen2.5-7B-Instruct"
    },
    {
      "id": "SRC-0039",
      "name": "Qwen2.5-72B-Instruct model card",
      "category": "K09",
      "status": "pending",
      "scope": "dynamic card observed 2026-12-08",
      "url": "https://huggingface.co/Qwen/Qwen2.5-72B-Instruct"
    },
    {
      "id": "SRC-0040",
      "name": "A100 80GB：A100 product page, specifications table（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "A100 product page, specifications table",
      "url": "https://www.nvidia.com/en-us/data-center/a100/"
    },
    {
      "id": "SRC-0041",
      "name": "A100 80GB：NVIDIA Ampere Architecture In-Depth blog（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "NVIDIA Ampere Architecture In-Depth blog",
      "url": "https://developer.nvidia.com/blog/nvidia-ampere-architecture-in-depth/"
    },
    {
      "id": "SRC-0042",
      "name": "L40S：L40S product page, Specifications（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "L40S product page, Specifications",
      "url": "https://www.nvidia.com/en-us/data-center/l40s/"
    },
    {
      "id": "SRC-0043",
      "name": "L40S：NVIDIA Ada GPU Architecture whitepaper v2.02（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "NVIDIA Ada GPU Architecture whitepaper v2.02",
      "url": "https://images.nvidia.com/aem-dam/Solutions/geforce/ada/nvidia-ada-gpu-architecture.pdf"
    },
    {
      "id": "SRC-0044",
      "name": "L40S：NVIDIA press release, Aug 08 2023（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "NVIDIA press release, Aug 08 2023",
      "url": "https://investor.nvidia.com/news/press-release-details/2023/NVIDIA-Global-Data-Center-System-Manufacturers-to-Supercharge-Generative-AI-and-Industrial-Digitalization/default.aspx"
    },
    {
      "id": "SRC-0045",
      "name": "RTX 4090：RTX 4090 product page (Total Graphics Power 450W)（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "RTX 4090 product page (Total Graphics Power 450W)",
      "url": "https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4090/"
    },
    {
      "id": "SRC-0046",
      "name": "RTX 4090：GeForce RTX 40 Series announcement (1.32 Tensor-petaFLOPS FP8)（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "GeForce RTX 40 Series announcement (1.32 Tensor-petaFLOPS FP8)",
      "url": "https://www.nvidia.com/en-us/geforce/news/gfecnt/20229/rtx-40-series-graphics-cards-announcements/"
    },
    {
      "id": "SRC-0047",
      "name": "T4：NVIDIA T4 Tensor Core GPU Datasheet (Dec18/Mar19)（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "NVIDIA T4 Tensor Core GPU Datasheet (Dec18/Mar19)",
      "url": "https://www.nvidia.com/content/dam/en-zz/Solutions/Data-Center/tesla-t4/t4-tensor-core-datasheet.pdf"
    },
    {
      "id": "SRC-0048",
      "name": "T4：NVIDIA T4 Product Brief PB-09256-001_v03, Table 2（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "NVIDIA T4 Product Brief PB-09256-001_v03, Table 2",
      "url": "https://www.nvidia.com/content/dam/en-zz/Solutions/Data-Center/tesla-product-literature/T4%20Product%20Brief.pdf"
    },
    {
      "id": "SRC-0049",
      "name": "V100 SXM 32GB：NVIDIA Tesla V100 datasheet, Mar18（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "NVIDIA Tesla V100 datasheet, Mar18",
      "url": "https://images.nvidia.cn/content/technologies/volta/pdf/tesla-volta-v100-datasheet-letter-fnl-web.pdf"
    },
    {
      "id": "SRC-0050",
      "name": "V100 SXM 32GB：NVIDIA Tesla V100 GPU Architecture whitepaper WP-08608-001_v1.1, Aug 2017（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "NVIDIA Tesla V100 GPU Architecture whitepaper WP-08608-001_v1.1, Aug 2017",
      "url": "https://www.nvidia.com/object/volta-architecture-whitepaper.html"
    },
    {
      "id": "SRC-0051",
      "name": "Grace CPU (GH200)：Parabricks v4.4.0, last updated 2025-01-13（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "Parabricks v4.4.0, last updated 2025-01-13",
      "url": "https://docs.nvidia.com/clara/parabricks/4.4.0/gracehopper.html"
    },
    {
      "id": "SRC-0052",
      "name": "Grace CPU (GH200)：Grace Performance Tuning Guide（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "Grace Performance Tuning Guide",
      "url": "https://docs.nvidia.com/dccpu/grace-perf-tuning-guide/index.html"
    },
    {
      "id": "SRC-0053",
      "name": "Grace CPU (GH200)：Press release 28 May 2023 (COMPUTEX)（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "Press release 28 May 2023 (COMPUTEX)",
      "url": "https://investor.nvidia.com/news/press-release-details/2023/NVIDIA-Grace-Hopper-Superchips-Designed-for-Accelerated-Generative-AI-Enter-Full-Production/default.aspx"
    },
    {
      "id": "SRC-0054",
      "name": "MI325X：AMD Instinct MI325X Accelerator Data Sheet (GD-83, ©2025)（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "AMD Instinct MI325X Accelerator Data Sheet (GD-83, ©2025)",
      "url": "https://www.amd.com/content/dam/amd/en/documents/instinct-tech-docs/product-briefs/instinct-mi325x-datasheet.pdf"
    },
    {
      "id": "SRC-0055",
      "name": "MI325X：AMD Instinct MI325X Platform product page (Launch Date 10/10/2024)（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "AMD Instinct MI325X Platform product page (Launch Date 10/10/2024)",
      "url": "https://www.amd.com/en/products/accelerators/instinct/mi300/mi325x/platform.html"
    },
    {
      "id": "SRC-0056",
      "name": "MI325X：AMD Instinct MI325X Accelerators product page（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "AMD Instinct MI325X Accelerators product page",
      "url": "https://www.amd.com/en/products/accelerators/instinct/mi300/mi325x.html"
    },
    {
      "id": "SRC-0057",
      "name": "MI250X：AMD Instinct MI250X Accelerators product page（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "AMD Instinct MI250X Accelerators product page",
      "url": "https://www.amd.com/en/products/accelerators/instinct/mi200/mi250x.html"
    },
    {
      "id": "SRC-0058",
      "name": "MI250X：AMD Instinct MI300X Data Sheet footnote: 'The MI200 Series does not support TF32, FP8, or sparsity'（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "AMD Instinct MI300X Data Sheet footnote: 'The MI200 Series does not support TF32, FP8, or sparsity'",
      "url": "https://www.amd.com/content/dam/amd/en/documents/instinct-tech-docs/data-sheets/amd-instinct-mi300x-data-sheet.pdf"
    },
    {
      "id": "SRC-0059",
      "name": "MI210：AMD Instinct MI210 Accelerators product page（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "AMD Instinct MI210 Accelerators product page",
      "url": "https://www.amd.com/en/products/accelerators/instinct/mi200/mi210.html"
    },
    {
      "id": "SRC-0060",
      "name": "MI210：AMD Instinct MI210 brochure (footnote 3: CDNA 2, 6nm FinFET)（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "AMD Instinct MI210 brochure (footnote 3: CDNA 2, 6nm FinFET)",
      "url": "https://www.amd.com/content/dam/amd/en/documents/instinct-business-docs/product-briefs/instinct-mi210-brochure.pdf"
    },
    {
      "id": "SRC-0061",
      "name": "EPYC 9965：AMD EPYC 9005 Series Processor Datasheet (PID 242937604-G, Nov 2025)（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "AMD EPYC 9005 Series Processor Datasheet (PID 242937604-G, Nov 2025)",
      "url": "https://www.amd.com/content/dam/amd/en/documents/epyc-business-docs/datasheets/amd-epyc-9005-series-processor-datasheet.pdf"
    },
    {
      "id": "SRC-0062",
      "name": "EPYC 9965：AMD press release, Oct 10, 2024（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "AMD press release, Oct 10, 2024",
      "url": "https://www.amd.com/en/newsroom/press-releases/2024-10-10-amd-launches-5th-gen-amd-epyc-cpus-maintaining-le.html"
    },
    {
      "id": "SRC-0063",
      "name": "Gaudi 2：Gaudi Documentation 1.4.1（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "Gaudi Documentation 1.4.1",
      "url": "https://docs.habana.ai/en/v1.4.1/Gaudi_Overview/Gaudi_Architecture.html"
    },
    {
      "id": "SRC-0064",
      "name": "Gaudi 2：Gaudi 3 Technical Paper, July 2025 V1 Rev. 3, Table 1（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "Gaudi 3 Technical Paper, July 2025 V1 Rev. 3, Table 1",
      "url": "https://cdrdv2-public.intel.com/817486/gaudi-3-ai-accelerator-white-paper.pdf"
    },
    {
      "id": "SRC-0065",
      "name": "Gaudi 2：Intel Hot Chips 2024 Gaudi 3 deck (Roman Kaplan, Intel), Gaudi generations table（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "Intel Hot Chips 2024 Gaudi 3 deck (Roman Kaplan, Intel), Gaudi generations table",
      "url": "https://www.hc2024.hotchips.org/assets/program/conference/day1/60_HC2024.Intel.RomanKaplan.Gaudi3-0826.pdf"
    },
    {
      "id": "SRC-0066",
      "name": "Gaudi 2：Gaudi 2 White Paper, Ver 2.0, October 2023（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "Gaudi 2 White Paper, Ver 2.0, October 2023",
      "url": "https://cdrdv2-public.intel.com/839363/Intel-Gaudi2-AI-Accelerators-whitepaper.pdf"
    },
    {
      "id": "SRC-0067",
      "name": "Gaudi 2：Intel Newsroom, Vision 2022 Gaudi2/Greco launch（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "Intel Newsroom, Vision 2022 Gaudi2/Greco launch",
      "url": "https://www.intel.com/content/www/us/en/newsroom/news/vision-2022-habana-gaudi2-greco.html"
    },
    {
      "id": "SRC-0068",
      "name": "Max 1550：Intel Data Center GPU Max Series Product Brief (MaxSeriesGPU-PB-final.pdf)（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "Intel Data Center GPU Max Series Product Brief (MaxSeriesGPU-PB-final.pdf)",
      "url": "https://d2pgu9s4sfmw1s.cloudfront.net/UAM/Prod/Done/a062E00001fDiXNQA0/eebdea0d-6cc9-49bf-8611-947dfb454bee?response-content-disposition=inline%3Bfilename*%3DUTF-8%27%27MaxSeriesGPU-PB-final.pdf&Expires=2002948282&Key-Pair-Id=APKAJKRNIMMSNYXST6UA&Signature=XFgeHEY4JtMaX48O05CMkUGdQiUfs8fw1Pq3pcWskYNI49OIHtuRWk86G3H1ePxN76wz83RGzUFEtw0KBnnbLQwT0DKr2qCTUvRgfqlgOomPhKMwpOzkN5opaEkD1vmhJEoV2x0YssWZU0JMbwrfvditwmyOwS7e7lvwzjLn1bsy~hPpgSL791vkSMahtXXyOiSxIhoN4kBHYe8ZBhsZKSZuL31qV-CjYSGEPyyKBVgoWfdrt39pErFx2h8Tk1DPRPu0djCsA9ULGNrONPhGvH3rIZnUsKRYusAQ1enFfMeZi6bPtKiCTVjFfb-gR28dXQd83T-HQgopAq~wqyaXuw__"
    },
    {
      "id": "SRC-0069",
      "name": "Max 1550：Intel oneAPI GPU Optimization Guide 2023.0 (Xe-HPC Xe-core: 4096 FP16/BF16 ops/cycle; 2-stack Ponte Vecchio = 128 Xe-cores)（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "Intel oneAPI GPU Optimization Guide 2023.0 (Xe-HPC Xe-core: 4096 FP16/BF16 ops/cycle; 2-stack Ponte Vecchio = 128 Xe-cores)",
      "url": "https://cdrdv2-public.intel.com/771773/oneapi_optimization-guide-gpu_2023.0-771772-771773.pdf"
    },
    {
      "id": "SRC-0070",
      "name": "Max 1550：Intel Newsroom, November 9, 2022 Max Series launch (1550: 600W OAM, 128 Xe cores, 128GB HBM)（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "Intel Newsroom, November 9, 2022 Max Series launch (1550: 600W OAM, 128 Xe cores, 128GB HBM)",
      "url": "https://download.intel.com/newsroom/archive/2025/en-us-2022-11-09-intel-max-series-brings-breakthrough-memory-bandwidth-and-performance-to-hpc-and-ai.pdf"
    },
    {
      "id": "SRC-0071",
      "name": "Xeon 6 6980P：Intel product compare, Xeon 6 6980P specifications（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "Intel product compare, Xeon 6 6980P specifications",
      "url": "https://www.intel.com/content/www/us/en/products/compare.html?productIds=240777%2C240781%2C240785%2C241643%2C240775"
    },
    {
      "id": "SRC-0072",
      "name": "M4 Max：Press release 30 October 2024（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "Press release 30 October 2024",
      "url": "https://www.apple.com/sn/newsroom/2024/10/apple-introduces-m4-pro-and-m4-max/"
    },
    {
      "id": "SRC-0073",
      "name": "M4：Press release 07 May 2024（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "Press release 07 May 2024",
      "url": "https://www.apple.com/lv/newsroom/2024/05/apple-unveils-stunning-new-ipad-pro-with-m4-chip-and-apple-pencil-pro/"
    },
    {
      "id": "SRC-0074",
      "name": "Altra Q80-30：2020-03-03 press release（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "2020-03-03 press release",
      "url": "https://amperecomputing.com/press/ampere-altra-industrys-first-80-core-server-processor-unveiled"
    },
    {
      "id": "SRC-0075",
      "name": "Altra Q80-30：2024 Gorilla Guide (Ampere-hosted)（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "2024 Gorilla Guide (Ampere-hosted)",
      "url": "https://amperecomputing.com/assets/Gorilla_Guide_How_HPE_ProLiant_RL300_Gen11_Delivers_Density_Efficiency_and_a_Reduced_Footprint_a0713450e7.pdf"
    },
    {
      "id": "SRC-0076",
      "name": "Ascend 910B：2025-09-18（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "2025-09-18",
      "url": "https://www.huawei.com/en/news/2025/9/hc-xu-keynote-speech"
    },
    {
      "id": "SRC-0077",
      "name": "MLU370-S4：current（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "current",
      "url": "https://www.cambricon.com/index.php?m=content&c=index&a=lists&catid=367"
    },
    {
      "id": "SRC-0078",
      "name": "MLU370-S4：1.0.0（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "1.0.0",
      "url": "https://www.cambricon.com/docs/product_docs/mlu370_s4/1.0.0/content/content.html"
    },
    {
      "id": "SRC-0079",
      "name": "MLU370-S4：2021-11-03（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "2021-11-03",
      "url": "https://forum.cambricon.com/index.php?m=content&c=index&a=show&catid=159&id=1077"
    },
    {
      "id": "SRC-0080",
      "name": "BR100：current（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "current",
      "url": "https://www.birentech.com/csr-article/gblwq16edn07xrb9pjky963s/"
    },
    {
      "id": "SRC-0081",
      "name": "MTT S4000：current（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "current",
      "url": "https://www.mthreads.com/product/S4000"
    },
    {
      "id": "SRC-0082",
      "name": "3A6000：product page（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "product page",
      "url": "https://www.loongson.cn/product/show?id=26"
    },
    {
      "id": "SRC-0083",
      "name": "3A6000：V1.5, 2025-09 datasheet（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "V1.5, 2025-09 datasheet",
      "url": "https://www.loongson.cn/uploads/images/2025093014105554649.Loongson3A6000%20data%20book_V1.5.pdf"
    },
    {
      "id": "SRC-0084",
      "name": "3A6000：2023-11-29（索引标签）",
      "category": "K03",
      "status": "pending",
      "scope": "2023-11-29",
      "url": "https://kw.beijing.gov.cn/xwdt/kcyx/xwdtkjqy/202311/t20231129_3819899.html"
    },
    {
      "id": "SRC-0085",
      "name": "Qwen2.5-7B-Instruct：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "config.json",
      "url": "https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/resolve/main/config.json"
    },
    {
      "id": "SRC-0086",
      "name": "Qwen2.5-7B-Instruct：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters",
      "url": "https://huggingface.co/api/models/Qwen/Qwen2.5-7B-Instruct"
    },
    {
      "id": "SRC-0087",
      "name": "Qwen2.5-7B-Instruct：Qwen2.5 Technical Report（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "Qwen2.5 Technical Report",
      "url": "https://arxiv.org/abs/2412.15115"
    },
    {
      "id": "SRC-0088",
      "name": "Qwen2.5-72B-Instruct：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "config.json",
      "url": "https://huggingface.co/Qwen/Qwen2.5-72B-Instruct/resolve/main/config.json"
    },
    {
      "id": "SRC-0089",
      "name": "Qwen2.5-72B-Instruct：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters",
      "url": "https://huggingface.co/api/models/Qwen/Qwen2.5-72B-Instruct"
    },
    {
      "id": "SRC-0090",
      "name": "Qwen2.5-72B-Instruct：README license_name: qwen（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "README license_name: qwen",
      "url": "https://huggingface.co/Qwen/Qwen2.5-72B-Instruct/resolve/main/README.md"
    },
    {
      "id": "SRC-0091",
      "name": "Qwen3-32B：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "config.json",
      "url": "https://huggingface.co/Qwen/Qwen3-32B/resolve/main/config.json"
    },
    {
      "id": "SRC-0092",
      "name": "Qwen3-32B：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters",
      "url": "https://huggingface.co/api/models/Qwen/Qwen3-32B"
    },
    {
      "id": "SRC-0093",
      "name": "Qwen3-32B：Qwen3 Technical Report（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "Qwen3 Technical Report",
      "url": "https://arxiv.org/abs/2505.09388"
    },
    {
      "id": "SRC-0094",
      "name": "Llama-3.1-8B-Instruct：llama3_1_instruct_models()（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "llama3_1_instruct_models()",
      "url": "https://raw.githubusercontent.com/meta-llama/llama-models/main/models/sku_list.py"
    },
    {
      "id": "SRC-0095",
      "name": "Llama-3.1-8B-Instruct：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters",
      "url": "https://huggingface.co/api/models/meta-llama/Llama-3.1-8B-Instruct"
    },
    {
      "id": "SRC-0096",
      "name": "Llama-3.1-8B-Instruct：Llama 3 paper: 128K context（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "Llama 3 paper: 128K context",
      "url": "https://arxiv.org/abs/2407.21783"
    },
    {
      "id": "SRC-0097",
      "name": "Llama-3.3-70B-Instruct：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters",
      "url": "https://huggingface.co/api/models/meta-llama/Llama-3.3-70B-Instruct"
    },
    {
      "id": "SRC-0098",
      "name": "DeepSeek-V2：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "config.json",
      "url": "https://huggingface.co/deepseek-ai/DeepSeek-V2/resolve/main/config.json"
    },
    {
      "id": "SRC-0099",
      "name": "DeepSeek-V2：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters",
      "url": "https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2"
    },
    {
      "id": "SRC-0100",
      "name": "DeepSeek-V2：DeepSeek-V2 paper abstract: 21B activated（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "DeepSeek-V2 paper abstract: 21B activated",
      "url": "https://arxiv.org/abs/2405.04434"
    },
    {
      "id": "SRC-0101",
      "name": "DeepSeek-V3：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "config.json",
      "url": "https://huggingface.co/deepseek-ai/DeepSeek-V3/resolve/main/config.json"
    },
    {
      "id": "SRC-0102",
      "name": "DeepSeek-V3：HF API safetensors.parameters (F8_E4M3 680.57B + BF16 3.92B)（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters (F8_E4M3 680.57B + BF16 3.92B)",
      "url": "https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3"
    },
    {
      "id": "SRC-0103",
      "name": "DeepSeek-V3：DeepSeek-V3 paper abstract: 37B activated（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "DeepSeek-V3 paper abstract: 37B activated",
      "url": "https://arxiv.org/abs/2412.19437"
    },
    {
      "id": "SRC-0104",
      "name": "DeepSeek-V3：repo contains LICENSE-MODEL (DeepSeek Model License)（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "repo contains LICENSE-MODEL (DeepSeek Model License)",
      "url": "https://huggingface.co/deepseek-ai/DeepSeek-V3/resolve/main/README.md"
    },
    {
      "id": "SRC-0105",
      "name": "DeepSeek-R1：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "config.json",
      "url": "https://huggingface.co/deepseek-ai/DeepSeek-R1/resolve/main/config.json"
    },
    {
      "id": "SRC-0106",
      "name": "DeepSeek-R1：HF API safetensors.parameters (same mix as V3)（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters (same mix as V3)",
      "url": "https://huggingface.co/api/models/deepseek-ai/DeepSeek-R1"
    },
    {
      "id": "SRC-0107",
      "name": "Mistral-7B-Instruct-v0.3：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "config.json",
      "url": "https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3/resolve/main/config.json"
    },
    {
      "id": "SRC-0108",
      "name": "Mistral-7B-Instruct-v0.3：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters",
      "url": "https://huggingface.co/api/models/mistralai/Mistral-7B-Instruct-v0.3"
    },
    {
      "id": "SRC-0109",
      "name": "Mistral-7B-Instruct-v0.3：Mistral 7B paper（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "Mistral 7B paper",
      "url": "https://arxiv.org/abs/2310.06825"
    },
    {
      "id": "SRC-0110",
      "name": "Mixtral-8x7B-Instruct-v0.1：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "config.json",
      "url": "https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1/resolve/main/config.json"
    },
    {
      "id": "SRC-0111",
      "name": "Mixtral-8x7B-Instruct-v0.1：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters",
      "url": "https://huggingface.co/api/models/mistralai/Mixtral-8x7B-Instruct-v0.1"
    },
    {
      "id": "SRC-0112",
      "name": "Mixtral-8x7B-Instruct-v0.1：Mixtral paper abstract: 13B active（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "Mixtral paper abstract: 13B active",
      "url": "https://arxiv.org/abs/2401.04088"
    },
    {
      "id": "SRC-0113",
      "name": "Gemma-2-9b-it：Gemma 2 paper Table 1 (PDF)（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "Gemma 2 paper Table 1 (PDF)",
      "url": "https://arxiv.org/abs/2408.00118"
    },
    {
      "id": "SRC-0114",
      "name": "Gemma-2-9b-it：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters",
      "url": "https://huggingface.co/api/models/google/gemma-2-9b-it"
    },
    {
      "id": "SRC-0115",
      "name": "gpt-oss-120b：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "config.json",
      "url": "https://huggingface.co/openai/gpt-oss-120b/resolve/main/config.json"
    },
    {
      "id": "SRC-0116",
      "name": "gpt-oss-120b：HF API safetensors.parameters (U8 114.66B + BF16 2.17B)（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters (U8 114.66B + BF16 2.17B)",
      "url": "https://huggingface.co/api/models/openai/gpt-oss-120b"
    },
    {
      "id": "SRC-0117",
      "name": "gpt-oss-120b：gpt-oss model card PDF: 5.1B active（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "gpt-oss model card PDF: 5.1B active",
      "url": "https://arxiv.org/abs/2508.10925"
    },
    {
      "id": "SRC-0118",
      "name": "OPT-6.7b：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "config.json",
      "url": "https://huggingface.co/facebook/opt-6.7b/resolve/main/config.json"
    },
    {
      "id": "SRC-0119",
      "name": "OPT-6.7b：sum of pytorch_model-*.bin sizes / 2 bytes (FP16)（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "sum of pytorch_model-*.bin sizes / 2 bytes (FP16)",
      "url": "https://huggingface.co/api/models/facebook/opt-6.7b/tree/main"
    },
    {
      "id": "SRC-0120",
      "name": "OPT-6.7b：OPT paper（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "OPT paper",
      "url": "https://arxiv.org/abs/2205.01068"
    },
    {
      "id": "SRC-0121",
      "name": "OPT-6.7b：HF API tags license:other（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API tags license:other",
      "url": "https://huggingface.co/api/models/facebook/opt-6.7b"
    },
    {
      "id": "SRC-0122",
      "name": "Falcon-7B-Instruct：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "config.json",
      "url": "https://huggingface.co/tiiuae/falcon-7b-instruct/resolve/main/config.json"
    },
    {
      "id": "SRC-0123",
      "name": "Falcon-7B-Instruct：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters",
      "url": "https://huggingface.co/api/models/tiiuae/falcon-7b-instruct"
    },
    {
      "id": "SRC-0124",
      "name": "Falcon-7B-Instruct：RefinedWeb paper (introduces Falcon models)（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "RefinedWeb paper (introduces Falcon models)",
      "url": "https://arxiv.org/abs/2306.01116"
    },
    {
      "id": "SRC-0125",
      "name": "Linux kernel NUMA Memory Policy",
      "category": "K07",
      "status": "pending",
      "scope": "rolling; observed 2026-12-08",
      "url": "https://www.kernel.org/doc/html/latest/admin-guide/mm/numa_memory_policy.html"
    },
    {
      "id": "SRC-0126",
      "name": "DeepSeek-V3 official model card: main and MTP weights",
      "category": "K09",
      "status": "pending",
      "scope": "rolling; observed 2026-12-08",
      "url": "https://huggingface.co/deepseek-ai/DeepSeek-V3/blob/main/README.md"
    },
    {
      "id": "SRC-0127",
      "name": "NVIDIA Hopper Architecture In-Depth (developer blog)",
      "category": "K03",
      "status": "pending",
      "scope": "NVIDIA Hopper Architecture In-Depth (developer blog): H100 PCIe, 80GB HBM2e, 5 HBM2e stacks, 10 512-bit memory controllers",
      "url": "https://developer.nvidia.com/blog/nvidia-hopper-architecture-in-depth/"
    },
    {
      "id": "SRC-0128",
      "name": "NVIDIA H100 Tensor Core GPU announcement (press release, GTC 2022)",
      "category": "K12",
      "status": "pending",
      "scope": "NVIDIA press release, March 22, 2022 (GTC 2022): H100 built on TSMC 4N process",
      "url": "https://nvidianews.nvidia.com/_gallery/download_pdf/6239f3cbb3aed33ec5670d40/"
    },
    {
      "id": "SRC-0129",
      "name": "NVIDIA H100 Tensor Core GPU Datasheet (Feb 2023)",
      "category": "K03",
      "status": "pending",
      "scope": "NVIDIA H100 Tensor Core GPU Datasheet, Feb23 (2569583), specifications table (H100 PCIe column)",
      "url": "https://www.cisco.com/c/dam/en/us/products/collateral/servers-unified-computing/ucs-c-series-rack-servers/nvidia-h100-80-gpu.pdf"
    },
    {
      "id": "SRC-0130",
      "name": "NVIDIA H100 Tensor Core GPU — product page (Hopper)",
      "category": "K03",
      "status": "pending",
      "scope": "H100 product page (Hopper architecture)",
      "url": "https://www.nvidia.com/en-us/data-center/h100.html"
    },
    {
      "id": "SRC-0131",
      "name": "NVIDIA RTX Virtual Workstation Sizing Guide — L4 GPU",
      "category": "K03",
      "status": "pending",
      "scope": "NVIDIA RTX vWS Sizing Guide, Table 1: L4 24GB GDDR6 with ECC",
      "url": "https://docs.nvidia.com/vgpu/sizing/virtual-workstation/latest/gpus-vws.html"
    },
    {
      "id": "SRC-0132",
      "name": "NVIDIA and Google Cloud Deliver Generative AI Platform Built on L4 GPU and Vertex AI (press release, 2023-03-21)",
      "category": "K12",
      "status": "pending",
      "scope": "NVIDIA press release, March 21, 2023 (GTC 2023): newly launched L4 GPU",
      "url": "https://investor.nvidia.com/news/press-release-details/2023/NVIDIA-and-Google-Cloud-Deliver-Powerful-New-Generative-AI-Platform-Built-on-the-New-L4-GPU-and-Vertex-AI/default.aspx"
    },
    {
      "id": "SRC-0133",
      "name": "NVIDIA L4 Tensor Core GPU — product page",
      "category": "K03",
      "status": "pending",
      "scope": "L4 product page, Product Specifications",
      "url": "https://www.nvidia.com/en-au/data-center/l4/"
    },
    {
      "id": "SRC-0134",
      "name": "NVIDIA and Global Computer Makers Launch Enterprise Server Platforms for AI (press release, 2021-04-12)",
      "category": "K12",
      "status": "pending",
      "scope": "NVIDIA press release, April 12, 2021 (GTC 2021): A10 announced today",
      "url": "https://rss.globenewswire.com/fr/news-release/2021/04/12/2208492/0/en/NVIDIA-and-Global-Computer-Makers-Launch-Industry-Standard-Enterprise-Server-Platforms-for-AI.html"
    },
    {
      "id": "SRC-0135",
      "name": "NVIDIA Ampere GA102 GPU Architecture Whitepaper V2.0",
      "category": "K03",
      "status": "pending",
      "scope": "NVIDIA Ampere GA102 GPU Architecture Whitepaper V2.0 (Samsung 8nm 8N NVIDIA Custom Process); A10 GPU SKU is GA102-890 per A10 Product Brief ",
      "url": "https://www.nvidia.com/content/PDF/nvidia-ampere-ga-102-gpu-architecture-whitepaper-v2.pdf"
    },
    {
      "id": "SRC-0136",
      "name": "NVIDIA A10 Product Brief PB-10415-001_v04 (March 2022)",
      "category": "K03",
      "status": "pending",
      "scope": "NVIDIA A10 Product Brief PB-10415-001_v04, March 2022, Table 2 (Memory bus width 384 bits)",
      "url": "https://www.nvidia.com/content/dam/en-zz/Solutions/Data-Center/a10/pdf/A10-Product-Brief.pdf"
    },
    {
      "id": "SRC-0137",
      "name": "NVIDIA A10 Datasheet",
      "category": "K03",
      "status": "pending",
      "scope": "NVIDIA A10 Datasheet (specifications table)",
      "url": "https://www.nvidia.com/content/dam/en-zz/Solutions/Data-Center/a10/pdf/datasheet-new/nvidia-a10-datasheet.pdf"
    },
    {
      "id": "SRC-0138",
      "name": "NVIDIA A10 Tensor Core GPU — product page",
      "category": "K03",
      "status": "pending",
      "scope": "A10 product page, Technical Specifications and Features",
      "url": "https://www.nvidia.com/en-eu/data-center/products/a10-gpu/"
    },
    {
      "id": "SRC-0139",
      "name": "NVIDIA RTX 6000 Ada Generation announcement (press release, GTC 2022)",
      "category": "K12",
      "status": "pending",
      "scope": "NVIDIA press release, Sep 20, 2022 (GTC 2022): RTX 6000 announced; shipping from Q4 / available December",
      "url": "https://nvidianews.nvidia.com/_gallery/download_pdf/6329dafaed6ae51f13c89be9/"
    },
    {
      "id": "SRC-0140",
      "name": "NVIDIA RTX 6000 Ada Generation Datasheet (Feb 2023)",
      "category": "K03",
      "status": "pending",
      "scope": "NVIDIA RTX 6000 Ada Generation Datasheet, Feb23 (2647623), Technical Specifications",
      "url": "https://www.nvidia.com/content/dam/en-zz/Solutions/design-visualization/rtx-6000/proviz-print-rtx6000-datasheet-web-2504660.pdf"
    },
    {
      "id": "SRC-0141",
      "name": "NVIDIA Jetson AGX Orin — server-class performance at the edge (developer blog)",
      "category": "K03",
      "status": "pending",
      "scope": "NVIDIA developer blog: Jetson AGX Orin 64GB, 275 SPARSE | 138 DENSE INT8 TOPS",
      "url": "https://developer.nvidia.com/blog/delivering-server-class-performance-at-the-edge-with-nvidia-jetson-orin/"
    },
    {
      "id": "SRC-0142",
      "name": "NVIDIA Jetson AGX Orin announcement (developer blog, 2021-11-09)",
      "category": "K12",
      "status": "pending",
      "scope": "NVIDIA developer blog, published 2021-11-09 (GTC Nov 2021): Jetson AGX Orin announced today",
      "url": "https://developer.nvidia.com/blog/nvidia-jetson-agx-orin-charts-new-path-for-edge-ai-and-robotics"
    },
    {
      "id": "SRC-0143",
      "name": "NVIDIA Jetson AGX Orin Series Technical Brief v1.2 (July 2022)",
      "category": "K06",
      "status": "pending",
      "scope": "NVIDIA Jetson AGX Orin Series Technical Brief v1.2, TB_10749-001_v1.2, July 2022, Table 1",
      "url": "https://www.nvidia.com/content/dam/en-zz/Solutions/gtcf21/jetson-orin/nvidia-jetson-agx-orin-technical-brief.pdf"
    },
    {
      "id": "SRC-0144",
      "name": "NVIDIA Ampere Pro Graphics: RTX A6000 announcement (NVIDIA blog, 2020-10-05)",
      "category": "K12",
      "status": "pending",
      "scope": "NVIDIA blog, Oct 5, 2020: RTX A6000 and A40 announced; A6000 available mid-December 2020",
      "url": "https://blogs.nvidia.com/blog/2020/10/05/nvidia-ampere-pro-graphics/"
    },
    {
      "id": "SRC-0145",
      "name": "NVIDIA RTX A6000 Datasheet (May 2022)",
      "category": "K03",
      "status": "pending",
      "scope": "NVIDIA RTX A6000 Datasheet, MAY22, Specifications",
      "url": "https://www.nvidia.com/content/dam/en-zz/Solutions/products/workstations/nvidia-rtx-a6000-datasheet.pdf"
    },
    {
      "id": "SRC-0146",
      "name": "Apple Unveils M3, M3 Pro, and M3 Max (newsroom, 2023-10-30)",
      "category": "K12",
      "status": "pending",
      "scope": "Press release 30 October 2023 (M3 Max supports up to 128GB of unified memory)",
      "url": "https://images.apple.com/uk/newsroom/2023/10/apple-unveils-m3-m3-pro-and-m3-max-the-most-advanced-chips-for-a-personal-computer/"
    },
    {
      "id": "SRC-0147",
      "name": "MacBook Pro (14-inch, M3 Pro or M3 Max, Nov 2023) — Tech Specs",
      "category": "K03",
      "status": "pending",
      "scope": "MacBook Pro (14-inch, M3 Pro or M3 Max, Nov 2023) - Tech Specs (M3 Max with 16-core CPU and 40-core GPU: 400GB/s memory bandwidth)",
      "url": "https://support.apple.com/en-us/117736"
    },
    {
      "id": "SRC-0148",
      "name": "What's New for Business (Apple, October 2023) — M3 family 3-nanometer process",
      "category": "K02",
      "status": "pending",
      "scope": "What's New for Business, October 2023 (M3 family: industry-leading 3-nanometer process technology)",
      "url": "https://www.apple.com/business/docs/site/Whats_New_for_Business.pdf"
    },
    {
      "id": "SRC-0149",
      "name": "AMD Instinct MI300A — product page",
      "category": "K03",
      "status": "pending",
      "scope": "product page (crawled 2026-11-26)",
      "url": "https://www.amd.com/en/products/accelerators/instinct/mi300/mi300a.html"
    },
    {
      "id": "SRC-0150",
      "name": "AMD Instinct MI100 — product page",
      "category": "K03",
      "status": "pending",
      "scope": "product page (crawled 2026-11-26)",
      "url": "https://www.amd.com/en/products/accelerators/instinct/mi100.html"
    },
    {
      "id": "SRC-0151",
      "name": "AMD EPYC 9654 — Cloudera performance brief (Sep 2023)",
      "category": "K03",
      "status": "pending",
      "scope": "AMD EPYC Cloudera performance brief, Sep 2023",
      "url": "https://docs.amd.com/api/khub/documents/gAcnCLJStNQa51UHS_mwyg/content"
    },
    {
      "id": "SRC-0152",
      "name": "AMD EPYC 9654 — product page",
      "category": "K03",
      "status": "pending",
      "scope": "product page (crawled 2026-11-28)",
      "url": "https://www.amd.com/en/products/processors/server/epyc/4th-generation-9004-and-8004-series/amd-epyc-9654.html"
    },
    {
      "id": "SRC-0153",
      "name": "Intel Launches 4th Gen Xeon Scalable Processors and Max Series CPUs (newsroom, 2023-01-10)",
      "category": "K12",
      "status": "pending",
      "scope": "Intel newsroom press release, Jan 10, 2023 (Xeon CPU Max Series, code-named Sapphire Rapids HBM; 64 GB HBM2e on package)",
      "url": "https://download.intel.com/newsroom/archive/2025/en-us-2023-01-10-intel-launches-4th-gen-xeon-scalable-processors-max-series-cpus.pdf"
    },
    {
      "id": "SRC-0154",
      "name": "Intel Xeon Scalable Processor Max Series — technical overview",
      "category": "K03",
      "status": "pending",
      "scope": "Intel Xeon Scalable processor Max Series technical overview (HBM: up to 64 GB HBM2e per socket, up to 1 TB/s BW; DDR5 up to 8 channels, 4800",
      "url": "https://www.intel.com/content/www/us/en/developer/articles/technical/xeon-scalable-processor-max-series.html"
    },
    {
      "id": "SRC-0155",
      "name": "Intel ARK — Xeon CPU Max Series compare (9480)",
      "category": "K03",
      "status": "pending",
      "scope": "Intel ARK Compare Products, Xeon CPU Max Series (9480: Max Memory Size 4 TB; DDR5 4800 MT/s 1DPC / 4400 2DPC; 8 channels; Max HBM 64 GB; Lit",
      "url": "https://www.intel.com/content/www/us/en/products/compare.html?productIds=232597,232592,232594,232595,232596"
    },
    {
      "id": "SRC-0156",
      "name": "Intel Arc A770 Graphics (16GB) — ARK product specifications",
      "category": "K03",
      "status": "pending",
      "scope": "Intel ARK, Intel Arc A770 Graphics (16GB) product specifications page (title confirms 16GB; spec table did not render in text fetch)",
      "url": "https://ark.intel.com/content/www/us/en/ark/products/229151/intel-arc-a770-graphics.html"
    },
    {
      "id": "SRC-0157",
      "name": "Intel Arc A750 and A770 GPUs launch (Intel Gaming, 2022-10-12)",
      "category": "K12",
      "status": "pending",
      "scope": "Intel Gaming Access, Oct 12, 2022 (Arc A750 and A770 GPUs officially launch today, October 12th)",
      "url": "https://game.intel.com/stories/intel-arc-graphics-release/"
    },
    {
      "id": "SRC-0158",
      "name": "FUJITSU PRIMEHPC FX1000 Catalog — A64FX / Tofu Interconnect D",
      "category": "K03",
      "status": "pending",
      "scope": "FUJITSU PRIMEHPC FX1000 catalog (Copyright 2020): Interconnect Tofu Interconnect D; A64FX datasheet section: TofuD 28 Gbps x 2 lanes x 10 po",
      "url": "https://global.fujitsu/-/media/Project/Fujitsu/Fujitsu-HQ/technology/research/events/isc21/primehpc-fx1000-fx700-a64fx-fugaku-en.pdf?sc_lang=en-001"
    },
    {
      "id": "SRC-0159",
      "name": "FUJITSU Supercomputer PRIMEHPC FX700 Product Catalog",
      "category": "K03",
      "status": "pending",
      "scope": "FUJITSU Supercomputer PRIMEHPC FX700 Product Catalog (Copyright 2021): 32 GiB HBM2, 4 stacks; 1,024 GB/s; 48 cores; 1.8/2.0 GHz; DP peak 2.7",
      "url": "https://info.archives.global.fujitsu/fr/imagesgig5/primehpc-fx700-datasheet-en.pdf"
    },
    {
      "id": "SRC-0160",
      "name": "AmpereOne Family Product Brief",
      "category": "K03",
      "status": "pending",
      "scope": "AmpereOne Product Brief (8 channel DDR5 up to 5200; up to 4 TB addressable capacity; SKU table: A192-32X, 192 cores, 3.2 GHz)",
      "url": "https://amperecomputing.com/briefs/ampereone-family-product-brief"
    },
    {
      "id": "SRC-0161",
      "name": "Ampere Unveils AmpereOne Processor (press release, 2023-05-18)",
      "category": "K12",
      "status": "pending",
      "scope": "Ampere press release, May 18, 2023 (AmpereOne family announced; up to 192 cores; 8 channels DDR5; 128 lanes PCIe Gen5; 5nm process)",
      "url": "https://amperecomputing.com/press/ampere-unveils-processor-ampereone-192-cores"
    },
    {
      "id": "SRC-0162",
      "name": "TPU v5p — Google Cloud Documentation",
      "category": "K03",
      "status": "pending",
      "scope": "TPU v5p | Google Cloud Documentation",
      "url": "https://cloud.google.com/tpu/docs/v5p"
    },
    {
      "id": "SRC-0163",
      "name": "TPU v4 — Google Cloud Documentation",
      "category": "K03",
      "status": "pending",
      "scope": "TPU v4 | Google Cloud Documentation",
      "url": "https://docs.cloud.google.com/tpu/docs/v4"
    },
    {
      "id": "SRC-0164",
      "name": "AWS Trainium — Trainium2 (product page)",
      "category": "K03",
      "status": "pending",
      "scope": "AWS Trainium product page - Trainium2 section",
      "url": "https://aws.amazon.com/ai/machine-learning/trainium/"
    },
    {
      "id": "SRC-0165",
      "name": "AWS Neuron Documentation — Trainium2 Architecture",
      "category": "K03",
      "status": "pending",
      "scope": "AWS Neuron Documentation v2.32.0 - Trainium2 Architecture",
      "url": "https://awsdocs-neuron.readthedocs-hosted.com/en/v2.32.0/about-neuron/arch/neuron-hardware/trainium2.html"
    },
    {
      "id": "SRC-0166",
      "name": "AWS Inferentia2 (AWS Machine Learning Blog)",
      "category": "K03",
      "status": "pending",
      "scope": "AWS Machine Learning Blog - AWS Inferentia2 builds on AWS Inferentia1",
      "url": "https://aws.amazon.com/blogs/machine-learning/aws-inferentia2-builds-on-aws-inferentia1-by-delivering-4x-higher-throughput-and-10x-lower-latency/"
    },
    {
      "id": "SRC-0167",
      "name": "Meta Training and Inference Accelerator (MTIA) v2 — Next-generation MTIA (Meta blog, 2024-04-10)",
      "category": "K03",
      "status": "pending",
      "scope": "Our next generation Meta Training and Inference Accelerator - April 10, 2024",
      "url": "https://ai.meta.com/blog/next-generation-meta-training-inference-accelerator-AI-MTIA/"
    },
    {
      "id": "SRC-0168",
      "name": "AWS Graviton4-powered EC2 R8g instances preview (AWS News Blog)",
      "category": "K06",
      "status": "pending",
      "scope": "AWS News Blog - Join the preview for new memory-optimized, AWS Graviton4-powered Amazon EC2 instances (R8g)",
      "url": "https://aws.amazon.com/blogs/aws/join-the-preview-for-new-memory-optimized-aws-graviton4-powered-amazon-ec2-instances-r8g/"
    },
    {
      "id": "SRC-0169",
      "name": "Huawei Launches Ascend 910 and MindSpore (press release, 2019-08-23)",
      "category": "K12",
      "status": "pending",
      "scope": "Huawei press release 'Huawei Launches Ascend 910 and MindSpore', 2019-08-23 (republished on Huawei's MindSpore site; original huawei.com URL",
      "url": "https://www.mindspore.cn/news/en/172"
    },
    {
      "id": "SRC-0170",
      "name": "Moore Threads MTT S2000 — product white paper (Sudi chip, 2022-03)",
      "category": "K03",
      "status": "pending",
      "scope": "Moore Threads product white paper (docs.mthreads.com): Sudi chip released 2022-03; MTT S2000 built on Sudi",
      "url": "https://docs.mthreads.com/cloud-native/cloud-native-doc-online/history_version/v1.9.0/white_paper/"
    },
    {
      "id": "SRC-0171",
      "name": "Moore Threads MTT S2000 — product page",
      "category": "K03",
      "status": "pending",
      "scope": "MTT S2000 product page, specifications section (mthreads.com)",
      "url": "https://www.mthreads.com/product/S2000"
    },
    {
      "id": "SRC-0172",
      "name": "MetaX 曦云C500 — product page",
      "category": "K03",
      "status": "pending",
      "scope": "曦云C500 product page (metax-tech.com): 64GB high-bandwidth memory",
      "url": "https://www.metax-tech.com/prod.html?cid=107&id=21"
    },
    {
      "id": "SRC-0173",
      "name": "TPU v6e — Google Cloud Documentation",
      "category": "K03",
      "status": "pending",
      "scope": "TPU v6e | Google Cloud Documentation",
      "url": "https://cloud.google.com/tpu/docs/v6e"
    },
    {
      "id": "SRC-0174",
      "name": "NVIDIA A30 Datasheet (April 2021)",
      "category": "K03",
      "status": "pending",
      "scope": "NVIDIA A30 Datasheet, APR21",
      "url": "https://www.nvidia.com/content/dam/en-zz/Solutions/data-center/products/a30-gpu/pdf/a30-datasheet.pdf"
    },
    {
      "id": "SRC-0175",
      "name": "NVIDIA A30 Tensor Core GPU — product page",
      "category": "K03",
      "status": "pending",
      "scope": "A30 Tensor Core GPU product page, specifications",
      "url": "https://www.nvidia.com/en-eu/data-center/products/a30-gpu/"
    },
    {
      "id": "SRC-0176",
      "name": "Qwen3-8B：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "config.json",
      "url": "https://huggingface.co/Qwen/Qwen3-8B/resolve/main/config.json"
    },
    {
      "id": "SRC-0177",
      "name": "Qwen3-8B：model.safetensors.index.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "metadata.total_size=16381470720; tree sibling sum=16381516776 (5 files); NOT equal, diff=46056",
      "url": "https://huggingface.co/Qwen/Qwen3-8B/resolve/main/model.safetensors.index.json"
    },
    {
      "id": "SRC-0178",
      "name": "Qwen3-8B：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters total=8190735360",
      "url": "https://huggingface.co/api/models/Qwen/Qwen3-8B"
    },
    {
      "id": "SRC-0179",
      "name": "Qwen3-8B：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "b968826d9c46dd6066d109eabc6255188de91218",
      "url": "https://huggingface.co/api/models/Qwen/Qwen3-8B/revision/main"
    },
    {
      "id": "SRC-0180",
      "name": "Qwen2.5-Coder Technical Report",
      "category": "K09",
      "status": "pending",
      "scope": "arXiv:2409.12186",
      "url": "https://arxiv.org/abs/2409.12186"
    },
    {
      "id": "SRC-0181",
      "name": "Qwen2.5-Coder-32B-Instruct：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "config.json",
      "url": "https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct/resolve/main/config.json"
    },
    {
      "id": "SRC-0182",
      "name": "Qwen2.5-Coder-32B-Instruct：model.safetensors.index.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "metadata.total_size=65527752704; tree sibling sum=65527841688 (14 files); NOT equal, diff=88984",
      "url": "https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct/resolve/main/model.safetensors.index.json"
    },
    {
      "id": "SRC-0183",
      "name": "Qwen2.5-Coder-32B-Instruct：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters total=32763876352",
      "url": "https://huggingface.co/api/models/Qwen/Qwen2.5-Coder-32B-Instruct"
    },
    {
      "id": "SRC-0184",
      "name": "Qwen2.5-Coder-32B-Instruct：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "381fc969f78efac66bc87ff7ddeadb7e73c218a7",
      "url": "https://huggingface.co/api/models/Qwen/Qwen2.5-Coder-32B-Instruct/revision/main"
    },
    {
      "id": "SRC-0185",
      "name": "Qwen2.5-VL Technical Report",
      "category": "K09",
      "status": "pending",
      "scope": "arXiv:2502.13923",
      "url": "https://arxiv.org/abs/2502.13923"
    },
    {
      "id": "SRC-0186",
      "name": "Qwen2.5-VL-72B-Instruct：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "config.json",
      "url": "https://huggingface.co/Qwen/Qwen2.5-VL-72B-Instruct/resolve/main/config.json"
    },
    {
      "id": "SRC-0187",
      "name": "Qwen2.5-VL-72B-Instruct：model.safetensors.index.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "metadata.total_size=146821554688; tree sibling sum=146821709104 (38 files); NOT equal, diff=154416",
      "url": "https://huggingface.co/Qwen/Qwen2.5-VL-72B-Instruct/resolve/main/model.safetensors.index.json"
    },
    {
      "id": "SRC-0188",
      "name": "Qwen2.5-VL-72B-Instruct：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters total=73410777344",
      "url": "https://huggingface.co/api/models/Qwen/Qwen2.5-VL-72B-Instruct"
    },
    {
      "id": "SRC-0189",
      "name": "Qwen2.5-VL-72B-Instruct：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "89c86200743eec961a297729e7990e8f2ddbc4c5",
      "url": "https://huggingface.co/api/models/Qwen/Qwen2.5-VL-72B-Instruct/revision/main"
    },
    {
      "id": "SRC-0190",
      "name": "Llama-3.2-1B-Instruct：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters.total=1235814400 (BF16); repo revision sha 9213176726f574b556790deb65791e0c5aa438b6",
      "url": "https://huggingface.co/api/models/meta-llama/Llama-3.2-1B-Instruct"
    },
    {
      "id": "SRC-0191",
      "name": "Llama-3.2-1B-Instruct：HF API tree main（safetensors 文件清单索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF tree API: 1 *.safetensors file (model.safetensors), size 2471645608 bytes; no model.safetensors.index.json exists (single shard); index m",
      "url": "https://huggingface.co/api/models/meta-llama/Llama-3.2-1B-Instruct/tree/main?recursive=true"
    },
    {
      "id": "SRC-0192",
      "name": "Llama-3.2-1B-Instruct：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HTTP 401 without auth; HF tree API blob oid 3e3aaf51a035cb5092d9f6827a0dc074657ba88c, 877 bytes; repo revision 9213176726f574b556790deb65791",
      "url": "https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/resolve/main/config.json"
    },
    {
      "id": "SRC-0193",
      "name": "meta-llama/llama-models/main/models/llama3_2/MODEL_CARD.md（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "4a9ff6aede5cb4e036542132bb4f8b77a3134908",
      "url": "https://raw.githubusercontent.com/meta-llama/llama-models/main/models/llama3_2/MODEL_CARD.md"
    },
    {
      "id": "SRC-0194",
      "name": "Llama-3.2-3B-Instruct：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters.total=3212749824 (BF16); repo revision sha 0cb88a4f764b7a12671c53f0838cd831a0843b95",
      "url": "https://huggingface.co/api/models/meta-llama/Llama-3.2-3B-Instruct"
    },
    {
      "id": "SRC-0195",
      "name": "Llama-3.2-3B-Instruct：HF API tree main（safetensors 文件清单索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF tree API: 2 *.safetensors files, sum 6425529048 bytes; model.safetensors.index.json exists (blob oid d3a1f0f5f401eeadca0c7a6786bd9e877fd4",
      "url": "https://huggingface.co/api/models/meta-llama/Llama-3.2-3B-Instruct/tree/main?recursive=true"
    },
    {
      "id": "SRC-0196",
      "name": "Llama-3.2-3B-Instruct：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HTTP 401 without auth; HF tree API blob oid a5a40fa6da567ab026a5a2bf37125a90182be07d, 878 bytes; repo revision 0cb88a4f764b7a12671c53f0838cd",
      "url": "https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/resolve/main/config.json"
    },
    {
      "id": "SRC-0197",
      "name": "Llama-3.2-11B-Vision-Instruct：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters.total=10670220835 (BF16); repo revision sha 9eb2daaa8597bf192a8b0e73f848f3a102794df5",
      "url": "https://huggingface.co/api/models/meta-llama/Llama-3.2-11B-Vision-Instruct"
    },
    {
      "id": "SRC-0198",
      "name": "Llama-3.2-11B-Vision-Instruct：HF API tree main（safetensors 文件清单索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF tree API: 5 *.safetensors files, sum 21340560870 bytes; model.safetensors.index.json exists (blob oid adfa5e5fd1c314111f803994e18cc204543",
      "url": "https://huggingface.co/api/models/meta-llama/Llama-3.2-11B-Vision-Instruct/tree/main?recursive=true"
    },
    {
      "id": "SRC-0199",
      "name": "Llama-3.2-11B-Vision-Instruct：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HTTP 401 without auth; HF tree API blob oid ba1581e56601fa7702632f4792c310c7cec9cf6f, 5068 bytes; repo revision 9eb2daaa8597bf192a8b0e73f848",
      "url": "https://huggingface.co/meta-llama/Llama-3.2-11B-Vision-Instruct/resolve/main/config.json"
    },
    {
      "id": "SRC-0200",
      "name": "meta-llama/llama-models/main/models/llama3_2/MODEL_CARD_VISION.md（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "e2e67cd8b0feca839666b7082dcc1c4fc0ae11e2",
      "url": "https://raw.githubusercontent.com/meta-llama/llama-models/main/models/llama3_2/MODEL_CARD_VISION.md"
    },
    {
      "id": "SRC-0201",
      "name": "Llama-4-Scout-17B-16E-Instruct：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters.total=108641793536 (BF16); repo revision sha 92f3b1597a195b523d8d9e5700e57e4fbb8f20d3",
      "url": "https://huggingface.co/api/models/meta-llama/Llama-4-Scout-17B-16E-Instruct"
    },
    {
      "id": "SRC-0202",
      "name": "Llama-4-Scout-17B-16E-Instruct：HF API tree main（safetensors 文件清单索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF tree API: 50 *.safetensors files, sum 217283738720 bytes; model.safetensors.index.json exists (blob oid a301ade1b23808f6314590333804ecf1b",
      "url": "https://huggingface.co/api/models/meta-llama/Llama-4-Scout-17B-16E-Instruct/tree/main?recursive=true"
    },
    {
      "id": "SRC-0203",
      "name": "Llama-4-Scout-17B-16E-Instruct：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HTTP 401 without auth; HF tree API blob oid 804f06c293e0fa272879d9031e2b02fdd0c32178, 2182 bytes; repo revision 92f3b1597a195b523d8d9e5700e5",
      "url": "https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct/resolve/main/config.json"
    },
    {
      "id": "SRC-0204",
      "name": "meta-llama/llama-models/main/models/llama4/MODEL_CARD.md（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "038acb9fe1e1ddc5cf1b3989fb07b311a0ffcae4",
      "url": "https://raw.githubusercontent.com/meta-llama/llama-models/main/models/llama4/MODEL_CARD.md"
    },
    {
      "id": "SRC-0205",
      "name": "meta-llama/llama-models/main/models/llama4/tokenizer.py（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "01dc8ce46fecf06b639598f715efbb4ab981fb4c",
      "url": "https://raw.githubusercontent.com/meta-llama/llama-models/main/models/llama4/tokenizer.py"
    },
    {
      "id": "SRC-0206",
      "name": "Llama-4-Maverick-17B-128E-Instruct：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters.total=401583781376 (BF16); repo revision sha 73d14711bcc77c16df3470856949c3764056b617",
      "url": "https://huggingface.co/api/models/meta-llama/Llama-4-Maverick-17B-128E-Instruct"
    },
    {
      "id": "SRC-0207",
      "name": "Llama-4-Maverick-17B-128E-Instruct：HF API tree main（safetensors 文件清单索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF tree API: 55 *.safetensors files, sum 803167703320 bytes; model.safetensors.index.json exists (blob oid 9eabeaaf81ec78aa94df9ae6086580ebc",
      "url": "https://huggingface.co/api/models/meta-llama/Llama-4-Maverick-17B-128E-Instruct/tree/main?recursive=true"
    },
    {
      "id": "SRC-0208",
      "name": "Llama-4-Maverick-17B-128E-Instruct：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HTTP 401 without auth; HF tree API blob oid 6daa79ab83afd21af1d227a804de059efd074737, 1995 bytes; repo revision 73d14711bcc77c16df3470856949",
      "url": "https://huggingface.co/meta-llama/Llama-4-Maverick-17B-128E-Instruct/resolve/main/config.json"
    },
    {
      "id": "SRC-0209",
      "name": "DeepSeek-V3.1：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters.total=684489845504 (F8_E4M3 680571043840 + BF16 3918786560 + F32 15104)",
      "url": "https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3.1"
    },
    {
      "id": "SRC-0210",
      "name": "DeepSeek-V3.1：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "c0781d039fb7a1ba2abc4add0bdc293e92d2b8db",
      "url": "https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3.1/revision/main"
    },
    {
      "id": "SRC-0211",
      "name": "DeepSeek-V3.1：LICENSE（索引标签）",
      "category": "K09",
      "status": "publisher-policy-identified",
      "scope": "MIT License (Copyright (c) 2023 DeepSeek); HF API tag license:mit",
      "url": "https://huggingface.co/deepseek-ai/DeepSeek-V3.1/resolve/main/LICENSE"
    },
    {
      "id": "SRC-0212",
      "name": "DeepSeek-V3.1：README.md（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "README model table: 671B total, 37B activated",
      "url": "https://huggingface.co/deepseek-ai/DeepSeek-V3.1/resolve/main/README.md"
    },
    {
      "id": "SRC-0213",
      "name": "DeepSeek-V3.1：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "config.json",
      "url": "https://huggingface.co/deepseek-ai/DeepSeek-V3.1/resolve/main/config.json"
    },
    {
      "id": "SRC-0214",
      "name": "DeepSeek-V3.1：model.safetensors.index.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "metadata.total_size=1369062772000; siblings_sum=688586727753; equal=false",
      "url": "https://huggingface.co/deepseek-ai/DeepSeek-V3.1/resolve/main/model.safetensors.index.json"
    },
    {
      "id": "SRC-0215",
      "name": "DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models",
      "category": "K09",
      "status": "pending",
      "scope": "arXiv:2512.02556",
      "url": "https://arxiv.org/abs/2512.02556"
    },
    {
      "id": "SRC-0216",
      "name": "DeepSeek-V3.2：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters.total=685355329792 (F8_E4M3 681408069632 + BF16 3946184704 + F32 1075456)",
      "url": "https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3.2"
    },
    {
      "id": "SRC-0217",
      "name": "DeepSeek-V3.2：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "a7e62ac04ecb2c0a54d736dc46601c5606cf10a6",
      "url": "https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3.2/revision/main"
    },
    {
      "id": "SRC-0218",
      "name": "DeepSeek-V3.2：LICENSE（索引标签）",
      "category": "K09",
      "status": "publisher-policy-identified",
      "scope": "MIT License (Copyright (c) 2023 DeepSeek), byte-identical to V3.1 LICENSE; HF API tag license:mit",
      "url": "https://huggingface.co/deepseek-ai/DeepSeek-V3.2/resolve/main/LICENSE"
    },
    {
      "id": "SRC-0219",
      "name": "DeepSeek-V3.2：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "config.json",
      "url": "https://huggingface.co/deepseek-ai/DeepSeek-V3.2/resolve/main/config.json"
    },
    {
      "id": "SRC-0220",
      "name": "DeepSeek-V3.2：model.safetensors.index.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "metadata.total_size=1370793842752; siblings_sum=689483049129; equal=false",
      "url": "https://huggingface.co/deepseek-ai/DeepSeek-V3.2/resolve/main/model.safetensors.index.json"
    },
    {
      "id": "SRC-0221",
      "name": "Kimi K2: Open Agentic Intelligence",
      "category": "K09",
      "status": "pending",
      "scope": "arXiv:2507.20534",
      "url": "https://arxiv.org/abs/2507.20534"
    },
    {
      "id": "SRC-0222",
      "name": "Kimi-K2-Instruct：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters.total=1026408235864 (F8_E4M3 1023893241856 + BF16 2514970968 + F32 23040)",
      "url": "https://huggingface.co/api/models/moonshotai/Kimi-K2-Instruct"
    },
    {
      "id": "SRC-0223",
      "name": "Kimi-K2-Instruct：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "fd1984e2b7a3350dbf7305fe73a4ede25c14de50",
      "url": "https://huggingface.co/api/models/moonshotai/Kimi-K2-Instruct/revision/main"
    },
    {
      "id": "SRC-0224",
      "name": "Kimi-K2-Instruct：LICENSE（索引标签）",
      "category": "K09",
      "status": "publisher-policy-identified",
      "scope": "Modified MIT License (Copyright (c) 2025 Moonshot AI); HF API tag license:other, cardData license_name modified-mit",
      "url": "https://huggingface.co/moonshotai/Kimi-K2-Instruct/resolve/main/LICENSE"
    },
    {
      "id": "SRC-0225",
      "name": "Kimi-K2-Instruct：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "config.json",
      "url": "https://huggingface.co/moonshotai/Kimi-K2-Instruct/resolve/main/config.json"
    },
    {
      "id": "SRC-0226",
      "name": "Kimi-K2-Instruct：model.safetensors.index.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "metadata.total_size=1029173256720; siblings_sum=1029190981272; equal=false",
      "url": "https://huggingface.co/moonshotai/Kimi-K2-Instruct/resolve/main/model.safetensors.index.json"
    },
    {
      "id": "SRC-0227",
      "name": "GLM-4.5: Agentic, Reasoning, and Coding (ARC) Foundation Models",
      "category": "K09",
      "status": "pending",
      "scope": "arXiv:2508.06471",
      "url": "https://arxiv.org/abs/2508.06471"
    },
    {
      "id": "SRC-0228",
      "name": "GLM-4.5：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters.total=358337791296 (BF16 358337776896 + F32 14400)",
      "url": "https://huggingface.co/api/models/zai-org/GLM-4.5"
    },
    {
      "id": "SRC-0229",
      "name": "GLM-4.5：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "cbb2c7cfb52fa128a9660cb1a7a78e017899e115",
      "url": "https://huggingface.co/api/models/zai-org/GLM-4.5/revision/main"
    },
    {
      "id": "SRC-0230",
      "name": "GLM-4.5：README.md（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "README: 355 billion total parameters with 32 billion active parameters",
      "url": "https://huggingface.co/zai-org/GLM-4.5/resolve/main/README.md"
    },
    {
      "id": "SRC-0231",
      "name": "GLM-4.5：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "config.json",
      "url": "https://huggingface.co/zai-org/GLM-4.5/resolve/main/config.json"
    },
    {
      "id": "SRC-0232",
      "name": "GLM-4.5：model.safetensors.index.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "metadata.total_size=358337791296; siblings_sum=716681196672; equal=false",
      "url": "https://huggingface.co/zai-org/GLM-4.5/resolve/main/model.safetensors.index.json"
    },
    {
      "id": "SRC-0233",
      "name": "Mistral Large 2 (24.07) — Mistral AI documentation model page",
      "category": "K09",
      "status": "pending",
      "scope": "Mistral Large 2 docs table: MRL, 123B total / 123B active, 128K context",
      "url": "https://docs.mistral.ai/models/mistral-large-2-0-24-07"
    },
    {
      "id": "SRC-0234",
      "name": "Mistral-Large-Instruct-2407：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters.total=122610069504",
      "url": "https://huggingface.co/api/models/mistralai/Mistral-Large-Instruct-2407"
    },
    {
      "id": "SRC-0235",
      "name": "Mistral-Large-Instruct-2407：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "a286006d554cb37a61d13c7ae61bc90cc1d372fc",
      "url": "https://huggingface.co/api/models/mistralai/Mistral-Large-Instruct-2407/revision/main"
    },
    {
      "id": "SRC-0236",
      "name": "Mistral-Large-Instruct-2407：HF API tree main（safetensors 文件清单索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "tree .safetensors sum=490440459448 (102 files: 51 consolidated-* =245220225672 + 51 model-* =245220233776); model.safetensors.index.json met",
      "url": "https://huggingface.co/api/models/mistralai/Mistral-Large-Instruct-2407/tree/main?recursive=true"
    },
    {
      "id": "SRC-0237",
      "name": "Mistral AI Research License (MRL-0.1)",
      "category": "K09",
      "status": "publisher-policy-identified",
      "scope": "MRL-0.1",
      "url": "https://mistral.ai/licenses/MRL-0.1.md"
    },
    {
      "id": "SRC-0238",
      "name": "Mistral Large 2 release",
      "category": "K09",
      "status": "pending",
      "scope": "Mistral Large 2 release: 123B parameters, 128k context window",
      "url": "https://mistral.ai/news/mistral-large-2407/"
    },
    {
      "id": "SRC-0239",
      "name": "Mixtral-8x22B-Instruct-v0.1：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters.total=140630071296",
      "url": "https://huggingface.co/api/models/mistralai/Mixtral-8x22B-Instruct-v0.1"
    },
    {
      "id": "SRC-0240",
      "name": "Mixtral-8x22B-Instruct-v0.1：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "cc88a6cc19fbd17d9f1c0ee0b0d70a748dce698d",
      "url": "https://huggingface.co/api/models/mistralai/Mixtral-8x22B-Instruct-v0.1/revision/main"
    },
    {
      "id": "SRC-0241",
      "name": "Mixtral-8x22B-Instruct-v0.1：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "config.json @ cc88a6cc19fbd17d9f1c0ee0b0d70a748dce698d",
      "url": "https://huggingface.co/mistralai/Mixtral-8x22B-Instruct-v0.1/resolve/main/config.json"
    },
    {
      "id": "SRC-0242",
      "name": "Mixtral-8x22B-Instruct-v0.1：model.safetensors.index.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "metadata.total_size=281260142592; tree .safetensors sum=281260367720 (59 files); NOT equal, diff=225128",
      "url": "https://huggingface.co/mistralai/Mixtral-8x22B-Instruct-v0.1/resolve/main/model.safetensors.index.json"
    },
    {
      "id": "SRC-0243",
      "name": "Mixtral 8x22B release",
      "category": "K09",
      "status": "pending",
      "scope": "Mixtral 8x22B release: uses only 39B active parameters out of 141B; 64K context window",
      "url": "https://mistral.ai/news/mixtral-8x22b/"
    },
    {
      "id": "SRC-0244",
      "name": "Gemma 3 Technical Report",
      "category": "K09",
      "status": "pending",
      "scope": "arXiv:2503.19786",
      "url": "https://arxiv.org/abs/2503.19786"
    },
    {
      "id": "SRC-0245",
      "name": "Gemma-3-27b-it：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters.total=27432406640",
      "url": "https://huggingface.co/api/models/google/gemma-3-27b-it"
    },
    {
      "id": "SRC-0246",
      "name": "Gemma-3-27b-it：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "005ad3404e59d6023443cb575daa05336842228a",
      "url": "https://huggingface.co/api/models/google/gemma-3-27b-it/revision/main"
    },
    {
      "id": "SRC-0247",
      "name": "Gemma-3-27b-it：HF API tree main（safetensors 文件清单索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "tree .safetensors sum=54864980440 (12 files); model.safetensors.index.json metadata.total_size unverifiable (HTTP 401)",
      "url": "https://huggingface.co/api/models/google/gemma-3-27b-it/tree/main?recursive=true"
    },
    {
      "id": "SRC-0248",
      "name": "google-deepmind/gemma/main/gemma/gm/nn/_gemma.py（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "rolling; observed 2026-12-08",
      "url": "https://raw.githubusercontent.com/google-deepmind/gemma/main/gemma/gm/nn/_gemma.py"
    },
    {
      "id": "SRC-0249",
      "name": "Phi-4 Technical Report",
      "category": "K09",
      "status": "pending",
      "scope": "arXiv:2412.08905",
      "url": "https://arxiv.org/abs/2412.08905"
    },
    {
      "id": "SRC-0250",
      "name": "Phi-4：HF API safetensors.parameters（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "HF API safetensors.parameters.total=14659507200",
      "url": "https://huggingface.co/api/models/microsoft/phi-4"
    },
    {
      "id": "SRC-0251",
      "name": "Phi-4：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "2db69c1c3e91a05d2c64a3185acfbaf36f744e25",
      "url": "https://huggingface.co/api/models/microsoft/phi-4/revision/main"
    },
    {
      "id": "SRC-0252",
      "name": "Phi-4：LICENSE（索引标签）",
      "category": "K09",
      "status": "publisher-policy-identified",
      "scope": "MIT License, Copyright (c) Microsoft Corporation; HF API tags license:mit, cardData license mit",
      "url": "https://huggingface.co/microsoft/phi-4/resolve/main/LICENSE"
    },
    {
      "id": "SRC-0253",
      "name": "Phi-4：config.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "config.json @ 2db69c1c3e91a05d2c64a3185acfbaf36f744e25",
      "url": "https://huggingface.co/microsoft/phi-4/resolve/main/config.json"
    },
    {
      "id": "SRC-0254",
      "name": "Phi-4：model.safetensors.index.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "metadata.total_size=29319014400; tree .safetensors sum=29319042992 (6 files); NOT equal, diff=28592",
      "url": "https://huggingface.co/microsoft/phi-4/resolve/main/model.safetensors.index.json"
    },
    {
      "id": "SRC-0255",
      "name": "Qwen3-32B：model.safetensors.index.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "metadata.total_size=65524246528",
      "url": "https://huggingface.co/Qwen/Qwen3-32B/resolve/main/model.safetensors.index.json"
    },
    {
      "id": "SRC-0256",
      "name": "Qwen3-32B：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "9216db5781bf21249d130ec9da846c4624c16137",
      "url": "https://huggingface.co/api/models/Qwen/Qwen3-32B/revision/main"
    },
    {
      "id": "SRC-0257",
      "name": "Qwen3-32B：HF API tree main（safetensors 文件清单索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "9216db5781bf21249d130ec9da846c4624c16137",
      "url": "https://huggingface.co/api/models/Qwen/Qwen3-32B/tree/main?recursive=true"
    },
    {
      "id": "SRC-0258",
      "name": "Llama-3.1-8B-Instruct：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "0e9e39f249a16976918f6564b8830bc894c89659",
      "url": "https://huggingface.co/api/models/meta-llama/Llama-3.1-8B-Instruct/revision/main"
    },
    {
      "id": "SRC-0259",
      "name": "Llama-3.1-8B-Instruct：HF API tree main（safetensors 文件清单索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "0e9e39f249a16976918f6564b8830bc894c89659",
      "url": "https://huggingface.co/api/models/meta-llama/Llama-3.1-8B-Instruct/tree/main?recursive=true"
    },
    {
      "id": "SRC-0260",
      "name": "Llama-3.1-8B-Instruct：model.safetensors.index.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "未核实（401 门控）",
      "url": "https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/resolve/main/model.safetensors.index.json"
    },
    {
      "id": "SRC-0261",
      "name": "Llama-3.3-70B-Instruct：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "6f6073b423013f6a7d4d9f39144961bfbfbc386b",
      "url": "https://huggingface.co/api/models/meta-llama/Llama-3.3-70B-Instruct/revision/main"
    },
    {
      "id": "SRC-0262",
      "name": "Llama-3.3-70B-Instruct：HF API tree main（safetensors 文件清单索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "6f6073b423013f6a7d4d9f39144961bfbfbc386b",
      "url": "https://huggingface.co/api/models/meta-llama/Llama-3.3-70B-Instruct/tree/main?recursive=true"
    },
    {
      "id": "SRC-0263",
      "name": "Llama-3.3-70B-Instruct：model.safetensors.index.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "未核实（401 门控）",
      "url": "https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct/resolve/main/model.safetensors.index.json"
    },
    {
      "id": "SRC-0264",
      "name": "DeepSeek-V3：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "e815299b0bcbac849fa540c768ef21845365c9eb",
      "url": "https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3/revision/main"
    },
    {
      "id": "SRC-0265",
      "name": "DeepSeek-V3：HF API tree main（safetensors 文件清单索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "e815299b0bcbac849fa540c768ef21845365c9eb",
      "url": "https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3/tree/main?recursive=true"
    },
    {
      "id": "SRC-0266",
      "name": "DeepSeek-V3：model.safetensors.index.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "metadata.total_size=1369062772000",
      "url": "https://huggingface.co/deepseek-ai/DeepSeek-V3/resolve/main/model.safetensors.index.json"
    },
    {
      "id": "SRC-0267",
      "name": "DeepSeek-R1：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "56d4cbbb4d29f4355bab4b9a39ccb717a14ad5ad",
      "url": "https://huggingface.co/api/models/deepseek-ai/DeepSeek-R1/revision/main"
    },
    {
      "id": "SRC-0268",
      "name": "DeepSeek-R1：HF API tree main（safetensors 文件清单索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "56d4cbbb4d29f4355bab4b9a39ccb717a14ad5ad",
      "url": "https://huggingface.co/api/models/deepseek-ai/DeepSeek-R1/tree/main?recursive=true"
    },
    {
      "id": "SRC-0269",
      "name": "DeepSeek-R1：model.safetensors.index.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "metadata.total_size=1369062772000",
      "url": "https://huggingface.co/deepseek-ai/DeepSeek-R1/resolve/main/model.safetensors.index.json"
    },
    {
      "id": "SRC-0270",
      "name": "Mistral-7B-Instruct-v0.3：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "c170c708c41dac9275d15a8fff4eca08d52bab71",
      "url": "https://huggingface.co/api/models/mistralai/Mistral-7B-Instruct-v0.3/revision/main"
    },
    {
      "id": "SRC-0271",
      "name": "Mistral-7B-Instruct-v0.3：HF API tree main（safetensors 文件清单索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "c170c708c41dac9275d15a8fff4eca08d52bab71",
      "url": "https://huggingface.co/api/models/mistralai/Mistral-7B-Instruct-v0.3/tree/main?recursive=true"
    },
    {
      "id": "SRC-0272",
      "name": "Mistral-7B-Instruct-v0.3：model.safetensors.index.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "metadata.total_size=14496047104",
      "url": "https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3/resolve/main/model.safetensors.index.json"
    },
    {
      "id": "SRC-0273",
      "name": "Mixtral-8x7B-Instruct-v0.1：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "602298b38fe326f77cfaa480a57cd0494aaf3bfb",
      "url": "https://huggingface.co/api/models/mistralai/Mixtral-8x7B-Instruct-v0.1/revision/main"
    },
    {
      "id": "SRC-0274",
      "name": "Mixtral-8x7B-Instruct-v0.1：HF API tree main（safetensors 文件清单索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "602298b38fe326f77cfaa480a57cd0494aaf3bfb",
      "url": "https://huggingface.co/api/models/mistralai/Mixtral-8x7B-Instruct-v0.1/tree/main?recursive=true"
    },
    {
      "id": "SRC-0275",
      "name": "Mixtral-8x7B-Instruct-v0.1：model.safetensors.index.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "metadata.total_size=93405585408",
      "url": "https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1/resolve/main/model.safetensors.index.json"
    },
    {
      "id": "SRC-0276",
      "name": "Gemma-2-9b-it：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "11c9b309abf73637e4b6f9a3fa1e92e615547819",
      "url": "https://huggingface.co/api/models/google/gemma-2-9b-it/revision/main"
    },
    {
      "id": "SRC-0277",
      "name": "Gemma-2-9b-it：HF API tree main（safetensors 文件清单索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "11c9b309abf73637e4b6f9a3fa1e92e615547819",
      "url": "https://huggingface.co/api/models/google/gemma-2-9b-it/tree/main?recursive=true"
    },
    {
      "id": "SRC-0278",
      "name": "Gemma-2-9b-it：model.safetensors.index.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "未核实（401 门控）",
      "url": "https://huggingface.co/google/gemma-2-9b-it/resolve/main/model.safetensors.index.json"
    },
    {
      "id": "SRC-0279",
      "name": "gpt-oss-120b：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "b5c939de8f754692c1647ca79fbf85e8c1e70f8a",
      "url": "https://huggingface.co/api/models/openai/gpt-oss-120b/revision/main"
    },
    {
      "id": "SRC-0280",
      "name": "gpt-oss-120b：HF API tree main（safetensors 文件清单索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "b5c939de8f754692c1647ca79fbf85e8c1e70f8a",
      "url": "https://huggingface.co/api/models/openai/gpt-oss-120b/tree/main?recursive=true"
    },
    {
      "id": "SRC-0281",
      "name": "gpt-oss-120b：model.safetensors.index.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "metadata.total_size=65248815744",
      "url": "https://huggingface.co/openai/gpt-oss-120b/resolve/main/model.safetensors.index.json"
    },
    {
      "id": "SRC-0282",
      "name": "OPT-6.7b：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "a45aa65bbeb77c1558bc99bedc6779195462dab0",
      "url": "https://huggingface.co/api/models/facebook/opt-6.7b/revision/main"
    },
    {
      "id": "SRC-0283",
      "name": "OPT-6.7b：HF API tree main（safetensors 文件清单索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "a45aa65bbeb77c1558bc99bedc6779195462dab0",
      "url": "https://huggingface.co/api/models/facebook/opt-6.7b/tree/main?recursive=true"
    },
    {
      "id": "SRC-0284",
      "name": "OPT-6.7b：model.safetensors.index.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "无 index（HTTP 404）；无 model.safetensors；权重文件 pytorch_model-00001-of-00002.bin 9960750957 B + pytorch_model-00002-of-00002.bin 3356360185 B = 1",
      "url": "https://huggingface.co/facebook/opt-6.7b/resolve/main/model.safetensors.index.json"
    },
    {
      "id": "SRC-0285",
      "name": "Falcon-7B-Instruct：HF API revision main（config commit 索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "8782b5c5d8c9290412416618f36a133653e85285",
      "url": "https://huggingface.co/api/models/tiiuae/falcon-7b-instruct/revision/main"
    },
    {
      "id": "SRC-0286",
      "name": "Falcon-7B-Instruct：HF API tree main（safetensors 文件清单索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "8782b5c5d8c9290412416618f36a133653e85285",
      "url": "https://huggingface.co/api/models/tiiuae/falcon-7b-instruct/tree/main?recursive=true"
    },
    {
      "id": "SRC-0287",
      "name": "Falcon-7B-Instruct：model.safetensors.index.json（索引标签）",
      "category": "K09",
      "status": "pending",
      "scope": "metadata.total_size=14434379520",
      "url": "https://huggingface.co/tiiuae/falcon-7b-instruct/resolve/main/model.safetensors.index.json"
    },
    {
      "id": "SRC-0288",
      "name": "GPipe: Efficient Training of Giant Neural Networks using Pipeline Parallelism",
      "category": "K09",
      "status": "pending",
      "scope": "v5, 2019-07-25",
      "url": "https://arxiv.org/abs/1811.06965v5"
    },
    {
      "id": "SRC-0289",
      "name": "Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism",
      "category": "K09",
      "status": "pending",
      "scope": "v4, 2020-03-13",
      "url": "https://arxiv.org/abs/1909.08053v4"
    },
    {
      "id": "SRC-0290",
      "name": "ZeRO: Memory Optimizations Toward Training Trillion Parameter Models",
      "category": "K09",
      "status": "pending",
      "scope": "v3, 2020-05-13",
      "url": "https://arxiv.org/abs/1910.02054v3"
    },
    {
      "id": "SRC-0291",
      "name": "LoRA: Low-Rank Adaptation of Large Language Models",
      "category": "K09",
      "status": "pending",
      "scope": "v2, 2021-10-16",
      "url": "https://arxiv.org/abs/2106.09685v2"
    },
    {
      "id": "SRC-0292",
      "name": "Training Compute-Optimal Large Language Models",
      "category": "K09",
      "status": "pending",
      "scope": "v1, 2022-03-29",
      "url": "https://arxiv.org/abs/2203.15556v1"
    },
    {
      "id": "SRC-0293",
      "name": "Direct Preference Optimization: Your Language Model is Secretly a Reward Model",
      "category": "K09",
      "status": "pending",
      "scope": "v3, 2024-07-29",
      "url": "https://arxiv.org/abs/2305.18290v3"
    },
    {
      "id": "SRC-0294",
      "name": "Efficiently Programming Large Language Models using SGLang",
      "category": "K09",
      "status": "pending",
      "scope": "v1, 2023-12-12",
      "url": "https://arxiv.org/abs/2312.07104v1"
    },
    {
      "id": "SRC-0295",
      "name": "DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models",
      "category": "K09",
      "status": "pending",
      "scope": "v3, 2024-04-27",
      "url": "https://arxiv.org/abs/2402.03300v3"
    },
    {
      "id": "SRC-0296",
      "name": "SIA Understanding Dependencies in the U.S. Semiconductor Supply Chain",
      "category": "K12",
      "status": "pending",
      "scope": "rolling; observed 2026-12-09",
      "url": "https://www.semiconductors.org/understanding-dependencies-in-the-u-s-semiconductor-supply-chain/"
    },
    {
      "id": "SRC-0297",
      "name": "IEA Energy and AI Executive summary",
      "category": "K12",
      "status": "pending",
      "scope": "2025 report",
      "url": "https://www.iea.org/reports/energy-and-ai/executive-summary"
    },
    {
      "id": "SRC-0298",
      "name": "IEA Key Questions on Energy and AI Executive summary",
      "category": "K12",
      "status": "pending",
      "scope": "2026 report",
      "url": "https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary"
    },
    {
      "id": "SRC-0299",
      "name": "OCP Cold Plate",
      "category": "K06",
      "status": "pending",
      "scope": "rolling; observed 2026-12-09",
      "url": "https://www.opencompute.org/projects/cooling-environments/cold-plate/"
    },
    {
      "id": "SRC-0300",
      "name": "OCP Immersion Cooling",
      "category": "K06",
      "status": "pending",
      "scope": "rolling; observed 2026-12-09",
      "url": "https://www.opencompute.org/projects/cooling-environments/immersion/"
    },
    {
      "id": "SRC-0301",
      "name": "GitHub Actions disable and enable workflows",
      "category": "K07",
      "status": "pending",
      "scope": "rolling; observed 2026-12-09",
      "url": "https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows"
    },
    {
      "id": "SRC-0302",
      "name": "Biren BR100 at Hot Chips 34 (vendor deck)",
      "category": "K03",
      "status": "pending",
      "scope": "Hot Chips 34, Aug 2022",
      "url": "https://hc34.hotchips.org/assets/program/conference/day1/GPU%20HPC/HC2022.BirenTech.MikeHong.LingjieXu.v01.pdf"
    },
    {
      "id": "SRC-0303",
      "name": "Adam: A Method for Stochastic Optimization",
      "category": "K01",
      "status": "pending",
      "scope": "arXiv:1412.6980v9",
      "url": "https://arxiv.org/abs/1412.6980"
    },
    {
      "id": "SRC-0304",
      "name": "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks",
      "category": "K10",
      "status": "pending",
      "scope": "arXiv:2005.11401v4",
      "url": "https://arxiv.org/abs/2005.11401"
    },
    {
      "id": "SRC-0305",
      "name": "ReAct: Synergizing Reasoning and Acting in Language Models",
      "category": "K10",
      "status": "pending",
      "scope": "arXiv:2210.03629v3",
      "url": "https://arxiv.org/abs/2210.03629"
    },
    {
      "id": "SRC-0306",
      "name": "OWASP Top 10 for Large Language Model Applications",
      "category": "K10",
      "status": "pending",
      "scope": "2025 list (archive page)",
      "url": "https://genai.owasp.org/llm-top-10/"
    },
    {
      "id": "SRC-0307",
      "name": "DMTF Redfish Standard",
      "category": "K06",
      "status": "pending",
      "scope": "DSP0266 v1.25.0 (2026-09-14)",
      "url": "https://www.dmtf.org/standards/redfish"
    },
    {
      "id": "SRC-0308",
      "name": "Power Usage Effectiveness (IEEE Technology Navigator)",
      "category": "K06",
      "status": "pending",
      "scope": "PUE 定义与计算；ISO/IEC 30134-2:2016",
      "url": "https://technav.ieee.org/topic/power-usage-effectiveness/"
    },
    {
      "id": "SRC-0309",
      "name": "Qwen3 Technical Report",
      "category": "K09",
      "status": "pending",
      "scope": "arXiv:2505.09388",
      "url": "https://arxiv.org/abs/2505.09388"
    },
    {
      "id": "SRC-0310",
      "name": "Qwen3-235B-A22B-Instruct-2507 config",
      "category": "K09",
      "status": "pending",
      "scope": "config.json / config_1m.json (search-index cached text)",
      "url": "https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507/resolve/main/config.json"
    },
    {
      "id": "SRC-0311",
      "name": "Lambda GPU Cloud Pricing",
      "category": "K12",
      "status": "pending",
      "scope": "定价页快照",
      "url": "https://lambda.ai/pricing"
    },
    {
      "id": "SRC-0312",
      "name": "OpenAI API Pricing",
      "category": "K12",
      "status": "pending",
      "scope": "定价页快照",
      "url": "https://developers.openai.com/api/docs/pricing"
    },
    {
      "id": "SRC-0313",
      "name": "Claude API Pricing per 1M Tokens (Dec 2026)",
      "category": "K12",
      "status": "pending",
      "scope": "2026-12-08 复核",
      "url": "https://underclassic.com/claude-api-pricing.html"
    },
    {
      "id": "SRC-0314",
      "name": "Claude API Pricing (Dec 2026): Token Rates & Real Bills",
      "category": "K12",
      "status": "pending",
      "scope": "2026-12-07 核对",
      "url": "https://reflektlab.ai/blog/claude-api-pricing/"
    },
    {
      "id": "SRC-0315",
      "name": "Google TPU Price 2026: Ironwood, Trillium, v5p, v5e",
      "category": "K12",
      "status": "pending",
      "scope": "2026-12-04 核对",
      "url": "https://physicalailab.io/en/google-tpu-price-2026-ironwood-trillium-v5p-v5e-per-chip-hour/"
    },
    {
      "id": "SRC-0316",
      "name": "TPU Pricing: Google Cloud Chip-Hour Rates vs GPUs",
      "category": "K12",
      "status": "pending",
      "scope": "2026-12-09 核对",
      "url": "https://leanopstech.com/blog/google-cloud-tpu-pricing/"
    },
    {
      "id": "SRC-0317",
      "name": "p5.48xlarge pricing in N. Virginia: on-demand, RI, Savings Plans",
      "category": "K12",
      "status": "pending",
      "scope": "2026-12-06 快照",
      "url": "https://trucost.cloud/instances/ec2/us-east-1/p5.48xlarge"
    },
    {
      "id": "SRC-0318",
      "name": "AWS H100 Pricing 2026: P5 Cost vs Spheron and Neoclouds",
      "category": "K12",
      "status": "pending",
      "scope": "2026-05-21 价目基准",
      "url": "https://www.spheron.network/blog/aws-h100-pricing-2026/"
    },
    {
      "id": "SRC-0319",
      "name": "DGX Spark 64GB: $4,999 for Half the RAM (Oct 23)",
      "category": "K12",
      "status": "pending",
      "scope": "2026-10-03 核对",
      "url": "https://explainx.ai/blog/nvidia-dgx-spark-4999-memory-cut-october-2026"
    },
    {
      "id": "SRC-0320",
      "name": "NVIDIA DGX Spark Price, Specs and Business Uses (2026)",
      "category": "K12",
      "status": "pending",
      "scope": "2026-12-09 核对",
      "url": "https://www.layer3labs.io/guides/dgx-spark-explained"
    },
    {
      "id": "SRC-0321",
      "name": "NVIDIA DGX Spark: Price, Specs and Rent vs Buy (2026)",
      "category": "K12",
      "status": "pending",
      "scope": "2026-10-08 核对",
      "url": "https://www.aquanode.io/blog/nvidia-dgx-spark-guide"
    },
    {
      "id": "SRC-0322",
      "name": "Unveiling the Real Bottlenecks of TSMC",
      "category": "K02",
      "status": "pending",
      "scope": "2026-12-09 核对",
      "url": "https://eu.36kr.com/en/p/3627284731446275"
    },
    {
      "id": "SRC-0323",
      "name": "TSMC plans nine 2nm fabs and record $38–42 billion capex in 2025",
      "category": "K02",
      "status": "pending",
      "scope": "2025 年技术研讨会口径",
      "url": "https://www.notebookcheck.net/TSMC-plans-nine-2nm-fabs-and-record-38-42-billion-capex-in-2025.1018499.0.html"
    },
    {
      "id": "SRC-0324",
      "name": "TSMC: Can Its Foundry Dominance Survive the AI Semiconductor Boom?",
      "category": "K02",
      "status": "pending",
      "scope": "2026-11-08",
      "url": "https://www.thecodew.com/2026/11/company-deep-dive-tsmc-foundry-dominance.html"
    },
    {
      "id": "SRC-0325",
      "name": "HBM3E vs. HBM4 vs. HBM4E: what changes, and who supplies whom",
      "category": "K04",
      "status": "pending",
      "scope": "2026-12-09 核对",
      "url": "https://chipdecoder.com/analysis/articles/hbm3e-vs-hbm4-vs-hbm4e"
    },
    {
      "id": "SRC-0326",
      "name": "HBM4 Market Share 2026: Samsung vs SK Hynix vs Micron",
      "category": "K04",
      "status": "pending",
      "scope": "2026 年中核对",
      "url": "https://siliconanalysts.com/analysis/hbm4-market-share-race-2026"
    },
    {
      "id": "SRC-0327",
      "name": "HBM4 Explained: Bandwidth, Base Dies, Suppliers and What Changes for AI Chips in 2027",
      "category": "K04",
      "status": "pending",
      "scope": "2026-11-13",
      "url": "https://blog.digitalelectronics.co.in/2026/11/hbm4-explained-bandwidth-base-dies.html"
    },
    {
      "id": "SRC-0328",
      "name": "End of Life Notices — NVIDIA AI Enterprise Lifecycle Policy",
      "category": "K07",
      "status": "pending",
      "scope": "latest",
      "url": "https://docs.nvidia.com/ai-enterprise/lifecycle/latest/eol-notices.html"
    },
    {
      "id": "SRC-0329",
      "name": "GPU Server Lifespan: Planning a Five-Year Lifecycle",
      "category": "K07",
      "status": "pending",
      "scope": "2026-11-19",
      "url": "https://eurokommerz.at/blog/gpu-server-lifecycle-five-years/"
    },
    {
      "id": "SRC-0330",
      "name": "NVIDIA GPU End of Life: Driver, CUDA and vGPU Support Status",
      "category": "K07",
      "status": "pending",
      "scope": "2026-08-18 核对",
      "url": "https://pcnmobile.com/nvidia-gpu-lifecycle-end-of-life-and-support-status-in-2026/"
    },
    {
      "id": "SRC-0331",
      "name": "The CUDA and ROCm Software Stacks, Layer by Layer",
      "category": "K07",
      "status": "pending",
      "scope": "2026-12-09 核对",
      "url": "https://topnotchnote.com/gpu/cuda_rocm_stack"
    },
    {
      "id": "SRC-0332",
      "name": "vLLM vs. SGLang (2026): v0.34.0, KV Cache & Serving Guide",
      "category": "K07",
      "status": "pending",
      "scope": "2026-12-02 核对",
      "url": "https://www.geek.college/i/vllm-vs-sglang-self-hosted-inference-guide"
    },
    {
      "id": "SRC-0333",
      "name": "vLLM vs llama.cpp vs SGLang: Which Should You Use?",
      "category": "K07",
      "status": "pending",
      "scope": "2026-12-03 核对",
      "url": "https://axiomi.si/guides/vllm-vs-llama-cpp"
    },
    {
      "id": "SRC-0334",
      "name": "What is ROCm?",
      "category": "K07",
      "status": "pending",
      "scope": "2026-12-07",
      "url": "https://temperature2.com/p/2026-12-07-learning-what-is-rocm/"
    },
    {
      "id": "SRC-0335",
      "name": "IBM System/360 architecture history",
      "category": "K03",
      "status": "pending",
      "scope": "1964 historical account",
      "url": "https://www.ibm.com/docs/en/zos-basic-skills?topic=today-s360-turning-point-in-mainframe-history"
    },
    {
      "id": "SRC-0336",
      "name": "Computer History Museum 1971",
      "category": "K03",
      "status": "pending",
      "scope": "1971 timeline",
      "url": "https://www.computerhistory.org/timeline/1971/"
    },
    {
      "id": "SRC-0337",
      "name": "Computer History Museum 1981",
      "category": "K03",
      "status": "pending",
      "scope": "1981 timeline",
      "url": "https://www.computerhistory.org/timeline/1981/"
    },
    {
      "id": "SRC-0338",
      "name": "ImageNet Classification with Deep Convolutional Neural Networks",
      "category": "K08",
      "status": "pending",
      "scope": "NeurIPS 2012",
      "url": "https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c-Abstract.html"
    },
    {
      "id": "SRC-0339",
      "name": "In-Datacenter Performance Analysis of a Tensor Processing Unit",
      "category": "K03",
      "status": "pending",
      "scope": "ISCA 2017",
      "url": "https://research.google/pubs/in-datacenter-performance-analysis-of-a-tensor-processing-unit/"
    },
    {
      "id": "SRC-0340",
      "name": "RFC 9293 TCP",
      "category": "K05",
      "status": "pending",
      "scope": "RFC 9293 (2022)",
      "url": "https://www.rfc-editor.org/info/rfc9293/"
    },
    {
      "id": "SRC-0341",
      "name": "RFC 9000 QUIC",
      "category": "K05",
      "status": "pending",
      "scope": "RFC 9000 (2021)",
      "url": "https://www.rfc-editor.org/info/rfc9000/"
    },
    {
      "id": "SRC-0342",
      "name": "NVIDIA MLNX_OFED RoCE",
      "category": "K05",
      "status": "pending",
      "scope": "24.10-5.1.6.1 LTS",
      "url": "https://networking-docs.nvidia.com/mlnxofedswum/24.10-5.1.6.1lts/rdma-over-converged-ethernet-roce"
    },
    {
      "id": "SRC-0343",
      "name": "Ethernet Alliance 2025 roadmap",
      "category": "K05",
      "status": "pending",
      "scope": "2025 roadmap",
      "url": "https://ethernetalliance.org/2025-ethernet-alliance-roadmap/"
    },
    {
      "id": "SRC-0344",
      "name": "Linux kernel Control Group v2",
      "category": "K07",
      "status": "pending",
      "scope": "rolling; observed 2026-12-10",
      "url": "https://docs.kernel.org/admin-guide/cgroup-v2.html"
    },
    {
      "id": "SRC-0345",
      "name": "Linux kernel I/O statistics fields",
      "category": "K04",
      "status": "pending",
      "scope": "rolling; observed 2026-12-10",
      "url": "https://docs.kernel.org/admin-guide/iostats.html"
    },
    {
      "id": "SRC-0346",
      "name": "Linux kernel ext4 journal",
      "category": "K04",
      "status": "pending",
      "scope": "rolling; observed 2026-12-10",
      "url": "https://docs.kernel.org/filesystems/ext4/journal.html"
    },
    {
      "id": "SRC-0347",
      "name": "CUDA Toolkit 12.9 Release Notes",
      "category": "K07",
      "status": "pending",
      "scope": "12.9.0",
      "url": "https://docs.nvidia.com/cuda/archive/12.9.0/cuda-toolkit-release-notes/index.html"
    },
    {
      "id": "SRC-0348",
      "name": "ROCm 7.0.0 compatibility matrix",
      "category": "K07",
      "status": "pending",
      "scope": "7.0.0",
      "url": "https://rocm.docs.amd.com/en/docs-7.0.0/compatibility/compatibility-matrix.html"
    },
    {
      "id": "SRC-0349",
      "name": "vLLM 0.11.2 GPU installation",
      "category": "K07",
      "status": "pending",
      "scope": "0.11.2",
      "url": "https://docs.vllm.ai/en/v0.11.2/getting_started/installation/gpu/"
    },
    {
      "id": "SRC-0350",
      "name": "OWASP Prompt Injection Prevention Cheat Sheet",
      "category": "K10",
      "status": "pending",
      "scope": "rolling; observed 2026-12-10",
      "url": "https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html"
    },
    {
      "id": "SRC-0351",
      "name": "MIT 6.006 Introduction to Algorithms",
      "category": "K01",
      "status": "pending",
      "scope": "2020 spring",
      "url": "https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/"
    },
    {
      "id": "SRC-0352",
      "name": "LLVM Language Reference Manual",
      "category": "K07",
      "status": "pending",
      "scope": "rolling; observed 2026-12-10",
      "url": "https://llvm.org/docs/LangRef.html"
    },
    {
      "id": "SRC-0353",
      "name": "Yosys introduction",
      "category": "K02",
      "status": "pending",
      "scope": "rolling; observed 2026-12-10",
      "url": "https://github.com/YosysHQ/yosys/blob/main/docs/source/introduction.rst?plain=true"
    },
    {
      "id": "SRC-0354",
      "name": "AMD Vitis HLS Pipelining Loops",
      "category": "K03",
      "status": "pending",
      "scope": "2024.1",
      "url": "https://docs.amd.com/r/2024.1-English/ug1399-vitis-hls/Pipelining-Loops"
    },
    {
      "id": "SRC-0355",
      "name": "Linux CXL device types",
      "category": "K04",
      "status": "pending",
      "scope": "rolling; observed 2026-12-10",
      "url": "https://docs.kernel.org/driver-api/cxl/devices/device-types.html"
    },
    {
      "id": "SRC-0356",
      "name": "Linux CXL memory devices",
      "category": "K04",
      "status": "pending",
      "scope": "6.15",
      "url": "https://docs.kernel.org/6.15/driver-api/cxl/memory-devices.html"
    },
    {
      "id": "SRC-0357",
      "name": "Ceph Reef Architecture",
      "category": "K04",
      "status": "pending",
      "scope": "Reef",
      "url": "https://docs.ceph.com/en/reef/architecture/"
    },
    {
      "id": "SRC-0358",
      "name": "NVIDIA Cumulus RoCE",
      "category": "K05",
      "status": "pending",
      "scope": "5.3",
      "url": "https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-53/Layer-1-and-Switch-Ports/Quality-of-Service/RDMA-over-Converged-Ethernet-RoCE/"
    },
    {
      "id": "SRC-0359",
      "name": "NVIDIA MLNX-OS Subnet Manager",
      "category": "K05",
      "status": "pending",
      "scope": "3.11.2006",
      "url": "https://networking-docs.nvidia.com/mlnxosum/3112006/subnet-manager"
    },
    {
      "id": "SRC-0360",
      "name": "NVIDIA LinkX Cables and Transceivers",
      "category": "K05",
      "status": "pending",
      "scope": "rolling; observed 2026-12-10",
      "url": "https://www.nvidia.com/en-us/networking/products/interconnect/"
    },
    {
      "id": "SRC-0361",
      "name": "NVIDIA HGX AI Factory logical network architecture",
      "category": "K06",
      "status": "pending",
      "scope": "rolling; observed 2026-12-10",
      "url": "https://docs.nvidia.com/reference-architectures/hgx-ai-factory-h100-h200-b200/network-logical-architecture"
    },
    {
      "id": "SRC-0362",
      "name": "Linux KVM API",
      "category": "K07",
      "status": "pending",
      "scope": "6.12",
      "url": "https://docs.kernel.org/6.12/virt/kvm/api.html"
    },
    {
      "id": "SRC-0363",
      "name": "Linux VFIO",
      "category": "K07",
      "status": "pending",
      "scope": "6.12",
      "url": "https://docs.kernel.org/6.12/driver-api/vfio.html"
    },
    {
      "id": "SRC-0364",
      "name": "TensorRT Layer Fusion Catalog",
      "category": "K07",
      "status": "pending",
      "scope": "11.5.0",
      "url": "https://docs.nvidia.com/deeplearning/tensorrt/11.5.0/performance/fusion-catalog.html"
    },
    {
      "id": "SRC-0365",
      "name": "Hugging Face Transformers Generation",
      "category": "K08",
      "status": "pending",
      "scope": "4.56.0",
      "url": "https://huggingface.co/docs/transformers/v4.56.0/en/main_classes/text_generation"
    },
    {
      "id": "SRC-0366",
      "name": "Learning Transferable Visual Models From Natural Language Supervision",
      "category": "K08",
      "status": "pending",
      "scope": "2021 paper entry",
      "url": "https://arxiv.org/abs/2103.00020"
    },
    {
      "id": "SRC-0367",
      "name": "NIST Confidence Limits for the Mean",
      "category": "K11",
      "status": "pending",
      "scope": "handbook; observed 2026-12-10",
      "url": "https://itl.nist.gov/div898/handbook/eda/section3/eda352.htm"
    },
    {
      "id": "SRC-0368",
      "name": "MLCommons Power Working Group",
      "category": "K11",
      "status": "pending",
      "scope": "rolling; observed 2026-12-10",
      "url": "https://mlcommons.org/working-groups/benchmarks/power/"
    },
    {
      "id": "SRC-0369",
      "name": "SIA Semiconductor Market Data",
      "category": "K12",
      "status": "pending",
      "scope": "rolling; observed 2026-12-10",
      "url": "https://www.semiconductors.org/data-resources/market-data/"
    },
    {
      "id": "SRC-0370",
      "name": "SIA October semiconductor sales",
      "category": "K12",
      "status": "pending",
      "scope": "October 2026 reporting period",
      "url": "https://www.semiconductors.org/global-semiconductor-sales-increase-5-9-month-to-month-in-october/"
    },
    {
      "id": "SRC-0371",
      "name": "MLPerf Inference v5.1 Cisco HGX-H100_H100-SXM-80GBx32_TRT",
      "category": "K11",
      "status": "pending",
      "scope": "5ea4f62ef62536e6bf4d78a9b440fb9035ddfb4a",
      "url": "https://github.com/mlcommons/inference_results_v5.1/blob/5ea4f62ef62536e6bf4d78a9b440fb9035ddfb4a/closed/Cisco/results/HGX-H100_H100-SXM-80GBx32_TRT/README.md"
    },
    {
      "id": "SRC-0372",
      "name": "MLPerf Inference v5.1 AMD 8xMI300X_2xEPYC_9575F",
      "category": "K11",
      "status": "pending",
      "scope": "5ea4f62ef62536e6bf4d78a9b440fb9035ddfb4a",
      "url": "https://github.com/mlcommons/inference_results_v5.1/blob/5ea4f62ef62536e6bf4d78a9b440fb9035ddfb4a/closed/AMD/results/8xMI300X_2xEPYC_9575F/README.md"
    },
    {
      "id": "SRC-0373",
      "name": "MLPerf Inference v5.1 AMD 8xMI325X_2xEPYC_9575F_1",
      "category": "K11",
      "status": "pending",
      "scope": "5ea4f62ef62536e6bf4d78a9b440fb9035ddfb4a",
      "url": "https://github.com/mlcommons/inference_results_v5.1/blob/5ea4f62ef62536e6bf4d78a9b440fb9035ddfb4a/closed/AMD/results/8xMI325X_2xEPYC_9575F_1/README.md"
    },
    {
      "id": "SRC-0374",
      "name": "MLPerf Inference v5.1 NVIDIA B200-SXM-180GBx8_TRT",
      "category": "K11",
      "status": "pending",
      "scope": "5ea4f62ef62536e6bf4d78a9b440fb9035ddfb4a",
      "url": "https://github.com/mlcommons/inference_results_v5.1/blob/5ea4f62ef62536e6bf4d78a9b440fb9035ddfb4a/closed/NVIDIA/results/B200-SXM-180GBx8_TRT/README.md"
    },
    {
      "id": "SRC-0375",
      "name": "Qwen3-235B-A22B-Instruct-2507 pinned config.json",
      "category": "K09",
      "status": "pending",
      "scope": "850026973460d40368212eb5cc8ac84695bdcd18",
      "url": "https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507/blob/850026973460d40368212eb5cc8ac84695bdcd18/config.json"
    },
    {
      "id": "SRC-0376",
      "name": "Qwen3-235B-A22B-Instruct-2507 pinned LICENSE",
      "category": "K09",
      "status": "pending",
      "scope": "850026973460d40368212eb5cc8ac84695bdcd18",
      "url": "https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507/blob/850026973460d40368212eb5cc8ac84695bdcd18/LICENSE"
    },
    {
      "id": "SRC-0377",
      "name": "MikroTik CRS812 DDQ product",
      "category": "K05",
      "status": "pending",
      "scope": "dated web observation 2026-12-10; content not frozen",
      "url": "https://mikrotik.com/product/crs812_ddq"
    },
    {
      "id": "SRC-0378",
      "name": "MikroTik NVIDIA DGX Spark cluster guide",
      "category": "K05",
      "status": "pending",
      "scope": "dated web observation 2026-12-10; content not frozen",
      "url": "https://manual.mikrotik.com/docs/bridging-and-switching/user-guides/nvidia-dgx-spark/"
    },
    {
      "id": "SRC-0379",
      "name": "NVIDIA Spectrum Ethernet switching product tables",
      "category": "K05",
      "status": "pending",
      "scope": "dated web observation 2026-12-10; content not frozen",
      "url": "https://www.nvidia.com/en-us/networking/ethernet-switching0/"
    },
    {
      "id": "SRC-0380",
      "name": "NVIDIA HGX AI Factory networking hardware",
      "category": "K05",
      "status": "pending",
      "scope": "dated web observation 2026-12-10; content not frozen",
      "url": "https://docs.nvidia.com/reference-architectures/hgx-ai-factory-h100-h200-b200/networking-hardware"
    },
    {
      "id": "SRC-0381",
      "name": "Dell PowerEdge R760 product",
      "category": "K06",
      "status": "pending",
      "scope": "dated web observation 2026-12-10; content not frozen",
      "url": "https://www.dell.com/en-ie/shop/ipovw/poweredge-r760"
    },
    {
      "id": "SRC-0382",
      "name": "Dell PowerEdge R7625 memory specifications",
      "category": "K06",
      "status": "pending",
      "scope": "dated web observation 2026-12-10; content not frozen",
      "url": "https://www.dell.com/support/manuals/en-na/oth-xlr7625/per7625_ism_pub/memory-specifications?guid=guid-0cc590c9-522e-407f-a4f4-1a2ae8c04399&lang=en-us"
    },
    {
      "id": "SRC-0383",
      "name": "Solidigm D5-P5336 product",
      "category": "K04",
      "status": "pending",
      "scope": "dated web observation 2026-12-10; content not frozen",
      "url": "https://www.solidigm.com/products/data-center/d5/p5336.html"
    },
    {
      "id": "SRC-0384",
      "name": "Samsung PM1743 product",
      "category": "K04",
      "status": "pending",
      "scope": "dated web observation 2026-12-10; content not frozen",
      "url": "https://semiconductor.samsung.com/ssd/enterprise-ssd/pm1743/"
    },
    {
      "id": "SRC-0385",
      "name": "Micron 9550 NVMe SSD product",
      "category": "K04",
      "status": "pending",
      "scope": "dated web observation 2026-12-10; content not frozen",
      "url": "https://www.micron.com/products/storage/ssd/data-center-ssd/9550-ssd"
    },
    {
      "id": "SRC-0386",
      "name": "OpenAI Whisper large-v3 model card",
      "category": "K09",
      "status": "pending",
      "scope": "dated web observation 2026-12-10; content not frozen",
      "url": "https://huggingface.co/openai/whisper-large-v3"
    },
    {
      "id": "SRC-0387",
      "name": "Google SigLIP base patch16 224 model card",
      "category": "K09",
      "status": "pending",
      "scope": "dated web observation 2026-12-10; content not frozen",
      "url": "https://huggingface.co/google/siglip-base-patch16-224"
    },
    {
      "id": "SRC-0388",
      "name": "Black Forest Labs FLUX.1 schnell model card",
      "category": "K09",
      "status": "pending",
      "scope": "dated web observation 2026-12-10; content not frozen",
      "url": "https://huggingface.co/black-forest-labs/FLUX.1-schnell"
    },
    {
      "id": "SRC-0389",
      "name": "Wan-AI Wan2.1 T2V 1.3B model card",
      "category": "K09",
      "status": "pending",
      "scope": "dated web observation 2026-12-10; content not frozen",
      "url": "https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B"
    },
    {
      "id": "SRC-0390",
      "name": "Google Cloud TPU regional prices",
      "category": "K12",
      "status": "pending",
      "scope": "rolling; observed 2026-12-10",
      "url": "https://cloud.google.com/tpu/pricing"
    },
    {
      "id": "SRC-0391",
      "name": "NVIDIA data center driver support matrix",
      "category": "K12",
      "status": "pending",
      "scope": "rolling; observed 2026-12-10",
      "url": "https://docs.nvidia.com/datacenter/tesla/drivers/latest/supported-drivers-and-cuda-toolkit-versions.html"
    },
    {
      "id": "SRC-0392",
      "name": "Lenovo ThinkSystem SR675 V3 product guide",
      "category": "K06",
      "status": "pending",
      "scope": "rolling; observed 2026-12-10",
      "url": "https://lenovopress.lenovo.com/lp1611-thinksystem-sr675-v3-server"
    },
    {
      "id": "SRC-0393",
      "name": "NetApp AFF A90 key specifications",
      "category": "K04",
      "status": "pending",
      "scope": "rolling; observed 2026-12-10",
      "url": "https://docs.netapp.com/us-en/ontap-systems/a70-90/a90-key-specifications.html"
    },
    {
      "id": "SRC-0394",
      "name": "NVIDIA DGX B300 SuperPOD major components",
      "category": "K05",
      "status": "pending",
      "scope": "rolling; observed 2026-12-10",
      "url": "https://docs.nvidia.com/dgx-superpod/reference-architecture/scalable-infrastructure-b300/latest/components.html"
    },
    {
      "id": "SRC-0395",
      "name": "Whisper large-v3 public model metadata",
      "category": "K09",
      "status": "pending",
      "scope": "06f233fe06e710322aca913c1bc4249a0d71fce1",
      "url": "https://huggingface.co/api/models/openai/whisper-large-v3"
    },
    {
      "id": "SRC-0396",
      "name": "SigLIP base patch16 224 pinned configuration",
      "category": "K09",
      "status": "pending",
      "scope": "7fd15f0689c79d79e38b1c2e2e2370a7bf2761ed",
      "url": "https://huggingface.co/google/siglip-base-patch16-224/blob/7fd15f0689c79d79e38b1c2e2e2370a7bf2761ed/config.json"
    },
    {
      "id": "SRC-0397",
      "name": "FLUX.1 schnell public model metadata",
      "category": "K09",
      "status": "pending",
      "scope": "169573f54945f633efbe126a40a5676b4228363c",
      "url": "https://huggingface.co/api/models/black-forest-labs/FLUX.1-schnell"
    },
    {
      "id": "SRC-0398",
      "name": "Wan2.1 T2V 1.3B pinned configuration",
      "category": "K09",
      "status": "pending",
      "scope": "37ec512624d61f7aa208f7ea8140a131f93afc9a",
      "url": "https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B/blob/37ec512624d61f7aa208f7ea8140a131f93afc9a/config.json"
    },
    {
      "id": "SRC-0399",
      "name": "Wan2.1 T2V 1.3B pinned license",
      "category": "K09",
      "status": "pending",
      "scope": "37ec512624d61f7aa208f7ea8140a131f93afc9a",
      "url": "https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B/blob/37ec512624d61f7aa208f7ea8140a131f93afc9a/LICENSE.txt"
    },
    {
      "id": "SRC-0400",
      "name": "AMD MI350X official specifications",
      "category": "K03",
      "status": "pending",
      "scope": "publisher web observation 2026-12-10",
      "url": "https://www.amd.com/en/products/accelerators/instinct/mi350/mi350x.html"
    },
    {
      "id": "SRC-0401",
      "name": "AMD MI355X official specifications",
      "category": "K03",
      "status": "pending",
      "scope": "publisher web observation 2026-12-10",
      "url": "https://www.amd.com/en/products/accelerators/instinct/mi350/mi355x.html"
    },
    {
      "id": "SRC-0402",
      "name": "NVIDIA RTX PRO 6000 Blackwell Server Edition official specifications",
      "category": "K03",
      "status": "pending",
      "scope": "publisher web observation 2026-12-10",
      "url": "https://www.nvidia.com/en-us/data-center/rtx-pro-6000-blackwell-server-edition/"
    },
    {
      "id": "SRC-0403",
      "name": "NVIDIA RTX PRO 6000 Blackwell Workstation Edition official specifications",
      "category": "K03",
      "status": "pending",
      "scope": "publisher web observation 2026-12-10",
      "url": "https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/rtx-pro-6000/"
    },
    {
      "id": "SRC-0404",
      "name": "NVIDIA B300 (DGX B300 nominal GPU) official specifications",
      "category": "K03",
      "status": "pending",
      "scope": "publisher web observation 2026-12-10",
      "url": "https://docs.nvidia.com/dgx/dgxb300-user-guide/introduction-to-dgxb300.html"
    },
    {
      "id": "SRC-0405",
      "name": "FlashAttention-2 version 1 full paper",
      "category": "K07",
      "status": "pending",
      "scope": "arXiv:2307.08691v1",
      "url": "https://arxiv.org/html/2307.08691v1"
    },
    {
      "id": "SRC-0406",
      "name": "ASML EUV lithography systems and history",
      "category": "K02",
      "status": "pending",
      "scope": "dated web observation 2026-12-10",
      "url": "https://www.asml.com/en/products/euv-lithography-systems"
    },
    {
      "id": "SRC-0407",
      "name": "ASML TWINSCAN EXE:5200B",
      "category": "K02",
      "status": "pending",
      "scope": "dated web observation 2026-12-10",
      "url": "https://www.asml.com/en/products/euv-lithography-systems/twinscan-exe-5200b"
    },
    {
      "id": "SRC-0408",
      "name": "NetApp ONTAP hardware end of availability",
      "category": "K04",
      "status": "pending",
      "scope": "rolling observed 2026-12-14",
      "url": "https://docs.netapp.com/us-en/ontap-systems/endofavail/index.html"
    },
    {
      "id": "SRC-0409",
      "name": "NetApp ONTAP hardware no longer supported",
      "category": "K04",
      "status": "pending",
      "scope": "2026-08-04 page",
      "url": "https://docs.netapp.com/us-en/ontap-systems/eoa-hardware.html"
    },
    {
      "id": "SRC-0410",
      "name": "AMD MI3xx ROCm transition advisory AN-72381",
      "category": "K07",
      "status": "pending",
      "scope": "revision 1.0; 2026-04-17",
      "url": "https://docs.amd.com/r/en-US/ROCm_6.x_to_7.x_Software_Upgrade_and_Downgrade_Advisory_AMD_Instinct_MI3xx_Series_AN-72381/Summary?contentId=9y8gU7ykJ1lOD~0o4wChmw"
    },
    {
      "id": "SRC-0411",
      "name": "AMD amdgpu user space support matrix 7.0.1",
      "category": "K07",
      "status": "pending",
      "scope": "7.0.1 docs; 2026-06-05",
      "url": "https://rocm.docs.amd.com/projects/install-on-linux/en/docs-7.0.1/reference/user-kernel-space-compat-matrix.html"
    },
    {
      "id": "SRC-0412",
      "name": "Lenovo ThinkSystem A10 24GB product guide",
      "category": "K06",
      "status": "pending",
      "scope": "2026-06-30 change history",
      "url": "https://lenovopress.lenovo.com/lp1816-thinksystem-nvidia-a10-24gb-pcie-gen4-passive-gpu"
    },
    {
      "id": "SRC-0413",
      "name": "Lenovo ThinkSystem ConnectX-5 EN adapter guide",
      "category": "K05",
      "status": "pending",
      "scope": "2025-01-04 change history",
      "url": "https://lenovopress.lenovo.com/lp1351-thinksystem-mellanox-connectx5-en-25gbe-sfp28-ethernet-adapter"
    },
    {
      "id": "SRC-0414",
      "name": "TSMC CoWoS technology",
      "category": "K02",
      "status": "pending",
      "scope": "rolling observed 2026-12-14",
      "url": "https://3dfabric.tsmc.com/english/dedicatedFoundry/technology/cowos.htm"
    },
    {
      "id": "SRC-0415",
      "name": "TSMC SoIC technology",
      "category": "K02",
      "status": "pending",
      "scope": "rolling observed 2026-12-14",
      "url": "https://3dfabric.tsmc.com/english/dedicatedFoundry/technology/SoIC.htm"
    },
    {
      "id": "SRC-0416",
      "name": "Micron HBM4 volume production announcement",
      "category": "K02",
      "status": "pending",
      "scope": "2026-03-16 press release",
      "url": "https://investors.micron.com/news/press-release/2026/Micron-in-High-Volume-Production-of-HBM4-Designed-for-NVIDIA-Vera-Rubin-PCIe-Gen6-SSD-and-SOCAMM2-03-16-2026/default.aspx"
    },
    {
      "id": "SRC-0417",
      "name": "NVIDIA GeForce 50 series comparison specifications",
      "category": "K03",
      "status": "pending",
      "scope": "rolling observed 2026-12-14",
      "url": "https://www.nvidia.com/en-us/geforce/graphics-cards/compare/?section=compare-16"
    },
    {
      "id": "SRC-0418",
      "name": "AMD Radeon AI PRO R9700 specifications",
      "category": "K03",
      "status": "pending",
      "scope": "rolling observed 2026-12-14",
      "url": "https://www.amd.com/en/products/graphics/workstations/radeon-ai-pro/ai-9000-series/amd-radeon-ai-pro-r9700.html"
    },
    {
      "id": "SRC-0419",
      "name": "AMD Radeon RX 9070 XT specifications",
      "category": "K03",
      "status": "pending",
      "scope": "rolling observed 2026-12-14",
      "url": "https://www.amd.com/en/products/graphics/desktops/radeon/9000-series/amd-radeon-rx-9070XT.html"
    },
    {
      "id": "SRC-0420",
      "name": "Intel Arc B580 specifications",
      "category": "K03",
      "status": "pending",
      "scope": "rolling observed 2026-12-14",
      "url": "https://www.intel.com/content/www/us/en/products/sku/241598/intel-arc-b580-graphics/specifications.html"
    },
    {
      "id": "SRC-0421",
      "name": "Intel Arc B570 specifications",
      "category": "K03",
      "status": "pending",
      "scope": "rolling observed 2026-12-14",
      "url": "https://www.intel.com/content/www/us/en/products/sku/241676/intel-arc-b570-graphics/specifications.html"
    },
    {
      "id": "SRC-0422",
      "name": "BAAI/bge-m3 public metadata",
      "category": "K09",
      "status": "pending",
      "scope": "5617a9f61b028005a4858fdac845db406aefb181",
      "url": "https://huggingface.co/api/models/BAAI/bge-m3"
    },
    {
      "id": "SRC-0423",
      "name": "BAAI/bge-m3 pinned configuration",
      "category": "K09",
      "status": "pending",
      "scope": "5617a9f61b028005a4858fdac845db406aefb181",
      "url": "https://huggingface.co/BAAI/bge-m3/blob/5617a9f61b028005a4858fdac845db406aefb181/config.json"
    },
    {
      "id": "SRC-0424",
      "name": "sentence-transformers/all-MiniLM-L6-v2 public metadata",
      "category": "K09",
      "status": "pending",
      "scope": "1110a243fdf4706b3f48f1d95db1a4f5529b4d41",
      "url": "https://huggingface.co/api/models/sentence-transformers/all-MiniLM-L6-v2"
    },
    {
      "id": "SRC-0425",
      "name": "google-bert/bert-base-uncased public metadata",
      "category": "K09",
      "status": "pending",
      "scope": "86b5e0934494bd15c9632b12f734a8a67f723594",
      "url": "https://huggingface.co/api/models/google-bert/bert-base-uncased"
    },
    {
      "id": "SRC-0426",
      "name": "google-bert/bert-base-uncased pinned configuration",
      "category": "K09",
      "status": "pending",
      "scope": "86b5e0934494bd15c9632b12f734a8a67f723594",
      "url": "https://huggingface.co/google-bert/bert-base-uncased/blob/86b5e0934494bd15c9632b12f734a8a67f723594/config.json"
    },
    {
      "id": "SRC-0427",
      "name": "openai/clip-vit-base-patch32 public metadata",
      "category": "K09",
      "status": "pending",
      "scope": "3d74acf9a28c67741b2f4f2ea7635f0aaf6f0268",
      "url": "https://huggingface.co/api/models/openai/clip-vit-base-patch32"
    },
    {
      "id": "SRC-0428",
      "name": "google/flan-t5-base public metadata",
      "category": "K09",
      "status": "pending",
      "scope": "7bcac572ce56db69c1ea7c8af255c5d7c9672fc2",
      "url": "https://huggingface.co/api/models/google/flan-t5-base"
    },
    {
      "id": "SRC-0429",
      "name": "FacebookAI/roberta-base public metadata",
      "category": "K09",
      "status": "pending",
      "scope": "e2da8e2f811d1448a5b465c236feacd80ffbac7b",
      "url": "https://huggingface.co/api/models/FacebookAI/roberta-base"
    },
    {
      "id": "SRC-0430",
      "name": "Qwen3-4B rolling config",
      "category": "K09",
      "status": "pending",
      "scope": "main observed 2026-12-14; full revision unavailable",
      "url": "https://huggingface.co/Qwen/Qwen3-4B/blob/main/config.json"
    },
    {
      "id": "SRC-0431",
      "name": "Qwen3-14B rolling config",
      "category": "K09",
      "status": "pending",
      "scope": "main observed 2026-12-14; full revision unavailable",
      "url": "https://huggingface.co/Qwen/Qwen3-14B/blob/main/config.json"
    },
    {
      "id": "SRC-0432",
      "name": "Qwen2.5-1.5B-Instruct rolling config",
      "category": "K09",
      "status": "pending",
      "scope": "main observed 2026-12-14; full revision unavailable",
      "url": "https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/main/config.json"
    },
    {
      "id": "SRC-0433",
      "name": "GPT-2 public model metadata",
      "category": "K09",
      "status": "pending",
      "scope": "607a30d783dfa663caf39e06633721c8d4cfcd7e",
      "url": "https://huggingface.co/api/models/openai-community/gpt2"
    },
    {
      "id": "SRC-0434",
      "name": "Qwen3-4B pinned configuration",
      "category": "K09",
      "status": "pending",
      "scope": "9e1b55c76f4b5bf0d14d37da8010110060f512e0",
      "url": "https://huggingface.co/Qwen/Qwen3-4B/blob/9e1b55c76f4b5bf0d14d37da8010110060f512e0/config.json"
    },
    {
      "id": "SRC-0435",
      "name": "Qwen3-14B pinned configuration",
      "category": "K09",
      "status": "pending",
      "scope": "c321b93f1a796e6c92322019caa857d961b089eb",
      "url": "https://huggingface.co/Qwen/Qwen3-14B/blob/c321b93f1a796e6c92322019caa857d961b089eb/config.json"
    },
    {
      "id": "SRC-0436",
      "name": "Qwen2.5-1.5B-Instruct repository commit",
      "category": "K09",
      "status": "pending",
      "scope": "989aa7980e4cf806f80c7fef2b1adb7bc71aa306",
      "url": "https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/commit/989aa7980e4cf806f80c7fef2b1adb7bc71aa306"
    },
    {
      "id": "SRC-0437",
      "name": "Llama 4 Scout gated model file listing and displayed terms",
      "category": "K09",
      "status": "pending",
      "scope": "rolling observed 2026-12-14",
      "url": "https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct/tree/main"
    },
    {
      "id": "SRC-0438",
      "name": "NVIDIA GeForce historical 30 and 40 series comparison",
      "category": "K03",
      "status": "pending",
      "scope": "rolling observed 2026-12-14",
      "url": "https://www.nvidia.com/en-us/geforce/graphics-cards/compare/"
    },
    {
      "id": "SRC-0439",
      "name": "AMD EPYC 9005 processor lineup",
      "category": "K03",
      "status": "pending",
      "scope": "rolling observed 2026-12-14",
      "url": "https://www.amd.com/en/partner/articles/epyc-9005-series-processors.html"
    },
    {
      "id": "SRC-0440",
      "name": "facebook/wav2vec2-base-960h publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/facebook/wav2vec2-base-960h"
    },
    {
      "id": "SRC-0441",
      "name": "microsoft/speecht5_tts publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/microsoft/speecht5_tts"
    },
    {
      "id": "SRC-0442",
      "name": "facebook/detr-resnet-50 publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/facebook/detr-resnet-50"
    },
    {
      "id": "SRC-0443",
      "name": "facebook/sam-vit-base publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/facebook/sam-vit-base"
    },
    {
      "id": "SRC-0444",
      "name": "google/vit-base-patch16-224 publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/google/vit-base-patch16-224"
    },
    {
      "id": "SRC-0445",
      "name": "BAAI/bge-reranker-v2-m3 publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/BAAI/bge-reranker-v2-m3"
    },
    {
      "id": "SRC-0446",
      "name": "FacebookAI/xlm-roberta-base publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/FacebookAI/xlm-roberta-base"
    },
    {
      "id": "SRC-0447",
      "name": "openai/whisper-small publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/openai/whisper-small"
    },
    {
      "id": "SRC-0448",
      "name": "Helsinki-NLP/opus-mt-en-zh publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/Helsinki-NLP/opus-mt-en-zh"
    },
    {
      "id": "SRC-0449",
      "name": "facebook/nllb-200-distilled-600M publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/facebook/nllb-200-distilled-600M"
    },
    {
      "id": "SRC-0450",
      "name": "microsoft/trocr-base-printed publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/microsoft/trocr-base-printed"
    },
    {
      "id": "SRC-0451",
      "name": "microsoft/layoutlmv3-base publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/microsoft/layoutlmv3-base"
    },
    {
      "id": "SRC-0452",
      "name": "Salesforce/blip-image-captioning-base publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/Salesforce/blip-image-captioning-base"
    },
    {
      "id": "SRC-0453",
      "name": "facebook/dinov2-base publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/facebook/dinov2-base"
    },
    {
      "id": "SRC-0454",
      "name": "microsoft/resnet-50 publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/microsoft/resnet-50"
    },
    {
      "id": "SRC-0455",
      "name": "nvidia/segformer-b0-finetuned-ade-512-512 publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/nvidia/segformer-b0-finetuned-ade-512-512"
    },
    {
      "id": "SRC-0456",
      "name": "facebook/bart-large-cnn publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/facebook/bart-large-cnn"
    },
    {
      "id": "SRC-0457",
      "name": "distilbert/distilbert-base-uncased-finetuned-sst-2-english publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english"
    },
    {
      "id": "SRC-0458",
      "name": "amazon/chronos-t5-small publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/amazon/chronos-t5-small"
    },
    {
      "id": "SRC-0459",
      "name": "MIT/ast-finetuned-audioset-10-10-0.4593 publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593"
    },
    {
      "id": "SRC-0460",
      "name": "stabilityai/stable-diffusion-xl-base-1.0 publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0"
    },
    {
      "id": "SRC-0461",
      "name": "openai/clip-vit-large-patch14 publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/openai/clip-vit-large-patch14"
    },
    {
      "id": "SRC-0462",
      "name": "MCG-NJU/videomae-base-finetuned-kinetics publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/MCG-NJU/videomae-base-finetuned-kinetics"
    },
    {
      "id": "SRC-0463",
      "name": "naver-clova-ix/donut-base-finetuned-docvqa publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/naver-clova-ix/donut-base-finetuned-docvqa"
    },
    {
      "id": "SRC-0464",
      "name": "google/matcha-base publisher model card",
      "category": "K09",
      "status": "pending",
      "scope": "rolling model card observed 2026-12-14",
      "url": "https://huggingface.co/google/matcha-base"
    }
  ]
};
