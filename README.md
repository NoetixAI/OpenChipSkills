# OpenChipSkills

[简体中文](README.zh-CN.md) · [Catalog](docs/catalog.md) · [CSV](docs/catalog.csv) · [Contributing](CONTRIBUTING.md)

The [skills](skills) directory contains 28 hardware engineering skills for coding agents. Each folder has a `SKILL.md` in English and Chinese. Four include Python tools, and the ready/valid example includes a SystemVerilog testbench.

The [catalog](docs/catalog.md) also indexes 392 skill files from 27 other repositories. Each link points to a specific commit. We checked the file hashes but haven't run the third-party skills.

## Using a skill

Open the repository in your coding agent and point it to the relevant file. This example uses [chip-rtl](skills/chip-rtl/SKILL.md) and its [testbench](skills/chip-rtl/assets/tb.sv).

> Read `skills/chip-rtl/SKILL.md` and trace cycles 2–5 of `skills/chip-rtl/assets/tb.sv`. Why does the output stay at 11 for two cycles while the input is 22? On which edge does the register accept 22?

To install a single skill, copy its entire folder into your agent's skills directory. Keep `scripts/` and `assets/` alongside `SKILL.md` when present.

## Skills by topic

| Area | Included here | External files |
| --- | --- | ---: |
| Digital design | [Microarchitecture](skills/chip-microarch/SKILL.md), [RTL](skills/chip-rtl/SKILL.md), [CSR maps](skills/chip-registers/SKILL.md), [DDR bandwidth](skills/chip-ddr-budget/SKILL.md) | 28 |
| Verification and test | [Functional verification](skills/chip-dv/SKILL.md), [Formal properties](skills/chip-formal/SKILL.md), [CDC and RDC](skills/chip-cdc/SKILL.md), [RISC-V traces](skills/chip-riscv-trace/SKILL.md), [DFT](skills/chip-dft/SKILL.md), [ATE](skills/chip-ate/SKILL.md) | 36 |
| Physical design and manufacturing | [Synthesis and layout](skills/chip-implementation/SKILL.md), [STA](skills/chip-sta/SKILL.md), [UPF](skills/chip-upf/SKILL.md), [DRC and LVS](skills/chip-layout/SKILL.md), [Process control](skills/chip-spc/SKILL.md), [Yield](skills/chip-yield/SKILL.md) | 36 |
| Analog and RF | [SPICE](skills/chip-analog/SKILL.md), [ADC spectra](skills/chip-adc-fft/SKILL.md), [Clock jitter](skills/chip-clock-jitter/SKILL.md) | 52 |
| FPGA and HLS | [HLS initiation interval](skills/chip-hls-ii/SKILL.md) | 68 |
| GPU and NPU | [Roofline](skills/chip-roofline/SKILL.md), [Quantization errors](skills/chip-quant-debug/SKILL.md) | 75 |
| Embedded systems | [Peripheral bring-up](skills/chip-firmware/SKILL.md) | 67 |
| Board design | [Datasheets](skills/chip-datasheet/SKILL.md), [Part selection](skills/chip-select/SKILL.md), [I/O levels and timing](skills/chip-interface/SKILL.md), [Power sequencing](skills/chip-power-sequence/SKILL.md), [Packages and thermals](skills/chip-package/SKILL.md) | 30 |

## Local search

Open `docs/index.html` in a browser after cloning the repository. The search accepts English and Chinese terms in either language mode. The command-line version uses the Python 3.10+ standard library.

```sh
git clone https://github.com/NoetixAI/OpenChipSkills.git
cd OpenChipSkills
python3 tools/catalog.py search HLS II
python3 tools/catalog.py search --category verification
```

## Wafer retest example

```sh
python3 skills/chip-yield/scripts/yield_report.py skills/chip-yield/assets/tests.csv
```

In the [sample data](skills/chip-yield/assets/tests.csv), wafer W01 has five test records for four dies. Die X0Y1 failed once and passed on retest. That gives a first-pass yield of 2/4 (50%) and a last-attempt pass rate of 3/4 (75%).

## Tests

```sh
python3 tools/catalog.py check
python3 tests/test_tools.py
sh tests/rtl.sh
```

The Python commands check the generated catalog and run 23 cases across the four tools. The RTL test requires Verilator 5, Make and a C++ compiler. It runs the ten-cycle testbench twice. On the second run, the script introduces a bug in a temporary copy of the RTL. The test passes only if the checker catches the overwrite and reports `slot mismatch`.

## License

The [MIT license](LICENSE) covers original work in this repository. External skills retain their upstream licenses. See the [source revisions](docs/catalog.md#sources) and [indexing method](docs/method.md).

[Roadmap](ROADMAP.md) · [Report an issue](https://github.com/NoetixAI/OpenChipSkills/issues)
