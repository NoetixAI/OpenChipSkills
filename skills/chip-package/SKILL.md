---
name: chip-package
description: "Map package pins and estimate junction temperature under stated conditions. 检查焊盘和引脚映射、结温及散热边界条件。"
---

# Packages and thermal limits · 封装与散热

[English](#english) · [中文](#中文)

## English

1. Check package suffix, drawing revision, top and bottom views, A1, missing balls, exposed pad connection and recommended footprint. Map each schematic pin through the package to the PCB.

2. Use power balance for internal dissipation. Estimate Tj≈Ta+P×θJA only for comparable boards and environments. With a measured top temperature and applicable ΨJT, use Tj≈Ttop+P×ΨJT. Check heat-flow boundary conditions for θJC.

3. Report margins and measurement plans by ambient, copper, airflow and load. Pulses require transient thermal impedance. If the board is unknown, derive the maximum allowable effective thermal resistance.

**Example request**

At 1.5 W dissipation and 55°C ambient, determine the allowed thermal resistance for the target junction temperature.

## 中文

1. 核对封装后缀、图纸版本、顶底视图、A1、跳号、裸焊盘电气连接和推荐焊盘。建立原理图到封装再到 PCB 的逐脚对应。

2. 从功率平衡求芯片内部耗散。只有板和环境接近时才用 Tj≈Ta+P×θJA 初筛。实测封装顶温且 ΨJT 适用时可用 Tj≈Ttop+P×ΨJT。θJC 需要匹配规定的热流边界。

3. 按环境、铜层、气流和负载分场景，给出余量及测温验证步骤。脉冲场景需瞬态热阻抗。缺板级数据时反推允许热阻上限。

**示例请求**

按 1.5 W 和 55°C 环境温度反推目标结温所允许的有效热阻。

## Reference · 参考

[TI • Thermal metrics](https://www.ti.com/lit/an/spra953c/spra953c.pdf)
