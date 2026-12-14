# RES-0031 容器资源隔离与模型服务故障诊断

M3 候审。原始入口 SRC-0344 Linux cgroup v2、SRC-0003 OSTEP。案例为假设，不执行任何主机命令。

## 从隔离到可调度资源
命名空间隔离资源视图，cgroup 管理和统计资源；两者不能互相替代。容器不是独立物理机。CPU配额、内存上限、磁盘及设备访问由具体运行时和主机配置决定。cgroup v2 的 cpu.max 以配额和周期表达 CPU 时间；memory.max 为硬限制，不是可用 GPU 显存的上限；memory.events 能区分限制、OOM 等事件。memory.high 是回收和节流机制，不等于硬上限。设备内存需要对应驱动和服务侧独立观测。

## 计算与判断
假设 cpu.max 为 200000 100000（微秒），长时间 CPU 时间额度相当于2个逻辑CPU；不表示绑定两核，也不保证实时性。宿主8核、服务可用配额2核，调度并发8并不能将配额提高到8核。假设容器 memory.max=32 GiB，匿名页18 GiB、可计费页缓存8 GiB、其他计费资源4 GiB，名义剩余2 GiB；实际回收、共享页、内核与临时分配决定能否成功。若把运行时 GPU 内存直接从 cgroup host memory 账中扣除，可能重复或遗漏。

## 可运维诊断
先读取（仅示意）/proc/self/cgroup、对应 cgroup 的 cpu.stat、memory.current、memory.events；对照引擎分配日志、请求队列、主机压力和设备资源。CPU throttled 增长且请求等待增加提示配额问题，但并不单独证明因果；更改前冻结版本、负载及基线。若宿主尚有空闲内存但 cgroup OOM，优先确认容器限额和峰值分配，不扩大权限或盲目放宽限制。

## 验收练习
1. 50000/100000 的 CPU 配额约0.5 CPU。2. 32 GiB限额、当前30 GiB，能否保证2 GiB额外申请？不能，需计瞬时资源、回收与其他任务。3. 说明 cgroup 限额与 GPU 显存容量的区别。

来源：[Linux cgroup v2](https://docs.kernel.org/admin-guide/cgroup-v2.html)；其他运行时具体实现须单独核对。