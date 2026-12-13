---
name: chip-layout
description: "Audit physical verification evidence against the exact layout revision. 核对 PDK、GDS、DRC、LVS、PEX 和签核交付。"
---

# Physical verification · 版图物理验证

1. 固定工艺选项、金属栈、PDK、规则版本、顶层和版图摘要。核对层映射、单位、宏视图与提取模型。DRC 按规则、层级、坐标和重复实例聚类。

2. 检查错误截断、跳过区域、密度和天线。LVS 从端口、电源别名和开短路开始，再看器件类型、尺寸与并串归并。记录黑盒、豁免依据及适用版本。

3. 核实寄生提取来自最终填充版图及正确 RC 角。列 ECO 后失效报告、回标覆盖、未运行项和复查动作。开源预检不能替代晶圆厂要求的签核。

## Example · 示例

核查某次 ECO 后 DRC、LVS 和 PEX 哪些证据仍然有效。

## Reference · 参考

[KLayout LVS](https://www.klayout.de/doc/manual/lvs.html)
