---
name: chip-sta
description: "Reconstruct timing checks before recommending closure changes. 审查 SDC、XDC、时序例外与 setup/hold 负裕量。"
---

# Timing constraints · 静态时序分析

[English](#english) · [中文](#中文)

## English

1. Fix implementation stage, mode, library and RC corners, units and constraint revision. Check endpoints without clocks, unconstrained I/O, empty selections, generated clocks and overridden exceptions.

2. Setup slack is required minus arrival time. Hold reverses the subtraction. Avoid double-counting clock corrections. Derive setup and hold capture edges separately for multicycle paths and justify each exception functionally.

3. Report WNS, TNS, violating endpoint counts and representative paths per scenario. Separate logic, routing and clock causes. Change one factor and rerun both checks. Lower frequency rarely fixes same-edge hold.

**Example request**

Analyze the worst hold path, validate clock relationships and compare setup slack after the fix.

## 中文

1. 先固定实现阶段、模式、库角、RC 角、单位和约束版本。检查无时钟端点、未约束 IO、空集合、生成时钟和被覆盖例外。

2. setup 裕量为要求减到达时间，hold 方向相反。用已含时钟修正的报告避免重复扣减。对多周期路径分别推演 setup 与 hold 捕获沿。例外必须有功能依据。

3. 按场景报告 WNS、TNS、违例端点与代表路径，区分逻辑、走线和时钟原因。一次改变一个因素并复跑两侧检查。降频通常不能修复同沿 hold。

**示例请求**

分析最差 hold 路径，先排查时钟关系，再比较修复后 setup 的变化。

## Reference · 参考

[OpenSTA](https://github.com/The-OpenROAD-Project/OpenSTA)
