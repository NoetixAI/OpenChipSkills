---
name: chip-analog
description: "Set up bias, stability, transient and corner measurements. 设计模拟 IC 的 SPICE 偏置、AC、瞬态和 PVT 验证。"
---

# Analog SPICE benches · 模拟电路仿真

[English](#english) · [中文](#中文)

## English

1. Check model source and section, pin order, body connections, supply, temperature and input common mode. Keep the design netlist intact and build a separate bench. In ngspice, m means milli and meg means million.

2. Check bias, swing and device regions at the operating point before DC, AC, transient and noise runs. Preserve bias and AC loading during loop injection. Document polarity and every unity crossing. Closed-loop bandwidth alone cannot establish phase margin.

3. Sweep process, voltage, temperature and load. Separate global variation from mismatch, retain failed runs and repeat settling measurements with smaller maximum steps. Deliver measurement definitions, commands and worst corners.

**Example request**

Measure bandwidth, loop phase margin and slew rate separately for a capacitively loaded op-amp.

## 中文

1. 核实模型来源、section、引脚次序、体端、电源温度和激励共模。保留设计网表，独立编写测试台。ngspice 的 m 表示毫，百万用 meg。

2. 先跑工作点核对偏置、摆幅与工作区，再做 DC、AC、瞬态和噪声分析。环路注入保持直流和交流负载，标注符号约定并检查全部单位增益交点。闭环带宽不能直接给出相位裕量。

3. 扫描工艺、电压、温度与负载。全局偏差和失配分列。保留不收敛样本，用不同最大步长复核建立时间。输出测量定义、命令和最差角。

**示例请求**

为容性负载运放分别测量带宽、环路相位裕量和压摆率。

## Reference · 参考

[ngspice](https://ngspice.sourceforge.io/docs.html)
