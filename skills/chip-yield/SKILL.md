---
name: chip-yield
description: "Reconcile first and last test outcomes without double-counting retests. 按唯一器件统计 CP、FT 首测与复测变化。"
---

# Wafer and final test yield · 晶圆及成品良率

1. 固定产品、程序版和测试阶段。CP 用 lot、wafer 与坐标识别器件，FT 用可追溯序号。先隔离中止、接触异常、无效测试，列排除数。缺测试清单时无法识别整颗漏测。

2. 按唯一入测器件统计首过、末过、首败末过、首过末败与复测数。跨组先合并分子分母。末测通过仍需检查实际放行规则。不同阶段无法逐颗关联时保持分开。

3. 按失效 bin、site、时间和统一方向的晶圆坐标检查聚集。先查换版、探针和样本结构，再提出可区分工艺原因的对照实验。

## Example · 示例

计算每片首测与末测通过率，说明重复记录会怎样影响分母。

[示例表](assets/tests.csv) 中 stage、lot、wafer、unit 共同标识一颗器件的单阶段记录。每次只处理同一产品和程序版本。attempt 从 1 连续计数，result 仅接受 PASS 或 FAIL。 在此技能目录执行以下命令。

```sh
python3 scripts/yield_report.py assets/tests.csv
```

## Reference · 参考

[NIST • Proportion charts](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc332.htm)
