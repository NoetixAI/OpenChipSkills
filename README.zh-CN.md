# OpenChipSkills · 芯片工程技能库

[English](README.md) · [浏览完整目录](docs/catalog.md) · [下载 CSV](docs/catalog.csv) · [贡献指南](CONTRIBUTING.zh-CN.md)

这里收录了 **28 个项目自编技能**和来自 **27 个公开仓库的 392 份外部技能文档索引**。所有项目技能均有中英文步骤与示例，全部外部条目均有双语任务名。可以按工程问题找流程、核对上游版本，或在本地运行小型测试。外部条目提供固定版本链接，未打包第三方技能正文。

## 从工程问题开始

| 任务 | 建议路径 |
| --- | --- |
| 原板换料 | [手册核查](skills/chip-datasheet/SKILL.md) → [替代料](skills/chip-select/SKILL.md) → [接口裕量](skills/chip-interface/SKILL.md) → [驱动验证](skills/chip-firmware/SKILL.md) |
| 数字 IP 开发 | [微架构](skills/chip-microarch/SKILL.md) → [RTL](skills/chip-rtl/SKILL.md) → [功能验证](skills/chip-dv/SKILL.md) → [形式验证](skills/chip-formal/SKILL.md) |
| 模拟前端 | [SPICE](skills/chip-analog/SKILL.md) → [时钟抖动](skills/chip-clock-jitter/SKILL.md) → [ADC 频谱](skills/chip-adc-fft/SKILL.md) |
| 后端实现 | [综合与布局布线](skills/chip-implementation/SKILL.md) → [静态时序](skills/chip-sta/SKILL.md) → [物理验证](skills/chip-layout/SKILL.md) |
| 芯片量产 | [良率分母](skills/chip-yield/SKILL.md) → [站点偏差](skills/chip-ate/SKILL.md) → [工序漂移](skills/chip-spc/SKILL.md) |
| AI 芯片 | [DDR 带宽](skills/chip-ddr-budget/SKILL.md) → [算力与访存上界](skills/chip-roofline/SKILL.md) → [量化精度](skills/chip-quant-debug/SKILL.md) |

## 目录覆盖

| 技术方向 | 上游文档数 | 项目示例 |
| --- | ---: | --- |
| GPU 与 NPU | 75 | [量化误差](skills/chip-quant-debug/SKILL.md) |
| FPGA 与 HLS | 68 | [启动间隔](skills/chip-hls-ii/SKILL.md) |
| MCU 与固件 | 67 | [外设驱动](skills/chip-firmware/SKILL.md) |
| 模拟与射频 | 52 | [ADC 频谱](skills/chip-adc-fft/SKILL.md) |
| 后端与制造 | 36 | [工艺统计](skills/chip-spc/SKILL.md) |
| 验证与测试 | 36 | [跨域检查](skills/chip-cdc/SKILL.md) |
| 选型与板级 | 30 | [电源时序](skills/chip-power-sequence/SKILL.md) |
| 数字与架构 | 28 | [微架构](skills/chip-microarch/SKILL.md) |

## 下载和检索

下载后可直接用浏览器打开 `docs/index.html` 离线检索。使用右上角的 **English / 中文** 按钮切换语言，搜索词和筛选条件会保留。两种语言下均可输入中文或英文。在线阅读可打开 [Markdown 总目录](docs/catalog.md)。命令行工具仅依赖 Python 3.10+ 标准库。

```sh
git clone https://github.com/NoetixAI/OpenChipSkills.git
cd OpenChipSkills
python3 tools/catalog.py search 良率
python3 tools/catalog.py search HLS II
python3 tools/catalog.py search --repo Ascend/agent-skills
```

将仓库根目录作为工作目录，给你的编程助手发送下面的例子。也可以选择所需的技能目录复制到支持该格式的助手中，保留其中的脚本和样例。

> 读取 skills/chip-yield/SKILL.md，用附带的合成数据计算 W01 晶圆的首测与末测通过率，解释为什么分母是 4。

样例中，W01 的 5 条记录对应 4 颗器件，首测通过 2 颗，末测通过 3 颗。一次复测让通过率从 50% 变为 75%。末测结果仍须按实际产品的放行规则解读。

## 验证范围

- **外部索引**按文件计数。同类任务可有多种实现。记录固定版本、路径、哈希和可查的根目录许可文件，未执行外部技能或确认每个条目都可独立安装。
- **项目技能**包含 4 个 Python 工具、1 个 RTL 自检示例和 23 个指导型技能。脚本与仿真测试针对配套示例，未测量大模型在工程任务上的准确率。
- **执行检查**依次运行 `python3 tools/catalog.py check`、`python3 tests/test_tools.py` 和 `sh tests/rtl.sh`。最后一项需要 Verilator 5、C++ 工具链和 Make。负对照会故意引发一次阻塞覆盖错误，脚本会检查错误类型。

[收录方法](docs/method.zh-CN.md) · [维护计划](ROADMAP.zh-CN.md) · [MIT 许可](LICENSE)

项目原创部分采用 MIT 许可。使用第三方内容前请另行确认各自的授权、目录依赖与工具条件。请勿在公开 Issue 或 PR 里提交未获授权的设计、PDK、固件、凭据、原始日志或个人资料。
