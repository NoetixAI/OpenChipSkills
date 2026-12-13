---
name: chip-formal
description: "Separate environmental assumptions, assertions and cover targets. 为 SVA 或 SymbiYosys 建立属性、可达性和反例检查。"
---

# Formal properties · 形式验证与断言

[English](#english) · [中文](#中文)

## English

1. Define the DUT boundary. Apply assumptions to the environment and assertions to design obligations. When the transmitter is the DUT, never assume it holds valid during a stall. Define initial state, clocks and reset cancellation.

2. Check that valid and all payload fields remain stable after a stalled cycle. Cover reset exit, stalls and recovery. Guard $past against missing history and resets. State fairness assumptions for liveness.

3. Record engine, mode, depth, parameters and result. Distinguish bounded searches, unbounded proofs, cover hits, unknowns and timeouts. Check induction failures for unreachable starting states before strengthening invariants.

**Example request**

Prove that payloads hold under backpressure and show a reachable stall and recovery trace.

## 中文

1. 明确 DUT 边界。assume 只约束环境，assert 检查设计义务。若发送端是 DUT，不得假设其阻塞保持已经成立。写明初态、时钟和复位中止语义。

2. 检查阻塞拍后 valid 及载荷稳定，包括 sideband。用 cover 证明复位退出、阻塞和恢复前件可达。使用 $past 时保护无历史和跨复位情况。活性性质写清公平性条件。

3. 输出引擎、模式、深度、参数和状态。区分深度内无反例、无界证明、覆盖命中、未知与超时。归纳失败先查不可达起点，再考虑加强不变量。

**示例请求**

证明阻塞时载荷稳定，并给出真实可达的阻塞恢复轨迹。

## Reference · 参考

[SBY](https://yosyshq.readthedocs.io/projects/sby/en/latest/quickstart.html)
