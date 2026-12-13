---
name: chip-clock-jitter
description: "Integrate phase noise and budget jitter-limited SNR. 换算单边带相噪与 RMS 抖动，估算 ADC 信噪比上限。"
---

# Phase noise and jitter · 相噪与抖动

1. 分清载波频率 fc 与模拟输入频率 fin，记录积分边界、采样点间插值、单位和离散杂散。缺失频段的外推单列。

2. 小相噪近似下，单边带 L(f) 以 dBc/Hz 表示时，积分 2∫10^(L(f)/10)df 后开根号除以 2πfc。已积分杂散和双边谱需另行处理。折算到同一观测点后，仅独立项可均方根合并。

3. 单音小误差下 SNRj≈−20log10(2πfinσt)。100 MHz、1 ps 对应 64.04 dB。欠采样时使用原始模拟频率。报告主导频段、假设和余量，勿用 RMS 直接替代峰峰值。

## Example · 示例

区分源抖动与孔径抖动，核查是否重复计入同一噪声源。

## Reference · 参考

[ADI • MT-008](https://www.analog.com/media/en/training-seminars/tutorials/mt-008.pdf)
