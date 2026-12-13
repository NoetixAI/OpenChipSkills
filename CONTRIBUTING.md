# Contributing

[中文](CONTRIBUTING.zh-CN.md)

Start with an engineering question and the smallest synthetic example that shows why it matters. Issues and pull requests in English or Chinese are welcome.

## Suggest an upstream entry

Include the public repository, a fixed commit, exact SKILL.md path, proposed category, English and bilingual task labelss and dependencies. Link to license information where available. Never paste upstream instructions or submit credentials, private design artifacts, proprietary PDKs, real production logs or personal paths.

For a registry change, update `registry/sources.json` and `registry/skills.json`. Record SHA-256 of raw bytes. Keep entries sorted by category, name and repository. When changing a commit, review every path and hash in that source. Do not run upstream code to classify it.

## Propose a project skill

Use a new `skills/chip-name/SKILL.md` with matching name, a focused description, three steps and an example in each language, and an authoritative reference. Update `registry/local.json`. Add positive and negative tests for executable helpers. Use synthetic inputs. Explain any hardware dependencies and limits.

## Before opening a pull request

```sh
python3 tools/catalog.py build
python3 tools/catalog.py check
python3 tests/test_tools.py
```

Run `sh tests/rtl.sh` for RTL changes. For source updates also run `python3 tools/catalog.py verify --repo OWNER/REPO` with the relevant repository name. State what ran and what remains untested. Review the diff and commit identity for private information before publishing.

欢迎用中文提出纠错、补充公开来源或贡献可复现的合成用例。请注明来源、版本、实际验证范围与授权条件，提交前清除个人信息和私有工程数据。
