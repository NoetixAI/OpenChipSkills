---
name: chip-datasheet
description: "Verify guaranteed limits for a specific device revision and operating point. 核对芯片手册、硅版本勘误及跨工况参数保证。"
---

# Datasheets and errata · 数据手册与勘误

[English](#english) · [中文](#中文)

## English

1. Identify the ordering code, package, silicon revision and document revision. Check model applicability and errata before interpreting operating conditions and footnotes. Verify signs and unit prefixes against the original table after OCR.

2. Record symbol, unit, min/typ/max, conditions, page and table row. Absolute maximum ratings are stress limits. Separate graph readings and typical figures from guarantees.

3. Give a conclusion for the requested operating point with any conflicting evidence. A typical value at 25°C leaves the worst case at 85°C unknown. Identify the document or measurement needed.

**Example request**

Which ADC accuracy limits are guaranteed at 3.3 V and 85°C? Flag gaps in the datasheet.

## 中文

1. 锁定完整订货号、封装、硅版本和文档修订号。先查适用型号和勘误，再读工作条件、电气表和脚注。OCR 提取值须回看负号、跨行条件及 µ/m 单位。

2. 按参数列出符号、单位、min/typ/max、测试条件、页码和表行。绝对最大额定值只界定应力边界。曲线估读、典型值和有保证的限值分列。

3. 交付工况结论及冲突证据。只给 25°C 典型值时，85°C 最坏值标为未知，并列出能解决不确定性的测量或文件。

**示例请求**

核对 ADC 在 3.3 V、85°C 下有哪些精度保证，标出手册未覆盖项。

## Reference · 参考

[TI • Interpreting data sheets](https://www.ti.com/lit/an/szza036c/szza036c.pdf)
