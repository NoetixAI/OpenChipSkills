---
name: chip-dft
description: "Review scan connectivity and distinguish ATPG fault classes. 核对扫描链、ATPG 与 MBIST 的覆盖率和测试时间。"
---

# Scan and ATPG · 可测性与扫描链

[English](#english) · [中文](#中文)

## English

1. List clocks, gating, reset, isolation, enables and power budgets for functional, shift, capture and MBIST modes. Verify chain endpoints, lengths, active edges, crossings and lockup elements.

2. Check shift hold timing and capture pulses. Trace X sources, black boxes and masking. Account for longest chain, channels and overlapping load/unload in time estimates. Check post-insertion equivalence and shift simulation.

3. Break down detected, possibly detected, untestable, aborted and excluded faults per model with denominators and weights. List MBIST algorithms, fault models and repair retests by instance. Distinguish structural checks from ATPG results.

**Example request**

Reconcile scan coverage denominators and explain why passing chain tests can coexist with undetected faults.

## 中文

1. 分别列功能、shift、capture、MBIST 的时钟来源、门控、复位、隔离、测试使能和功耗预算。逐链核对起止、长度、时钟边沿、跨域和 lockup。

2. 检查移位保持时间和捕获脉冲，追踪 X 来源、黑盒和压缩屏蔽。估算移位时间需考虑最长链、通道及装载卸载重叠。插入后检查功能等价与移位仿真。

3. 按故障模型分别统计检测、可能检测、不可测、放弃和排除数，保留分母与权重。MBIST 按实例列算法、故障模型和修复复测。结构检查不能替代 ATPG。

**示例请求**

核对两份扫描报告的覆盖率分母，解释链路通过但未检故障仍高的原因。

## Reference · 参考

[OpenROAD DFT](https://openroad.readthedocs.io/en/latest/main/openroad/dft/README.html)
