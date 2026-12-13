---
name: chip-upf
description: "Check power intent and recovery sequences across domains. 审查 UPF 电源域、隔离、保持及唤醒顺序。"
---

# UPF power intent · 低功耗验证

1. 固定 UPF 版本、层次作用域、电源集合、开关策略及低功耗库。逐跨域路径列源宿电压、控制信号和控制逻辑的供电。

2. 枚举合法上下电组合，检查隔离方向、钳位值、部署位置和电平转换。按协议解释钳位，低有效请求钳低可能造成假事务。由 IP 规范推导保存、隔离、掉电、唤醒和解除隔离的偏序。

3. 区分保持与非保持寄存器的恢复期望，覆盖关断途中唤醒、重复关断与 X 传播。交付状态矩阵并分开报告静态、电源感知仿真和映射后结果。

## Example · 示例

检查可关断计算域到常开控制域的隔离值和恢复时序。

## Reference · 参考

[Accellera UPF](https://www.accellera.org/resources/videos/upf-tutorial-2014)
