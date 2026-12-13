---
name: chip-hls-ii
description: "Separate scheduling constraints from downstream backpressure. 诊断 Vitis HLS 流水线启动间隔与 DATAFLOW 堵塞。"
---

# HLS initiation interval · HLS 启动间隔

1. 固定顶层、循环层级、展开率、时钟和器件。分清请求 II、调度 II、协同仿真实际间隔和布线后频率。按每轮迭代列 RAM bank 和运算资源逐拍需求。

2. 同质端口下 II 下界为每轮需求除以每拍容量后上取整。每轮四读且单 bank 每拍两读时至少为 2。对每个依赖环按延迟除以迭代距离上取整。先证明索引互斥再处理伪依赖。

3. 核对令牌数、阻塞顺序、FIFO 峰值和环形等待。用多次调用与可变背压验证，分别试验分区、复用和展开。报告有效吞吐及代价。

## Example · 示例

排查 II 从目标 1 增大到 4 的原因，区分访存冲突与真依赖。

## Reference · 参考

[AMD • DATAFLOW](https://docs.amd.com/r/en-US/ug1399-vitis-hls/Dataflow)
