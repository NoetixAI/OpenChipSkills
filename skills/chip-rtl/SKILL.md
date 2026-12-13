---
name: chip-rtl
description: "Implement synthesizable handshake logic and exercise stalls. 编写或评审可综合 Verilog、SystemVerilog 弹性流水与握手逻辑。"
---

# Ready/valid RTL · RTL 实现与审查

[English](#english) · [中文](#中文)

## English

1. Build a transition table from sampling edges, reset, latency, throughput and empty/full boundaries. A transfer occurs when valid and ready are both high at the sampling edge. During a stall the sender holds valid, payload and all sidebands.

2. Assign combinational outputs completely and give registers a single writer. Check sign extension, parameter-one widths, non-power-of-two wraparound and combinational ready loops. Define priority for reset and simultaneous transfers.

3. The example uses a single elastic stage with active-low synchronous reset. Ignore transfers on reset edges. Data in an empty slot is irrelevant. Ready propagates combinationally. Report lint, simulation and mapped timing results separately.

**Example request**

Build a single pipeline stage and test sustained stalls, same-cycle replacement and reset with data in flight.

## 中文

1. 从端口采样边沿、复位、延迟、吞吐和空满边界写出状态转移表。采样沿 valid 与 ready 同时为真才接受事务，阻塞时发送端保持 valid、载荷和全部 sideband。

2. 组合块给完整赋值，寄存器保持单写者。检查 signed 扩位、参数为 1 的计数宽度、非二次幂回卷和 ready 组合反馈。明确复位与同拍出入的优先级。

3. 参考单级弹性缓冲器示例。同步低有效复位沿忽略传输，空槽数据无意义，ready 有组合路径。分别报告 lint、功能仿真和映射后时序，不能从单一仿真推导签核。

**示例请求**

写一个单级流水寄存器，验证持续阻塞、同拍替换和在途复位。

## Run locally · 本地运行

The [module](assets/elastic.sv) and [testbench](assets/tb.sv) require Verilator 5, Make and a C++ toolchain. A successful simulation prints PASS. Run from this skill directory.

[模块](assets/elastic.sv) 与 [测试台](assets/tb.sv) 需 Verilator 5、Make 和 C++ 工具链。成功时打印 PASS。在此技能目录执行以下命令。

```sh
out=$(mktemp -d) || exit 1
verilator --binary --timing --top-module tb --Mdir "$out" assets/elastic.sv assets/tb.sv && "$out/Vtb"
```

## Reference · 参考

[Verilator](https://www.veripool.org/guide/latest/exe_verilator.html)
