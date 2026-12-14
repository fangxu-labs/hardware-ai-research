# RES-0041 虚拟化、设备直通与算子编译优化

M3 候审。知识点 K07-05、K07-06。本篇为原创工程解释、计算情景及验收练习；来源仅核验公开入口及有关摘录，不声称全文独立审核，不引用未测性能。

## 隔离边界
KVM向用户态VMM提供内核虚拟化接口，虚拟机的vCPU、guest内存、设备模型由相关层协作。容器共享宿主内核；虚拟机通常运行独立guest内核，二者不能仅按性能比较安全性。IOMMU进行设备DMA地址映射与访问隔离，VFIO使用设备及其隔离边界将受控访问提供给用户态。IOMMU group反映不能安全独立拆分的设备集合；不能通过关闭IOMMU或人为弱化隔离来追求直通。SR-IOV、整卡直通和厂商vGPU的可分配性与许可各异，迁移及复位须验证。

## 编译器与算子图
图优化包括常量折叠、布局变换、算子融合、精度传播及目标内核选择。TensorRT文档列出特定版本的融合模式；不是任意相邻算子都可融合。假设N个FP32元素做A→B→C两个逐元素阶段，每阶段读写各N元素，则未融合理想外部流量16N字节；若中间值完全片上保留，融合后理想8N字节。N=10^7时为160MB与80MB。实际缓存、对齐、寄存器压力、数值语义及编译器实现决定是否实现节省。融合不必然提升速度。

## 验收
版本化记录guest/host架构、内核、虚拟化支持、设备隔离组、驱动及业务QoS；编译优化记录图、精度、输入形状、内核版本、质量差异和请求级耗时。练习：假设某段原占60%耗时，优化2倍，Amdahl整体约1.43倍。不能只报告单算子2倍。

## 原始资料入口

- SRC-0352：[LLVM Language Reference Manual](https://llvm.org/docs/LangRef.html)（rolling; observed 2026-12-10）
- SRC-0362：[Linux KVM API](https://docs.kernel.org/6.12/virt/kvm/api.html)（6.12）
- SRC-0363：[Linux VFIO](https://docs.kernel.org/6.12/driver-api/vfio.html)（6.12）
- SRC-0364：[TensorRT Layer Fusion Catalog](https://docs.nvidia.com/deeplearning/tensorrt/11.5.0/performance/fusion-catalog.html)（11.5.0）

## 算子深度练习

[分块Attention与在线Softmax](attention-blocking.md)提供论文固定版本、完整推导、参考代码及数值等价验证；只验证算法，不声称CPU教学程序等于GPU优化内核。
