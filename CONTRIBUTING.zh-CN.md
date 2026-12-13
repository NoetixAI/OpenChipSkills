# 贡献指南

[English](CONTRIBUTING.md) · [中文首页](README.zh-CN.md)

欢迎用中文或英文提交 Issue 和 PR。建议从一个工程问题出发，提供能复现问题的最小合成样例。

## 推荐外部技能

请提供公开仓库、固定提交、准确的 `SKILL.md` 路径、技术方向、中英文任务名、依赖和已知许可信息。请勿粘贴第三方指令正文，也不要提交凭据、私有设计、受限 PDK、生产日志或个人路径。

修改索引时，更新 `registry/sources.json` 与 `registry/skills.json`，计算原始文件字节的 SHA-256。按分类、技能名、仓库排序。变更某个来源的提交时，复核该来源下全部路径和哈希。分类时只读取文档，不执行上游代码。

## 贡献项目技能

新建 `skills/chip-name/SKILL.md`，名称与目录一致，写明用途、适用条件和权威参考资料。分别在 English 和中文章节给出三个操作步骤和示例，更新 `registry/local.json` 的中英文名称和请求。可执行工具应配套合成数据及正反测试，并交代硬件依赖与局限。

## 提交前检查

```sh
python3 tools/catalog.py build
python3 tools/catalog.py check
python3 tests/test_tools.py
```

修改 RTL 后运行 `sh tests/rtl.sh`。变更外部来源时，把 `OWNER/REPO` 换成目标仓库，运行 `python3 tools/catalog.py verify --repo OWNER/REPO`。说明哪些检查已完成、哪些仍待验证。发布前复查文件差异及提交署名中的个人信息。
