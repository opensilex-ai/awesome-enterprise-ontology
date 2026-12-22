"""Build README.md and README.zh-CN.md from data/. Run with --check in CI."""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO = re.compile(r"^https://github\.com/([^/]+/[^/#]+)$")
TEXT = {
    "en": dict(
        file="README.md", contents="Contents", list="The list",
        note="Repositories are sorted by stars, last refreshed {date}. Stars measure attention, not quality.",
        contributing="Contributing",
        body="Edit `data/entries.json`, not this file. Read the [guidelines](CONTRIBUTING.md) first.\n\n"
             "For general semantic web resources, see [awesome-ontology](https://github.com/ozekik/awesome-ontology).\n\n"
             "Maintained by [opensilex-ai](https://github.com/opensilex-ai). Listing is not an endorsement.",
        dash=" - ",
    ),
    "zh": dict(
        file="README.zh-CN.md", contents="目录", list="完整列表",
        note="GitHub 项目按 star 排序，更新于 {date}。star 反映关注度，不代表质量。",
        contributing="参与贡献",
        body="请修改 `data/entries.json`，不要直接改本文件。提交前请先读[贡献指南](CONTRIBUTING.md)。\n\n"
             "通用语义网资源见 [awesome-ontology](https://github.com/ozekik/awesome-ontology)。\n\n"
             "由 [opensilex-ai](https://github.com/opensilex-ai) 维护。收录不代表推荐。",
        dash="：",
    ),
}


def slug(title):
    return re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")


def short(n):
    return f"{n / 1000:.1f}k" if n >= 1000 else str(n)


def build(lang, sections, stars):
    t = TEXT[lang]
    intro = (ROOT / f"data/intro.{lang}.md").read_text(encoding="utf-8").rstrip()
    out = [intro, f"## {t['contents']}"]
    out.append("\n".join(f"- [{s['title'][lang]}](#{slug(s['title'][lang])})" for s in sections))
    out += [f"## {t['list']}", t["note"].format(date=stars["updated"])]
    for s in sections:
        rows = []
        for e in s["entries"]:
            m = REPO.match(e["url"])
            n = stars["stars"].get(m.group(1)) if m else None
            badge = f" ★{short(n)}" if n else ""
            rows.append((-1 if not m else 0, -(n or 0), f"- [{e['name']}]({e['url']}){badge}{t['dash']}{e[lang]}"))
        rows.sort(key=lambda r: r[:2])
        out += [f"### {s['title'][lang]}", "\n".join(r[2] for r in rows)]
    out += [f"## {t['contributing']}", t["body"]]
    return "\n\n".join(out) + "\n"


def main():
    sections = json.loads((ROOT / "data/entries.json").read_text(encoding="utf-8"))
    stars = json.loads((ROOT / "data/stars.json").read_text(encoding="utf-8"))
    urls = [e["url"] for s in sections for e in s["entries"]]
    dupes = sorted({u for u in urls if urls.count(u) > 1})
    if dupes:
        sys.exit(f"Listed twice: {', '.join(dupes)}")
    stale = []
    for lang, t in TEXT.items():
        path, text = ROOT / t["file"], build(lang, sections, stars)
        if "--check" in sys.argv:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(t["file"])
        else:
            path.write_text(text, encoding="utf-8")
    if stale:
        sys.exit(f"Out of date: {', '.join(stale)}. Run: python scripts/build.py")
    print(f"{len(urls)} entries in {len(sections)} sections")


if __name__ == "__main__":
    main()
