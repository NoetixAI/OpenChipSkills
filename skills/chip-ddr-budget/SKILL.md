---
name: chip-ddr-budget
description: "Budget shared memory bandwidth and burst deadlines. 计算 DDR、LPDDR、HBM 的理论带宽、有效载荷及争用。"
---

# DDR and HBM bandwidth · 存储带宽预算

1. 标注每引脚 MT/s、通道、子通道、有效数据宽度和共享总线。十进制峰值 GB/s 等于各独立通道 MT/s×数据位数÷8000 的和。数据率已计双沿，不再翻倍。

2. 逐主设备计算每帧读写、缓存复用、对齐填充、写回与帧率。共享双向数据线合并读写。分清计数器统计的是总线字节还是有效载荷，避免重复扣减效率。

3. 核查刷新、行切换、bank 冲突和最忙时窗。双通道 3200 MT/s×64 位的峰值为 51.2 GB/s。假设效率 70% 则为 35.84 GB/s，仍需验证 DMA 服务期限。

## Example · 示例

对照读写混合基准评估两个 DMA 通道是否会错过一帧的期限。

## Reference · 参考

[DDR efficiency](https://docs.amd.com/r/en-US/ug585-zynq-7000-SoC-TRM/DDR-Efficiency)
