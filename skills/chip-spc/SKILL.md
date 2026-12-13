---
name: chip-spc
description: "Assess process stability and separate metrology from process drift. 分析晶圆量测漂移、合理子组和过程能力。"
---

# Process control · 工艺统计与量测

[English](#english) · [中文](#中文)

## English

1. Join lot, wafer, site, chamber, recipe, tool, metrology system and time while retaining sequence and retests. Do not count correlated sites on one wafer as independent wafers.

2. Plot within-wafer and between-wafer variation. Choose a subgroup mean and range chart, individuals and moving range chart, or p chart for defective fractions. Establish a stable baseline and mark maintenance, material and product changes. Check confounding.

3. For a stable process with a suitable distribution, use Cp=(USL−LSL)/(6σ) and Cpk=min(USL−mean,mean−LSL)/(3σ) for two-sided limits. Specify the within-group σ estimator. Separate control limits from specifications and propose discriminating retests.

**Example request**

Investigate film thickness drift across chambers and determine whether product mix confounds the comparison.

## 中文

1. 按批、片、位置、腔室、配方、机台、量测系统和时间连接记录。保留原始顺序与复测。片内相关点不能直接当独立晶圆。

2. 先画片内和片间分布，再按合理子组选择均值极差图、单值移动极差图或不合格比例 p 图。使用已知稳定区间建基线，标注保养、换料与产品切换。检查混杂。

3. 在稳定且分布模型适用时，双侧 Cp=(USL−LSL)/(6σ)，Cpk=min(USL−均值,均值−LSL)/(3σ)。标出组内 σ 的估法。区分规格与控制界限，列验证假设所需的复测。

**示例请求**

分析多腔室膜厚漂移，判断产品混批是否使腔室效应无法识别。

## Reference · 参考

[NIST • Process capability](https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm)
