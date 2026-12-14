# OpenChipSkills

[English](README.md) · [技能目录](docs/catalog.md) · [CSV 清单](docs/catalog.csv) · [贡献指南](CONTRIBUTING.zh-CN.md)

[skills](skills) 目录下有 28 个芯片工程技能，编程助手可以直接读取各自的中英文说明文件 `SKILL.md`。其中 4 个技能附带 Python 工具，RTL 示例附带 SystemVerilog 测试平台。

[完整目录](docs/catalog.md) 还收录了 27 个外部仓库的 392 份技能文档。链接指向具体的 Git 提交。外部文档已核对文件哈希，未运行其中的技能。

## 使用方法

在编程助手里打开仓库，指定要读取的文件。下面的例子用到了 [chip-rtl](skills/chip-rtl/SKILL.md) 和配套的[测试平台](skills/chip-rtl/assets/tb.sv)。

> 读一下 `skills/chip-rtl/SKILL.md`，再看 `skills/chip-rtl/assets/tb.sv` 的第 2 到第 5 拍。输入变成 22 后，为什么接下来两拍的输出还是 11？寄存器在哪个时钟沿接收了 22？

单独安装时，把需要的 `chip-*` 目录整个复制到编程助手的技能目录里。如果有 `scripts/` 或 `assets/`，保留它们和 `SKILL.md` 的相对位置。

## 技能目录

| 方向 | 仓库内的技能 | 外部文档数 |
| --- | --- | ---: |
| 数字设计 | [微架构](skills/chip-microarch/SKILL.md)、[RTL](skills/chip-rtl/SKILL.md)、[寄存器映射](skills/chip-registers/SKILL.md)、[DDR 带宽](skills/chip-ddr-budget/SKILL.md) | 28 |
| 验证与测试 | [功能验证](skills/chip-dv/SKILL.md)、[形式验证](skills/chip-formal/SKILL.md)、[跨时钟与复位域](skills/chip-cdc/SKILL.md)、[RISC-V 轨迹差分](skills/chip-riscv-trace/SKILL.md)、[可测性设计](skills/chip-dft/SKILL.md)、[量产测试](skills/chip-ate/SKILL.md) | 36 |
| 后端与制造 | [综合与布局布线](skills/chip-implementation/SKILL.md)、[静态时序](skills/chip-sta/SKILL.md)、[UPF 低功耗验证](skills/chip-upf/SKILL.md)、[DRC 与 LVS](skills/chip-layout/SKILL.md)、[工艺统计](skills/chip-spc/SKILL.md)、[良率](skills/chip-yield/SKILL.md) | 36 |
| 模拟与射频 | [SPICE 仿真](skills/chip-analog/SKILL.md)、[ADC 频谱](skills/chip-adc-fft/SKILL.md)、[时钟抖动](skills/chip-clock-jitter/SKILL.md) | 52 |
| FPGA 与 HLS | [HLS 启动间隔](skills/chip-hls-ii/SKILL.md) | 68 |
| GPU 与 NPU | [Roofline 分析](skills/chip-roofline/SKILL.md)、[量化误差排查](skills/chip-quant-debug/SKILL.md) | 75 |
| 嵌入式 | [外设驱动与上板调试](skills/chip-firmware/SKILL.md) | 67 |
| 板级设计 | [数据手册与勘误](skills/chip-datasheet/SKILL.md)、[选型与替代料](skills/chip-select/SKILL.md)、[接口电平与时序](skills/chip-interface/SKILL.md)、[上电时序](skills/chip-power-sequence/SKILL.md)、[封装与散热](skills/chip-package/SKILL.md) | 30 |

## 本地检索

下载仓库后，用浏览器打开 `docs/index.html`，可以用中文或英文搜索。命令行检索只需要 Python 3.10 或更高版本。

```sh
git clone https://github.com/NoetixAI/OpenChipSkills.git
cd OpenChipSkills
python3 tools/catalog.py search 良率
python3 tools/catalog.py search --category verification
```

## 晶圆复测示例

```sh
python3 skills/chip-yield/scripts/yield_report.py skills/chip-yield/assets/tests.csv
```

[样例数据](skills/chip-yield/assets/tests.csv)里，晶圆 W01 有 4 颗裸片、5 条测试记录。多出来的一条是 X0Y1 的复测记录。这颗裸片首测失败，复测通过，所以首测通过率为 2/4（50%），按每颗裸片最后一次结果统计则为 3/4（75%）。

## 测试

```sh
python3 tools/catalog.py check
python3 tests/test_tools.py
sh tests/rtl.sh
```

前两条命令分别检查目录文件和 4 个 Python 工具的 23 组用例。RTL 仿真需要 Verilator 5、Make 和 C++ 编译器。脚本用同一组 10 拍激励跑两次仿真。第二次修改 RTL 的临时副本，让寄存器在下游阻塞时仍能写入。测试平台必须捕获数据被覆盖的错误并报出 `slot mismatch`，整组测试才算通过。

## 许可

仓库内的原创内容采用 [MIT 许可](LICENSE)。外部技能按各自仓库的许可使用，详见[来源及版本](docs/catalog.md#sources)和[收录方法](docs/method.zh-CN.md)。

[维护计划](ROADMAP.zh-CN.md) · [反馈问题](https://github.com/NoetixAI/OpenChipSkills/issues)
