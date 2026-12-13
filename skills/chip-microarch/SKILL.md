---
name: chip-microarch
description: "Size datapaths and buffers from a workload contract. 把 SoC 或加速器负载拆成吞吐、位宽和缓存约束。"
---

# Microarchitecture budgets · 微架构预算

[English](#english) · [中文](#中文)

## English

1. Fix transaction shape, precision, burst bounds, ordering, throughput and latency. Map control and data boundaries with bits per beat, clocks, queues and acceptance rules.

2. Trace first result, steady state, backpressure and recovery. With initial latency L and initiation interval II, N unstalled results take L+(N−1)×II cycles. Size storage from peak cumulative arrivals minus service, including in-flight data and feedback. Sustained overload has no finite solution.

3. Derive fixed-point accumulation bounds from input extremes and specify truncation policy. Compare two organizations on port count, conflicts, arbitration and measurable requirements.

**Example request**

Derive accumulator width, read ports and sustainable throughput for a vector dot product.

## 中文

1. 固定事务形状、精度、突发上界、结果顺序、吞吐和延迟。画数据通路与控制边界，列每拍位数、时钟、队列和接受条件。

2. 用周期表演算首笔、稳态、反压及恢复。首笔延迟 L、启动间隔 II 时，N 笔无停顿耗时为 L+(N−1)×II。由累计到达减服务的峰值估算缓存，包含在途和反馈延迟。持续超载没有有限解。

3. 按输入极值计算定点乘加上下界并规定截断策略。输出两种资源组织的端口需求、冲突、仲裁和各项可验证指标。

**示例请求**

为向量点积模块推导累加器位宽、读端口数量和持续吞吐。

## Reference · 参考

[RISC-V ISA](https://docs.riscv.org/reference/isa/unpriv/unpriv-index.html)
