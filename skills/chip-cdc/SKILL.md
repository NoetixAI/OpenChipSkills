---
name: chip-cdc
description: "Audit crossings under unequal clocks, independent resets and stopped clocks. 审查 CDC、RDC、多位握手和异步 FIFO。"
---

# Clock and reset crossings · 跨时钟与复位域

[English](#english) · [中文](#中文)

## English

1. Map clocks and resets by operating mode. Trace source registers, first synchronizer stages, receiving logic and independent reset ordering. Check glitches, first-stage fan-out, asynchronous reset release and stopped clocks.

2. Separate stable levels from short events. A slow domain can miss successive toggles. For related bits, check handshake stability or asynchronous FIFO operation, Gray pointer skew, wraparound and recovery after one-sided reset.

3. Compare long-term arrival and service rates. Size storage for peak backlog and feedback latency. An unstoppable source and indefinitely stopped receiver cannot be lossless with finite storage. Record risks and checks per crossing. Digital simulation cannot establish metastability MTBF.

**Example request**

Find the conditions for lossless events from a 200 MHz source to a 50 MHz domain that may stop.

## 中文

1. 分工作模式画时钟和复位关系。列出源寄存器、首级同步器、目的域消费逻辑和独立复位顺序。检查毛刺、首级扇出、异步复位释放与停钟。

2. 单比特稳定电平与短事件分开处理。toggle 连续翻转可能被慢域漏采。多位数据考虑握手稳定窗口或异步 FIFO，核对 Gray 指针、跨位偏斜、回卷和单边复位恢复。

3. 比较长期到达率与服务率，按最大积压和反馈延迟求深度。源不可阻塞且目的无限停钟时有限 FIFO 无法保证无损。列每条路径风险和验证方式，数字仿真不证明亚稳态 MTBF。

**示例请求**

分析 200 MHz 事件送往可能停钟的 50 MHz 域，列出无损传输的必要条件。

## Reference · 参考

[UG906](https://docs.amd.com/r/en-US/ug906-vivado-design-analysis/Report-Clock-Domain-Crossings)
