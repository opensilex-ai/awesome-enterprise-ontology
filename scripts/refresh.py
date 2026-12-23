"""Refresh data/auto.json: stars, archived and missing repositories, rising projects, recent papers.

Each part is independent. If one source fails, its previous data is kept.
"""
import datetime
import json
import os
import pathlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
GITHUB = os.environ.get("GITHUB_API_URL", "https://api.github.com")
ARXIV = os.environ.get("ARXIV_API_URL", "https://export.arxiv.org/api/query")
REPO = re.compile(r"^https://github\.com/([^/]+/[^/#]+)$")
TODAY = datetime.datetime.now(datetime.timezone.utc).date()

# Rising projects. Stars can be bought, so a repository also needs forks and some age.
# It must call itself an ontology project in its name or topics: a mention in the description is not enough,
# because the Chinese word for ontology also means "the thing itself".
MAX_AGE_DAYS, MIN_AGE_DAYS = 180, 14
MIN_STARS, MIN_FORKS, MIN_FORK_RATIO, MAX_RISING = 100, 10, 0.02, 10
ON_TOPIC = re.compile(r"ontolog(y|ies)", re.I)
ABOUT_AGENTS = re.compile(r"\bagents?\b|agentic|\bLLMs?\b|\bAI\b|enterprise|企业|业务|智能体|\bClaude\b|\bCodex\b|\bMCP\b|\bRAG\b|governance|治理", re.I)
SPAM = re.compile(r"crack|keygen|activat(or|ion)|free download|portable|windows[- ]?1[01]|\bcheat|airdrop", re.I)
MAX_PAPERS = 8


def warn(message):
    print(f"::warning::{message}")


def get(url, token=False):
    headers = {"User-Agent": "awesome-enterprise-ontology"}
    if token and os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
        return r.read()


def github(path):
    return json.loads(get(f"{GITHUB}/{path}", token=True))


def refresh_repos(listed, old):
    repos, reached = {}, 0
    for repo in listed:
        try:
            info = github(f"repos/{repo}")
        except urllib.error.HTTPError as err:
            if err.code in (404, 451):
                warn(f"{repo} is gone and is hidden from the list")
                repos[repo] = {"missing": True}
                reached += 1
                continue
            warn(f"{repo}: {err}")
            repos[repo] = old.get(repo, {})
            continue
        except OSError as err:
            warn(f"{repo}: {err}")
            repos[repo] = old.get(repo, {})
            continue
        reached += 1
        repos[repo] = {"stars": info["stargazers_count"]}
        if info["archived"]:
            repos[repo]["archived"] = True
        if info["full_name"].lower() != repo.lower():
            warn(f"{repo} moved to {info['full_name']}, update data/entries.json")
    if not reached:
        raise RuntimeError("no repository could be read")
    return repos


def is_rising(repo):
    text = f"{repo['name']} {repo['description'] or ''}"
    topics = " ".join(repo.get("topics", []))
    age = (TODAY - datetime.date.fromisoformat(repo["created_at"][:10])).days
    return (
        MIN_AGE_DAYS <= age <= MAX_AGE_DAYS
        and repo["stargazers_count"] >= MIN_STARS
        and repo["forks_count"] >= max(MIN_FORKS, MIN_FORK_RATIO * repo["stargazers_count"])
        and not repo["archived"] and not repo["fork"]
        and bool(ON_TOPIC.search(f"{repo['name']} {topics}")) and bool(ABOUT_AGENTS.search(text))
        and not SPAM.search(f"{text} {topics}")
    )


def find_rising(skip):
    since = (TODAY - datetime.timedelta(days=MAX_AGE_DAYS)).isoformat()
    found = {}
    for q in ("topic:ontology", "ontology in:name"):
        query = urllib.parse.urlencode({
            "q": f"{q} stars:>={MIN_STARS} created:>={since}", "sort": "stars", "per_page": 100})
        for repo in github(f"search/repositories?{query}")["items"]:
            if repo["full_name"].lower() not in skip and is_rising(repo):
                found[repo["full_name"]] = {
                    "repo": repo["full_name"], "stars": repo["stargazers_count"], "created": repo["created_at"][:10]}
        time.sleep(2)
    return sorted(found.values(), key=lambda r: -r["stars"])[:MAX_RISING]


def find_papers(skip):
    query = urllib.parse.urlencode({
        "search_query": "(ti:ontology OR ti:ontologies) AND (abs:enterprise OR abs:agents OR abs:agentic) AND cat:cs.*",
        "sortBy": "submittedDate", "sortOrder": "descending", "max_results": 30})
    atom = "{http://www.w3.org/2005/Atom}"
    papers = []
    for e in ET.fromstring(get(f"{ARXIV}?{query}")).iter(f"{atom}entry"):
        m = re.search(r"arxiv\.org/abs/(\d{4}\.\d{4,5})", e.findtext(f"{atom}id") or "")
        if m and m.group(1) not in skip:
            papers.append({"id": m.group(1), "title": " ".join((e.findtext(f"{atom}title") or "").split()),
                           "date": (e.findtext(f"{atom}published") or "")[:10]})
    if not papers:
        raise RuntimeError("arXiv returned no papers")
    return papers[:MAX_PAPERS]


def main():
    sections = json.loads((ROOT / "data/entries.json").read_text(encoding="utf-8"))
    ignored = json.loads((ROOT / "data/ignore.json").read_text(encoding="utf-8"))
    path = ROOT / "data/auto.json"
    auto = json.loads(path.read_text(encoding="utf-8"))
    urls = [e["url"] for s in sections for e in s["entries"]]
    listed = [m.group(1) for m in map(REPO.match, urls) if m]
    skip = {r.lower() for r in listed + ignored["repos"]}
    known = set(re.findall(r"arxiv\.org/abs/([\d.]+)", " ".join(urls))) | set(ignored["papers"])

    failed = []
    for key, job in (
        ("repos", lambda: refresh_repos(listed, auto["repos"])),
        ("rising", lambda: find_rising(skip)),
        ("papers", lambda: find_papers(known)),
    ):
        try:
            auto[key] = job()
            print(f"{key}: {len(auto[key])}")
        except (OSError, RuntimeError, ValueError, KeyError, ET.ParseError) as err:
            failed.append(key)
            warn(f"{key} not refreshed, keeping the old data: {err}")
    if len(failed) == 3:
        sys.exit("Nothing could be refreshed.")
    if "repos" not in failed:
        auto["updated"] = TODAY.isoformat()
    path.write_text(json.dumps(auto, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
