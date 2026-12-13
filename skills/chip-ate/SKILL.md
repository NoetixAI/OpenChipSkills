---
name: chip-ate
description: "Design controlled retests to isolate tester, contact and device effects. 定位 ATE 站点偏差、异常 bin 和复测失效。"
---

# Production test triage · 量产测试定位

[English](#english) · [中文](#中文)

## English

1. Map each test to its specification, stimulus, wait time, measurement range, limits, software and hardware bins, guard band and uncertainty. Separate first failures, all failures and tests skipped after a failure.

2. Stratify by site, lot, temperature, program, probe card and calibration. Compare raw values, execution counts and unique devices. Swap known-good and failing samples across sites with other variables fixed.

3. Record retest order and stress history. Reserve untouched failing samples. Deliver a matrix of possible outcomes and the next experiment. Review production limit and disposition changes separately.

**Example request**

Design a cross-site retest for an anomalous leakage measurement at final test.

## 中文

1. 建立测试项与规格、激励、等待、量程、限值、软硬 bin 的映射。保留保护带和量测不确定度的定义。区分首失、全量失效与 stop-on-fail 造成的未测项。

2. 按 site、lot、温度、程序、探针卡和校准状态分层，比较原始值、执行数与唯一器件数。用已知良品和问题样品交叉换站，固定其他变量。

3. 记录复测顺序和受力历史，保留未重复应力的样品。输出判别矩阵与下一次试验，生产限值和放行变化单独评审。

**示例请求**

为某个 FT 站点漏电异常设计交叉换站实验。

## Reference · 参考

[TI • Interpreting data sheets](https://www.ti.com/lit/an/szza036c/szza036c.pdf)
