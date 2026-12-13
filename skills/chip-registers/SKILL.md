---
name: chip-registers
description: "Audit register fields, reset values and access semantics. 检查 CSR 位域、地址、复位值和寄存器读写副作用。"
---

# CSR field checks · 寄存器地图

[English](#english) · [中文](#中文)

## English

1. Identify the source of truth, bus width, endianness, offset units and array stride. Record access modes, hardware writes, reset domains and partial writes per field. Distinguish intentional aliases from overlaps.

2. Check right-aligned field values before shifting. Report the defined-bit mask and combined reset value for those bits. Leave uncovered bits unknown. Compare offsets, masks and reset semantics across RTL, headers and RAL.

3. Exercise W1C, read-clear and concurrent hardware set cases. Pure W1C fields usually take the mask of bits to clear. Preserve mixed RW fields per specification. Avoid blind read-modify-write operations on registers with side effects.

**Example request**

Find the collision between two fields at bit 8 and identify alias rules that need confirmation.

## 中文

1. 确认权威描述源、总线位宽、端序、偏移单位和数组步长。逐字段记录读写权限、硬件写入、复位域及部分写语义。先区分别名和真正的重叠。

2. 右对齐的字段值先检查位宽再左移。输出已定义位掩码和这些位的组合复位值，未覆盖位保持未知。比较 RTL、头文件和 RAL 的偏移、掩码和复位语义。

3. 对 W1C、读清零和硬件同时置位分别写访问序列。纯 W1C 通常写待清位掩码，混合 RW 需按规范保留。避免对副作用寄存器盲目读改写。

**示例请求**

检查两个在 bit 8 重叠的字段，定位冲突并列出需核实的别名规则。

## Run locally · 本地运行

In the [example CSV](assets/fields.csv), offset is a naturally aligned byte address and reset is a field value. Hexadecimal inputs use 0x. This helper handles flat maps without aliases or unknown values. Run from this skill directory.

[示例表](assets/fields.csv) 的 offset 为自然对齐的字节偏移，reset 为字段值，支持 0x 前缀。仅适合平面寄存器，不处理别名和未知态。在此技能目录执行以下命令。

```sh
python3 scripts/fields.py assets/fields.csv --width 32
```

## Reference · 参考

[OpenTitan reggen](https://opentitan.org/book/util/reggen/index.html)
