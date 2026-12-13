"""Search, regenerate and audit OpenChipSkills. Python 3.10+, no dependencies."""
import argparse
import csv
import hashlib
from io import StringIO
import json
from pathlib import Path
import re
import sys
from urllib.parse import quote
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
GROUPS = {
    "digital": "Digital design · 数字与架构",
    "verification": "Verification · 验证与测试",
    "physical": "Physical design · 后端与制造",
    "analog": "Analog & RF · 模拟与射频",
    "fpga": "FPGA & HLS · 可编程逻辑",
    "compute": "GPU & NPU · 加速计算",
    "embedded": "Embedded · MCU 与固件",
    "board": "Components & boards · 选型与板级",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(name):
    return json.loads((ROOT / "registry" / (name + ".json")).read_text(encoding="utf-8"))


def load():
    sources, local, external = read("sources"), read("local"), read("skills")
    for name, src in sources.items():
        require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.-]*/[A-Za-z0-9_.-]+", name), name)
        require(re.fullmatch("[a-f0-9]{40}", src["commit"]), name)
        require(src["license_file"] is None or re.fullmatch(r"licen[sc]e[.a-z0-9_-]*",
                src["license_file"], re.I), name)
    require({e["repo"] for e in external} == set(sources), "Source list out of sync")
    require(len({e["sha256"] for e in external}) == len(external), "Duplicate content")
    require(len({(e["repo"], e["path"]) for e in external}) == len(external), "Duplicate path")
    require(len(set(l["name"] for l in local)) == len(local), "Duplicate local skill")
    require({d.name for d in (ROOT / "skills").iterdir() if d.is_dir()} ==
            {l["name"] for l in local}, "Local skill index out of sync")
    for row in local + external:
        require(row["category"] in GROUPS, row)
        require(re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]+", row["name"]), row)
        for key in ("title", "title_zh"):
            title = row[key]
            require(title.strip() and not re.search(r'[|<>\n\r]|^[=+@-]', title), row)
        require(re.search("[A-Za-z]", row["title"]), row)
    for row in local:
        path = f"skills/{row['name']}/SKILL.md"
        md = (ROOT / path).read_text(encoding="utf-8")
        require(md.startswith("---\nname: " + row["name"] + "\ndescription: "), path)
        require(row["check"] in {"simulation", "guide", "python"}, path)
        en, sep, zh = md.partition("## 中文\n")
        require(sep and "## English\n" in en and row["example_en"] in en
                and row["example"] in zh, f"Missing translation or sample in {path}")
        for section in (en, zh):
            require(re.findall(r"^([1-3])\. ", section, re.M) == ["1", "2", "3"], path)
        row["url"] = "../" + path
    for row in external:
        repo, path = row["repo"], row["path"]
        require(re.fullmatch(r"(?:[\w.-]+/)*SKILL\.md", path) and
                not set(path.split("/")).intersection({".", ".."}), path)
        require(re.fullmatch("[a-f0-9]{64}", row["sha256"]), path)
        row["url"] = f"https://github.com/{repo}/blob/{sources[repo]['commit']}/{quote(path)}"
    return local, external, sources


def products(local, external, sources):
    lines = ["# OpenChipSkills · Catalog · 技能目录", "",
             "Project guides are local. External links point to pinned upstream documents.",
             "External content has not been run. See [scope and verification](../README.md).", "",
             "项目技能在仓库内提供中英文步骤。外部链接固定到上游提交，未执行第三方技能。"
             "详见[中文说明](../README.zh-CN.md)。", "",
             "[Sources · 来源与许可](#sources) · [CSV](catalog.csv)", ""]
    for key, label in GROUPS.items():
        ll = [r for r in local if r["category"] == key]
        ee = [r for r in external if r["category"] == key]
        lines += [f"## {label}", "", f"**{len(ll)} project skills · 项目技能**", ""]
        lines.extend(f"- [{r['name']}]({r['url']}) · {r['title']} · {r['title_zh']}"
                     for r in ll)
        lines += ["", f"**{len(ee)} upstream documents · 上游文档**", "",
                  "| Skill | Task | 任务 | Repository · 仓库 |", "| --- | --- | --- | --- |"]
        lines.extend(f"| [{r['name']}]({r['url']}) | {r['title']} | {r['title_zh']} | {r['repo']} |" for r in ee)
        lines += [""]
    lines += ["## Sources", "",
              "License links are discovery aids. A root file may not cover every subdirectory.",
              "A dash means the root scan did not identify a license file.", "",
              "许可链接仅供查阅。根目录许可的适用范围需逐项确认，横线表示未在根目录识别到许可文件。", "",
              "| Source · 来源 | Revision · 提交 | Documents · 文档数 | Root license · 根目录许可 |", "| --- | --- | ---: | --- |"]
    for repo, src in sorted(sources.items()):
        url = "https://github.com/" + repo
        rev = src["commit"]
        license_link = (f"[view · 查看]({url}/blob/{rev}/{src['license_file']})"
                        if src["license_file"] else "—")
        count = sum(r["repo"] == repo for r in external)
        lines.append(f"| [{repo}]({url}) | [{rev[:9]}]({url}/tree/{rev}) | {count} | {license_link} |")
    buf = StringIO()
    writer = csv.DictWriter(buf, fieldnames=["category", "title", "title_zh", "name", "repo", "path",
                                            "sha256", "url"], lineterminator="\n")
    writer.writeheader()
    writer.writerows(external)
    payload = json.dumps([GROUPS, local + external], ensure_ascii=False,
                         separators=(",", ":")).replace("<", "\\u003c")
    template = (ROOT / "tools/page.html").read_text(encoding="utf-8")
    return {"catalog.md": "\n".join(lines) + "\n", "catalog.csv": buf.getvalue(),
            "index.html": template.replace("/*CATALOG*/", payload)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["search", "check", "build", "verify"])
    parser.add_argument("query", nargs="*", help="case-insensitive AND search")
    parser.add_argument("--category", choices=GROUPS)
    parser.add_argument("--repo", help="exact upstream owner/repository")
    args = parser.parse_args()
    local, external, sources = load()
    if args.action in {"check", "build"}:
        for name, content in products(local, external, sources).items():
            file = ROOT / "docs" / name
            if args.action == "build":
                file.parent.mkdir(exist_ok=True)
                file.write_bytes(content.encode())
            require(file.read_bytes() == content.encode(), f"Stale {name}: run tools/catalog.py build")
        print(f"{len(local)} local skills, {len(external)} external entries, {len(sources)} sources")
        return
    failed = matches = 0
    for row in (external if args.action == "verify" else local + external):
        if args.category and row["category"] != args.category:
            continue
        if args.repo and row.get("repo") != args.repo:
            continue
        terms = " ".join([row["name"], row["title_zh"], row.get("repo", ""),
                          row["title"], row.get("example_en", ""), row.get("example", ""), GROUPS[row["category"]]]).casefold()
        if not all(q.casefold() in terms for q in args.query):
            continue
        matches += 1
        if args.action == "search":
            print(row["name"], row["title"], row["title_zh"], row["url"].removeprefix("../"), sep="  ")
            continue
        url = row["url"].replace("https://github.com/", "https://raw.githubusercontent.com/", 1)
        url = url.replace("/blob/", "/", 1)
        try:
            with urlopen(url, timeout=25) as response:
                b = response.read(500001)
            require(len(b) <= 500000 and hashlib.sha256(b).hexdigest() == row["sha256"],
                    "size or SHA-256 mismatch")
        except (OSError, ValueError) as error:
            print(row["url"], error, file=sys.stderr)
            failed += 1
    print(f"matched {matches}, failures {failed}", file=sys.stderr)
    return int(not matches or failed > 0)


if __name__ == "__main__":
    sys.exit(main())
