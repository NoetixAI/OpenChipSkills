---
name: chip-dv
description: "Build independent scoreboards and isolate the first mismatch. 创建 UVM、cocotb 和 SystemVerilog 自检环境，分析回归失败。"
---

# Functional verification · 数字功能验证

[English](#english) · [中文](#中文)

## English

1. Map specifications to stimuli, independent checks and coverage points. Record parameters, defines, simulator and seed. Capture handshakes at the agreed sampling edge before updated ready signals obscure them.

2. Model transactions independently using a queue or IDs. Define bypass and simultaneous transfers, clear pending expectations on reset and drain before exiting with a timeout. Use cocotb ReadOnly to inspect settled values.

3. Exercise boundaries and stalls before randomized regressions. Inject a known fault to test the checker. Report the first mismatch, expected and actual transactions, replay command and coverage gaps.

**Example request**

Build a self-checking FIFO test for simultaneous transfers at full capacity, empty reads, wraparound and reset.

## 中文

1. 逐条将规格映射到激励、判据和覆盖点。记录顶层参数、编译宏、仿真器和 seed。握手在约定采样沿记录，不能用寄存器更新后的 ready 倒推。

2. 使用独立的队列或事务 ID 参考模型。确认旁路和同拍读写顺序。复位处理未完成事务。结束前排空队列并设超时。cocotb 读更新后稳定值时注意 ReadOnly 相位。

3. 定向覆盖边界与停顿，再运行随机回归。注入一个已知错误验证检查器。报告首个错误拍、实际和预期事务、重放命令及未覆盖规格。

**示例请求**

为同步 FIFO 编写自检，覆盖满时同拍出入、空读、回卷和复位。

## Reference · 参考

[cocotb timing model](https://docs.cocotb.org/en/stable/timing_model.html)
