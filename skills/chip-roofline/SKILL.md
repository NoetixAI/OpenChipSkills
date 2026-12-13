---
name: chip-roofline
description: "Estimate compute and transfer bounds at a specified memory level. 分析 GPU、NPU 算子算术强度和理论时间下界。"
---

# Roofline estimates · 算力与带宽上界

[English](#english) · [中文](#中文)

## English

1. Fix precision, sparsity, MAC convention, batch and memory level. Distinguish file size, minimum traffic and measured bytes. For GEMM with 2MNK operations, count each multiply-add as two operations.

2. Use OP/B for arithmetic intensity and peak throughput divided by bandwidth for the ridge point. With perfect overlap, the larger of compute and transfer time bounds latency from below. Check units, cache level, synchronization and precision if measurements beat it.

3. Separate prefill and decode with KV traffic and communication. Record warm-up, synchronization, accuracy, P50/P99 and timing boundaries. Test the suspected limit by changing reuse or fusion in isolation.

**Example request**

Estimate latency for 60 GOP and 0.5 GB on a 120 TOPS, 600 GB/s device.

## 中文

1. 统一精度、稀疏条件、MAC 计数、批量和存储层级。将权重文件大小、理论最低流量和实际计数器字节数分开。GEMM 采用 2MNK 时写明一次乘加算两次运算。

2. 以 OP/B 表示算术强度。拐点为峰值算力除以带宽。完全重叠模型的时延下界取计算与传输时间的较大值。实测突破估算时复查缓存层次、单位、异步同步和精度。

3. 推理区分 prefill 与 decode，纳入 KV 与通信流量。记录热身、同步、误差、P50/P99 和计时边界。通过改变复用或融合的单变量实验验证瓶颈。

**示例请求**

用 120 TOPS、600 GB/s、60 GOP 和 0.5 GB 估算单算子时延下界。

## Run locally · 本地运行

Use decimal GB/s, GB, TOPS and GOP. The result is in milliseconds. Run from this skill directory.

输入单位按十进制 GB/s、GB、TOPS 和 GOP。输出时间单位为 ms。在此技能目录执行以下命令。

```sh
python3 scripts/roofline.py --tops 120 --gbps 600 --gops 60 --gb 0.5
```

## Reference · 参考

[GPU performance background](https://docs.nvidia.com/deeplearning/performance/dl-performance-gpu-background/index.html)
