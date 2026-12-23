"""Build README.md and README.zh-CN.md from data/. With --check, only validate the data."""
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
        rising="New and rising",
        rising_note="Picked by a script twice a week and **not reviewed**: ontology projects under six months old, "
                    "outside the list below. Check a repository before you run its code.",
        rising_head="| Repository | Stars | Created |", papers="Latest papers",
        papers_note="The newest arXiv papers with ontology in the title that mention agents or enterprises. Also picked by script.",
        archived="archived", contributing="Contributing",
        body="Edit `data/entries.json`, not this file. Read the [guidelines](CONTRIBUTING.md) first.\n\n"
             "For general semantic web resources, see [awesome-ontology](https://github.com/ozekik/awesome-ontology).\n\n"
             "Maintained by [opensilex-ai](https://github.com/opensilex-ai). Listing is not an endorsement.",
        dash=" - ",
    ),
    "zh": dict(
        file="README.zh-CN.md", contents="目录", list="完整列表",
        note="GitHub 项目按 star 排序，更新于 {date}。star 反映关注度，不代表质量。",
        rising="新锐项目",
        rising_note="由脚本每周两次自动挑选，**未经人工审核**：创建不到六个月、尚未收入下方列表的 ontology 项目。运行代码前请自行检查。",
        rising_head="| 仓库 | Star | 创建日期 |", papers="最新论文",
        papers_note="arXiv 上标题含 ontology、且提到 agent 或企业的最新论文，同样由脚本挑选。",
        archived="已归档", contributing="参与贡献",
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


def plain(text):
    """Outside text, shown literally: no Markdown, HTML or mentions."""
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("@", "&#64;")
    return re.sub(r"([\\`*_\[\]|$~])", r"\\\1", text)


def build(lang, sections, auto):
    t = TEXT[lang]
    out = [(ROOT / f"data/intro.{lang}.md").read_text(encoding="utf-8").rstrip(), f"## {t['contents']}"]
    extra = [t[k] for k in ("rising", "papers") if auto[k]]
    out.append("\n".join(f"- [{x}](#{slug(x)})" for x in extra + [s["title"][lang] for s in sections]))
    if auto["rising"]:
        rows = [f"| [{r['repo']}](https://github.com/{r['repo']}) | {short(r['stars'])} | {r['created']} |" for r in auto["rising"]]
        out += [f"## {t['rising']}", t["rising_note"], "\n".join([t["rising_head"], "|---|---|---|", *rows])]
    if auto["papers"]:
        rows = [f"- {p['date']} [{plain(p['title'])}](https://arxiv.org/abs/{p['id']})" for p in auto["papers"]]
        out += [f"## {t['papers']}", t["papers_note"], "\n".join(rows)]
    out += [f"## {t['list']}", t["note"].format(date=auto["updated"])]
    for s in sections:
        rows = []
        for e in s["entries"]:
            m = REPO.match(e["url"])
            info = auto["repos"].get(m.group(1), {}) if m else {}
            if info.get("missing"):
                continue
            n = info.get("stars", 0)
            badge = (f" ★{short(n)}" if n else "") + (f" ({t['archived']})" if info.get("archived") else "")
            rows.append((0 if m else -1, -n, f"- [{e['name']}]({e['url']}){badge}{t['dash']}{e[lang]}"))
        rows.sort(key=lambda r: r[:2])
        out += [f"### {s['title'][lang]}", "\n".join(r[2] for r in rows)]
    out += [f"## {t['contributing']}", t["body"]]
    return "\n\n".join(out) + "\n"


def main():
    load = lambda name: json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))
    sections, auto = load("entries.json"), load("auto.json")
    load("ignore.json")
    entries = [e for s in sections for e in s["entries"]]
    problems = [f"{e.get('name', '?')}: needs name, url, en and zh" for e in entries
                if not all(str(e.get(k, "")).strip() for k in ("name", "url", "en", "zh"))]
    urls = [e.get("url", "").lower() for e in entries]
    problems += [f"{u}: must start with https://" for u in urls if u and not u.startswith("https://")]
    problems += [f"{u}: listed twice" for u in sorted(set(urls)) if u and urls.count(u) > 1]
    if problems:
        sys.exit("\n".join(problems))
    for lang, t in TEXT.items():
        text = build(lang, sections, auto)
        if "--check" not in sys.argv:
            (ROOT / t["file"]).write_text(text, encoding="utf-8")
    print(f"{len(entries)} entries in {len(sections)} sections")


if __name__ == "__main__":
    main()
