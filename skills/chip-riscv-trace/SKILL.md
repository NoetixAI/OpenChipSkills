---
name: chip-riscv-trace
description: "Compare per-hart architectural events against an ISA model. 对齐 RISC-V 核的退休记录与参考模拟器。"
---

# RISC-V trace comparison · RISC-V 轨迹差分

1. 固定 XLEN、扩展版本、特权级、复位 PC、镜像摘要和中断时间线。区分取指、提交和压缩分支流。只有能重建的字段才进入比较。

2. 按 hart 与提交序号统一多发顺序、冲刷和异常计数。比较 PC、指令长度、写回、CSR、内存字节使能和异常目标。考虑压缩指令、x0、非对齐策略和 MMIO。

3. 记录非确定性掩码及原因。回看最后一致的事件和首个分歧操作数。循环中不能按下一个相同 PC 重对齐。多核共享访问另查内存模型。

## Example · 示例

定位 RV32IMC 差分日志中第一次状态分歧，区分异常插入和压缩指令步长。

## Reference · 参考

[RISC-V ISA](https://docs.riscv.org/reference/isa/unpriv/unpriv-index.html)
