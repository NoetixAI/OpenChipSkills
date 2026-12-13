---
name: chip-select
description: "Compare drop-in alternatives against a board and software contract. 筛选候选料号，评估替代料的电气、封装与固件兼容性。"
---

# Part selection · 芯片选型与替代

[English](#english) · [中文](#中文)

## English

1. Separate mandatory constraints, adjustable requirements and preferences. For each ordering code mark pass, fail or unknown at the required operating point. Keep unresolved hard constraints visible. Date pricing and availability by source and quantity.

2. Check orientation, exposed pads, NC/DNC, boot straps, power-up multiplexing, sequencing, input thresholds and external parts pin by pin. Review device IDs, addresses, reset values, calibration and driver changes.

3. Classify each candidate as a board-compatible option, firmware change, board change, rejection or unresolved. List sample tests. For memory include erase geometry, endurance conditions and retention.

**Example request**

Compare two 3.3 V MCUs for board reuse and list pin and driver blockers.

## 中文

1. 先列硬约束、可调条件和偏好。每个完整料号按工况填通过、失败、未知。未知的硬约束不能靠加权评分抵消。价格与供期附渠道、数量和日期。

2. 逐脚核对视图方向、裸焊盘、NC/DNC、启动绑带、上电复用、电源顺序、IO 阈值及外围元件。软件侧检查器件 ID、地址、复位值、校准和驱动差异。

3. 输出原板候选、改固件、改板、否决或待查，并列样板验证项。对存储器追加擦写几何、寿命条件和保留时间。

**示例请求**

比较两颗 3.3 V MCU 是否能原板替换，按引脚和驱动列出阻塞项。

## Reference · 参考

[TI • Interpreting data sheets](https://www.ti.com/lit/an/szza036c/szza036c.pdf)
