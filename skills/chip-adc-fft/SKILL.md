---
name: chip-adc-fft
description: "Measure ADC spectral performance and check aliasing. 从 ADC 采样码或 FFT 复核动态指标。"
---

# ADC spectral measurements · ADC 频谱分析

[English](#english) · [中文](#中文)

## English

1. Check coding, effective bits, interleaving, clipping, missing samples and input level. Test whether fin×N/Fs is integral. If sampling is noncoherent, record the window, coherent gain, equivalent noise bandwidth and integration width.

2. Fold harmonic k to abs(((k×fin+Fs/2) mod Fs)−Fs/2). Change the tone or flag inseparable bins where masks overlap. Sum linear power and avoid doubling DC or Nyquist in a one-sided real spectrum.

3. Report noise with and without harmonics, excluded orders, and whether SFDR uses dBc or dBFS. For a full-scale sine, ENOB≈(SINAD−1.76)/6.02. State any correction for backoff. A 21 MHz tone sampled at 100 MHz has its third harmonic at 37 MHz.

**Example request**

Recalculate SINAD from ADC samples and list the fundamental and folded harmonic masks.

## 中文

1. 先查编码、有效位、通道交织、削顶、丢样和输入幅度。检查 fin×N/Fs 是否为整数。非相干时选窗并记录相干增益、等效噪声带宽和主瓣积分宽度。

2. 第 k 次谐波折叠为 abs(((k×fin+Fs/2) mod Fs)−Fs/2)。掩码重叠时换频或注明不可分。单边实谱勿重复加倍 DC 与奈奎斯特点。在线性功率域求和。

3. 分开计算去谐波噪声和含失真噪声，列排除阶次。SFDR 写明 dBc 或 dBFS。满幅正弦常用 ENOB≈(SINAD−1.76)/6.02，回退输入应注明修正。100 MHz 采样、21 MHz 输入的三次谐波在 37 MHz。

**示例请求**

复核一组 ADC 采样的 SINAD，列出基波和折叠谐波掩码。

## Reference · 参考

[ADI • Sampled data systems](https://www.analog.com/media/en/training-seminars/design-handbooks/data-conversion-handbook/chapter2.pdf)
