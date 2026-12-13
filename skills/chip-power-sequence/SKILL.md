---
name: chip-power-sequence
description: "Validate rail ordering, inrush and reset timing. 审查多路电源、复位释放、浪涌及反灌约束。"
---

# Rail sequencing · 电源轨与上电时序

1. 为每路电源提取电压阈值、斜率、PGOOD 条件和延迟上下限。冷启动、棕断、重启、掉电分别画事件图，使用实际跨阈值时间。

2. 若事件 A 在 [a1,a2]，B 在 [b1,b2]，独立最坏间隔为 [b1−a2,b2−a1]。共享基准需核查相关性。按有效电容 C×dV/dt 算充电电流，再加动态负载和重叠支路。

3. 核对上拉电源、未供电 IO 和时钟锁定。输出测点、触发边沿、时序判据和待测项。100 µF 在 1 ms 内线性升至 1.8 V 需要 180 mA 充电电流。

## Example · 示例

审查 SoC 核心域与 IO 域上电顺序，找出 PGOOD 依赖环。

## Reference · 参考

[TI • Managing inrush current](https://www.ti.com/lit/an/slva670a/slva670a.pdf)
