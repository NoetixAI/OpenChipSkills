# Indexing and evidence

The initial snapshot was curated on 2026-12-14. It covers eight engineering areas, from digital and analog design to test, board integration and accelerator software. It is a selection, not a census.

1. Identify public repositories with engineering-specific agent instructions. Select regular files named `SKILL.md` and exclude unrelated automation, generic administration, templates and setup-only entries.
2. Pin each repository in [sources.json](../registry/sources.json). For this reconstruction, 25 of 27 repositories were resolved from the earlier revision identifiers. OpenADA and vibe-ic were pinned again because earlier revisions were unavailable. Counts matching an earlier catalog do not imply byte-for-byte equality.
3. Read the raw file at the pinned commit as data. For the initial import, compare the Git blob ID with the repository tree and parse the frontmatter with a safe YAML loader. Require a name and a description. Store SHA-256 of the original bytes, before newline or encoding normalization.
4. Assign one primary category and an independently written Chinese task label. Exclude byte-identical duplicates. Keep distinct implementations of a similar task. Review names with their repository and path since names alone can collide.
5. Link to each upstream file. A root LICENSE or LICENCE link only reports a filename match. If absent, consult the repository and its subdirectories. Scope, attribution, redistribution rights and tool dependencies require separate review.

## Data contract

- [skills.json](../registry/skills.json) holds external task metadata: category, upstream name, Chinese label, repository, path and raw document SHA-256.
- [sources.json](../registry/sources.json) maps each repository to a commit and optional root license file. Every entry in a repository references the same commit.
- [local.json](../registry/local.json) lists project guides and their examples. The check label is `python`, `simulation` or `guide`.
- The generated [catalog](catalog.md), [CSV](catalog.csv) and local browser view share this input. The offline view loads no remote JavaScript or fonts. Opening an upstream document requires a network connection.

## Recheck a source

```sh
python3 tools/catalog.py verify --repo Arcadia-1/ams-skills
```

This optional command reads public raw Markdown and compares hashes. It never invokes the linked skills. A network failure or unavailable upstream is a failed check and requires investigation. A successful digest check only establishes file identity. The default CI runs offline checks on repository files.

## 收录说明

本次按主题重建公开索引。25 个上游仓库沿用可追溯的原提交，OpenADA 和 vibe-ic 重新固定到本次核验的版本。以原始文件 SHA-256 去除完全相同的文档，按主要用途分配一个类别。根目录许可文件链接只用于方便查阅。外部条目未执行，使用前需自行检查具体许可、依赖和工具环境。
