---
name: chip-firmware
description: "Debug the first observable peripheral transaction. 从原理图和芯片手册建立 MCU 驱动与最小上板验证。"
---

# Peripheral bring-up · 外设驱动与上板

[English](#english) · [中文](#中文)

## English

1. Identify board and silicon revisions, SDK, power, clocks, reset, pin multiplexing and interrupt polarity. Use a side-effect-free ID read as the first success criterion and specify mask and stabilization delay.

2. For I²C check seven-bit addressing, shift responsibility and repeated START. For SPI check polarity, phase, CS, dummy cycles and bit order. For UART verify clock error, frame format and levels.

3. Distinguish busy, NACK, timeout, checksum failure and wrong ID. Bound retries to replay-safe operations. Assert transaction order and errors on a mock bus, then compare captured bytes after building. Label any untested hardware steps.

**Example request**

Implement a sensor ID read and show expected I²C transactions and error paths.

## 中文

1. 锁定板号、SDK、供电、时钟、复位、引脚复用和中断极性。优先选无副作用的 ID 读取作为首笔成功条件，明确掩码和稳定等待时间。

2. I²C 核实七位地址与线上的读写位、移位责任和 repeated START。SPI 确认时钟极性、相位、CS、dummy 与位序。UART 核对波特误差、帧格式和电平。

3. 区分忙、NACK、超时、校验失败与 ID 不符。只对可重放操作有限重试。模拟总线断言顺序和错误返回，编译后逐字节对照抓取波形。无板时标注未实测。

**示例请求**

为传感器实现只读 ID 检查，列出预期 I²C 序列与失败分支。

## Reference · 参考

[Zephyr I²C](https://docs.zephyrproject.org/latest/hardware/peripherals/i2c.html)
