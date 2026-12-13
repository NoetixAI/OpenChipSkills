---
name: chip-implementation
description: "Find the first stage where a design diverges from a baseline. 追踪 ASIC 或 FPGA 的综合、布局布线和 PPA 回退。"
---

# ASIC and FPGA implementation · 综合与物理实现

[English](#english) · [中文](#中文)

## English

1. Record tool versions, top, macros, IP, constraints, seeds and input revisions. Separate baseline and trial directories. Inspect unresolved blocks, latches, multiple drivers and RAM or DSP inference after synthesis.

2. For ASICs, compare Liberty, LEF, macros, power, placement, CTS, routing and extraction stage by stage. For FPGAs, fix device, package, speed grade, banks and clocks. Find the first congestion or timing divergence.

3. Compare area definitions, frequency and activity coverage at matching stages and corners. Use absolute differences for zero baselines. Deliver reproduction commands and separate functional, timing and hardware evidence.

**Example request**

Compare PPA across two OpenROAD runs and locate the first stage of the area regression.

## 中文

1. 记录工具、顶层、宏、IP、约束、种子和输入版本，基线与实验分目录。综合后检查黑盒、锁存器、多驱动和 RAM/DSP 推断。

2. ASIC 逐阶段核对 Liberty、LEF、宏、供电网、放置、CTS、布线和提取。FPGA 固定型号、封装、速度等级、bank 和时钟资源。定位拥塞或时序首次恶化的检查点。

3. 同阶段同角比较面积口径、频率与活动文件覆盖。基线为零时报告绝对差值。输出首个回退证据和复跑入口，功能、时序及上板结果分列。

**示例请求**

对比两次 OpenROAD 运行的 PPA，定位面积回退首次出现的阶段。

## Reference · 参考

[OpenROAD Flow Scripts](https://openroad-flow-scripts.readthedocs.io/en/latest/tutorials/FlowTutorial.html)
