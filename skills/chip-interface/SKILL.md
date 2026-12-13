---
name: chip-interface
description: "Check digital margins and a passive I²C pull-up window. 核对数字 IO 裕量和开漏 I²C 上拉窗口。"
---

# I²C and logic levels · 电平与接口时序

[English](#english) · [中文](#中文)

## English

1. Identify push-pull, open-drain and high-impedance states and supply domains in both directions. Check VOH(min)−VIH(min), VIL(max)−VOL(max) and back-powering. Use the weakest guaranteed sink current at the specified VOL.

2. For passive RC rise from 30% to 70%, actual resistance must lie between (Vmax−VOL)/IOL and tr/(ln(7/3)×C). With fractional tolerance t, divide the lower bound by 1−t and the upper by 1+t. Combine parallel pull-ups and split buffered segments.

3. If the bounds cross, report no feasible resistor and reconsider capacitance, speed or buffering. Check leakage, clock stretching and probe loading. Active accelerators need a different model.

**Example request**

Estimate the pull-up range for 3.3 V, VOL 0.4 V, 3 mA, 200 pF, 300 ns and ±1% tolerance.

## 中文

1. 按方向标明推挽、开漏、高阻和供电域。检查 VOH(min)−VIH(min)、VIL(max)−VOL(max) 以及掉电反灌。用最弱器件在规定 VOL 下的保证灌电流。

2. 对 30% 到 70% 阈值的无源 RC 网络，实际阻值下限为 (Vmax−VOL)/IOL，上限为 tr/(ln(7/3)×C)。电阻公差为 t 时，标称下限除以 1−t，上限除以 1+t。并联上拉先合并，带缓冲器分段处理。

3. 若下限超过上限，报告空区间并复核电容、速率或缓冲方案。另查漏电、时钟拉伸和探头负载。有源加速器不能直接套用 RC 模型。

**示例请求**

评估 3.3 V、VOL 0.4 V、3 mA、200 pF、300 ns、±1% 的上拉窗口。

## Run locally · 本地运行

Supply maximum pull-up voltage, guaranteed VOL and corresponding sink current, maximum capacitance, allowed rise time and resistor tolerance in percent. Results are in ohms. Run from this skill directory.

传入最大上拉电压、保证低电平及对应灌电流、最大电容、允许上升时间和电阻公差百分数。输出单位为 Ω。在此技能目录执行以下命令。

```sh
python3 scripts/pullup.py --vmax 3.3 --vol 0.4 --iol-ma 3 --cap-pf 200 --rise-ns 300 --tol-pct 1
```

## Reference · 参考

[TI • I²C bus pull-up calculation](https://www.ti.com/lit/an/slva689/slva689.pdf)
