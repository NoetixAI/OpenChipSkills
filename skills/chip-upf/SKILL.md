---
name: chip-upf
description: "Check power intent and recovery sequences across domains. 审查 UPF 电源域、隔离、保持及唤醒顺序。"
---

# UPF power intent · 低功耗验证

[English](#english) · [中文](#中文)

## English

1. Record UPF revision, hierarchical scope, supply sets, switch strategies and low-power libraries. List voltages, control signals and their supplies for each crossing.

2. Enumerate legal power combinations. Check isolation direction, clamp value, placement and level shifting. Interpret clamps in protocol context. Clamping an active-low request low can create a spurious transaction. Derive save, isolation, shutdown, wake and release ordering from the IP contract.

3. Specify recovery expectations for retained and nonretained registers. Cover interrupted shutdown, repeated shutdown and X propagation. Deliver the state matrix with separate static, power-aware simulation and mapped results.

**Example request**

Check isolation values and recovery timing between a switchable compute domain and an always-on controller.

## 中文

1. 固定 UPF 版本、层次作用域、电源集合、开关策略及低功耗库。逐跨域路径列源宿电压、控制信号和控制逻辑的供电。

2. 枚举合法上下电组合，检查隔离方向、钳位值、部署位置和电平转换。按协议解释钳位，低有效请求钳低可能造成假事务。由 IP 规范推导保存、隔离、掉电、唤醒和解除隔离的偏序。

3. 区分保持与非保持寄存器的恢复期望，覆盖关断途中唤醒、重复关断与 X 传播。交付状态矩阵并分开报告静态、电源感知仿真和映射后结果。

**示例请求**

检查可关断计算域到常开控制域的隔离值和恢复时序。

## Reference · 参考

[Accellera UPF](https://www.accellera.org/resources/videos/upf-tutorial-2014)
