"""Refresh data/stars.json from the GitHub API. Reports missing, moved and archived repositories."""
import datetime
import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = os.environ.get("GITHUB_API_URL", "https://api.github.com")


def fetch(repo):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "awesome-enterprise-ontology"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    with urllib.request.urlopen(urllib.request.Request(f"{API}/repos/{repo}", headers=headers), timeout=30) as r:
        return json.load(r)


def main():
    sections = json.loads((ROOT / "data/entries.json").read_text(encoding="utf-8"))
    path = ROOT / "data/stars.json"
    old = json.loads(path.read_text(encoding="utf-8"))["stars"]
    new, problems, reached = {}, [], 0
    for url in (e["url"] for s in sections for e in s["entries"]):
        m = re.match(r"^https://github\.com/([^/]+/[^/#]+)$", url)
        if not m:
            continue
        repo = m.group(1)
        try:
            info = fetch(repo)
        except (urllib.error.URLError, TimeoutError) as err:
            problems.append(f"{repo}: {err}")
            if repo in old:
                new[repo] = old[repo]
            continue
        reached += 1
        new[repo] = info["stargazers_count"]
        if info["archived"]:
            problems.append(f"{repo}: archived")
        if info["full_name"].lower() != repo.lower():
            problems.append(f"{repo}: moved to {info['full_name']}")
    for p in problems:
        print(f"::warning::{p}")
    if not reached:
        sys.exit("No repository could be read. Keeping the old numbers.")
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    path.write_text(json.dumps({"updated": today, "stars": new}, indent=2) + "\n", encoding="utf-8")
    print(f"Refreshed {reached} repositories, {len(problems)} need attention")


if __name__ == "__main__":
    main()
