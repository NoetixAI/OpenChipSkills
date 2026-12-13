# OpenChipSkills

**Find a chip engineering workflow, inspect its source, and try a small reproducible example.**

[中文指南](README.zh-CN.md) · [Browse the catalog](docs/catalog.md) · [CSV](docs/catalog.csv) · [Contribute](CONTRIBUTING.md)

OpenChipSkills brings together **28 project skills** and **392 links to versioned skill documents from 27 public repositories**. Both the catalog and project guides offer English and Chinese task names. Every project guide includes step-by-step instructions and a sample request in both languages. All 28 are readable as plain Markdown.

| Start with a question | Project skill | Evidence you can inspect |
| --- | --- | --- |
| Can a stalled pipeline lose a word? | [Ready/valid RTL](skills/chip-rtl/SKILL.md) | A ten-cycle simulation and a deliberately broken design |
| Why did the yield figure change after retest? | [Wafer yield](skills/chip-yield/SKILL.md) | Synthetic die records with separate first and last results |
| Do two register fields overlap? | [CSR map](skills/chip-registers/SKILL.md) | Field masks and explicit validation errors |
| Is there any passive pull-up that meets both limits? | [I²C](skills/chip-interface/SKILL.md) | An interval that accounts for resistor tolerance |
| Is the kernel limited by transfer or arithmetic in this model? | [Roofline](skills/chip-roofline/SKILL.md) | A time lower bound with explicit units |

## Explore in a minute

Clone or download the repository. Open [docs/index.html](docs/index.html) in a browser **from the downloaded copy** for local search. Choose **中文** or **English** to change languages without losing filters. Search accepts either language. The [Markdown catalog](docs/catalog.md) works directly on GitHub. The CLI needs Python 3.10+ and the standard library.

```sh
git clone https://github.com/NoetixAI/OpenChipSkills.git
cd OpenChipSkills
python3 tools/catalog.py search HLS II
python3 tools/catalog.py search --category verification
python3 skills/chip-yield/scripts/yield_report.py skills/chip-yield/assets/tests.csv
```

For wafer W01, five test records represent four devices. Two passed on the first attempt and three passed on their last attempt. Dividing by five would make a retest look like an extra device.

To use a project skill with an agent, open the checkout as the working directory and try this request.

> Read `skills/chip-rtl/SKILL.md`. Trace the held word through the two stalled cycles in the example. Explain which check detects an overwrite, then run `sh tests/rtl.sh` if Verilator is available.

You can also copy an individual `skills/chip-*` folder into your agent's skill directory. Keep its assets and scripts together. Agent support and installed toolchains vary.

## Coverage

| Area | Upstream documents | Project examples |
| --- | ---: | --- |
| GPU and NPU | 75 | [Quantization](skills/chip-quant-debug/SKILL.md), [Roofline](skills/chip-roofline/SKILL.md) |
| FPGA and HLS | 68 | [Initiation interval](skills/chip-hls-ii/SKILL.md) |
| Embedded systems | 67 | [Peripheral bring-up](skills/chip-firmware/SKILL.md) |
| Analog and RF | 52 | [ADC spectrum](skills/chip-adc-fft/SKILL.md), [Phase noise](skills/chip-clock-jitter/SKILL.md) |
| Physical design and manufacturing | 36 | [Timing](skills/chip-sta/SKILL.md), [Process control](skills/chip-spc/SKILL.md) |
| Verification and test | 36 | [CDC](skills/chip-cdc/SKILL.md), [RISC-V traces](skills/chip-riscv-trace/SKILL.md) |
| Components and boards | 30 | [Part selection](skills/chip-select/SKILL.md), [Sequencing](skills/chip-power-sequence/SKILL.md) |
| Digital design and architecture | 28 | [Microarchitecture](skills/chip-microarch/SKILL.md), [DDR](skills/chip-ddr-budget/SKILL.md) |

## Reproduce the checks

```sh
python3 tools/catalog.py check
python3 tests/test_tools.py
sh tests/rtl.sh
```

The first two commands run offline. The RTL test also runs offline with **Verilator 5**, a C++ toolchain and Make installed. It first checks the good design, then introduces a stall overwrite in a temporary copy and requires a specific failure. The final negative-control message confirms that the expected failure was caught.

Four Python helpers have 23 example and error cases. One RTL design has a simulation check. The remaining 23 project skills are guides. These tests do not measure agent success rates, validate foundry signoff, or establish equivalence to silicon.

## Provenance and reuse

Each external entry has a repository, path, fixed Git commit and SHA-256 of the raw document. We checked document identity and metadata without executing upstream code. A document may depend on other files, commercial software or hardware. Similar workflows can appear in more than one repository.

[Source records](registry/sources.json) · [Indexing method](docs/method.md) · [Roadmap](ROADMAP.md)

The [MIT license](LICENSE) covers this project's original contributions. Linked material remains subject to the respective upstream terms. Check the relevant files and permissions before reuse. No vendor affiliation or endorsement is implied.
