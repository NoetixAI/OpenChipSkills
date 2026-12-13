---
name: chip-select
description: "Compare drop-in alternatives against a board and software contract. 筛选候选料号，评估替代料的电气、封装与固件兼容性。"
---

# Part selection · 芯片选型与替代

1. 先列硬约束、可调条件和偏好。每个完整料号按工况填通过、失败、未知。未知的硬约束不能靠加权评分抵消。价格与供期附渠道、数量和日期。

2. 逐脚核对视图方向、裸焊盘、NC/DNC、启动绑带、上电复用、电源顺序、IO 阈值及外围元件。软件侧检查器件 ID、地址、复位值、校准和驱动差异。

3. 输出原板候选、改固件、改板、否决或待查，并列样板验证项。对存储器追加擦写几何、寿命条件和保留时间。

## Example · 示例

比较两颗 3.3 V MCU 是否能原板替换，按引脚和驱动列出阻塞项。

## Reference · 参考

[TI • Interpreting data sheets](https://www.ti.com/lit/an/szza036c/szza036c.pdf)
