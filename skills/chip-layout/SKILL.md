---
name: chip-layout
description: "Audit physical verification evidence against the exact layout revision. 核对 PDK、GDS、DRC、LVS、PEX 和签核交付。"
---

# Physical verification · 版图物理验证

[English](#english) · [中文](#中文)

## English

1. Fix process options, metal stack, PDK, rule deck, top and layout digest. Verify layer mapping, units, macro views and extraction models. Group DRC results by rule, hierarchy, location and repeated instance.

2. Check truncation, excluded regions, density and antenna rules. Start LVS with pins, supply aliases, opens and shorts before device types, dimensions and merging. Record black boxes and waiver scope by revision.

3. Confirm extraction from the final filled layout at the correct RC corner. Identify stale reports after an ECO, annotation coverage, missing steps and rechecks. Separate open-source prechecks from foundry signoff.

**Example request**

Determine which DRC, LVS and PEX results remain valid after an ECO.

## 中文

1. 固定工艺选项、金属栈、PDK、规则版本、顶层和版图摘要。核对层映射、单位、宏视图与提取模型。DRC 按规则、层级、坐标和重复实例聚类。

2. 检查错误截断、跳过区域、密度和天线。LVS 从端口、电源别名和开短路开始，再看器件类型、尺寸与并串归并。记录黑盒、豁免依据及适用版本。

3. 核实寄生提取来自最终填充版图及正确 RC 角。列 ECO 后失效报告、回标覆盖、未运行项和复查动作。开源预检不能替代晶圆厂要求的签核。

**示例请求**

核查某次 ECO 后 DRC、LVS 和 PEX 哪些证据仍然有效。

## Reference · 参考

[KLayout LVS](https://www.klayout.de/doc/manual/lvs.html)
