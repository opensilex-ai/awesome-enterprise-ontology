# Contributing

Thanks for helping. Open a pull request with one suggestion, or an issue if you are unsure.

## What belongs here

- It helps people build, govern, evaluate or use an ontology inside an organization, especially with AI agents.
- It is usable today: working code, public documentation, a published standard or a readable paper.
- You have used it or read it.

Marketing pages, abandoned projects and tools that only mention ontology in passing do not belong here.

## How to add an entry

1. Add it to the right section in `data/entries.json`, with a one-sentence description in English (`en`) and Chinese (`zh`). If you only write one language, copy it into both fields, say so, and we will translate it.
2. Optional: run `python scripts/build.py --check`. It needs Python 3 and nothing else.

Do not edit the README files. They are rebuilt when a change reaches `main`.

Describe what it does. Leave out claims such as "best" or "first". Link to the source, not to an article about it.

The table and the "Which one do I need?" section live in `data/intro.en.md` and `data/intro.zh.md`.

## Corrections to the comparison table

Link to the vendor documentation that supports the change. ➖ means we did not find it in the linked page. It does not mean the product cannot do it.

## The automatic sections

"New and rising" and "Latest papers" are filled in twice a week by `scripts/refresh.py`. The filters are at the top of that file. To remove something that does not belong, add it to `data/ignore.json`. To promote a rising project, add it to `data/entries.json`.

## Disclosure

If you work on the project you are adding, say so in the pull request. That is fine, and it helps reviewers.
