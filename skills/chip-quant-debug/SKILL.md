---
name: chip-quant-debug
description: "Isolate accuracy loss across quantization and backend lowering. 定位 INT8 量化后精度回退和设备端融合误差。"
---

# Quantization diagnostics · 量化精度排查

1. 冻结输入字节、形状、预处理、模型与后端版本。保留浮点基线、Q/DQ 图和设备结果，使用同一输入逐段比较。将校准集与验收集分离。

2. 记录类型、范围、比例因子、零点、轴与舍入。检查转置后通道轴、偏置和累加位宽。按等价边界对齐融合前后张量，比较饱和比例、误差分位数及均方误差，零范数禁用余弦指标。

3. 从首个显著放大点逐块回退高精度，固定其他层。设备独有误差优先检查动态形状和融合。输出精度、内存、延迟和吞吐的共同变化。

## Example · 示例

定位 ONNX INT8 误差放大的第一层，区分校准、后端与预处理。

## Reference · 参考

[TensorRT accuracy](https://docs.nvidia.com/deeplearning/tensorrt/latest/inference-library/accuracy-considerations.html)
