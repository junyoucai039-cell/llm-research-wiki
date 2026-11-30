#!/usr/bin/env python3
"""把 wiki/ 中 status: reviewed 的頁面轉成 docs/ 網站。

用法：python tools/build_site.py
需求：pip install markdown
規則：見 AGENTS.md 第 7 節。draft 頁面不會被轉出。
"""
import re
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki"
DOCS = ROOT / "docs"
PAGES = DOCS / "pages"
TEMPLATE = (ROOT / "templates" / "site-page.html").read_text(encoding="utf-8")
CATEGORIES = [
    ("concepts", "概念"),
    ("entities", "實體"),
    ("analyses", "分析"),
    ("sources", "資料來源"),
]
TYPE_LABEL = {"concepts": "概念", "entities": "實體", "analyses": "分析", "sources": "資料來源"}


def parse(path: Path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        raise ValueError(f"{path} 缺少 frontmatter")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, m.group(2)


def convert_links(body: str) -> str:
    # [[concepts/llm-wiki]] -> [llm-wiki](llm-wiki.html)，顯示文字改為標題
    def repl(match):
        target = match.group(1)
        slug = target.split("/")[-1]
        title = titles.get(target, slug)
        return f"[{title}]({slug}.html)"
    return re.sub(r"\[\[([^\]]+)\]\]", repl, body)


def strip_header_parts(body: str) -> str:
    body = re.sub(r"^# .*\n", "", body.strip() + "\n", count=1)
    body = re.sub(r"## 一句話摘要\n.*?(?=\n## )", "", body, count=1, flags=re.S)
    return body.strip()


titles = {}
pages = []
for cat, _ in CATEGORIES:
    for p in sorted((WIKI / cat).glob("*.md")):
        meta, body = parse(p)
        key = f"{cat}/{p.stem}"
        titles[key] = meta.get("title", p.stem)
        if meta.get("status") != "reviewed":
            print(f"略過（非 reviewed）：{key}")
            continue
        pages.append((cat, p.stem, meta, body))

PAGES.mkdir(parents=True, exist_ok=True)
for old in PAGES.glob("*.html"):
    old.unlink()

for cat, stem, meta, body in pages:
    html_body = markdown.markdown(
        convert_links(strip_header_parts(body)), extensions=["tables"]
    )
    html = (
        TEMPLATE.replace("{{title}}", meta["title"])
        .replace("{{summary}}", meta.get("summary", ""))
        .replace("{{type}}", TYPE_LABEL[cat])
        .replace("{{content}}", html_body)
        .replace("{{updated}}", meta.get("updated", ""))
    )
    (PAGES / f"{stem}.html").write_text(html, encoding="utf-8")

sections = []
for cat, label in CATEGORIES:
    items = [
        f'<li><a href="pages/{stem}.html">{meta["title"]}</a><br><small>{meta.get("summary", "")}</small></li>'
        for c, stem, meta, _ in pages
        if c == cat
    ]
    if not items:
        items = ["<li>（尚無頁面）</li>"]
    sections.append(f"<h2>{label}</h2>\n<ul class=\"card-list\">\n" + "\n".join(items) + "\n</ul>")

latest = max((m.get("updated", "") for _, _, m, _ in pages), default="")
index_html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>LLM 研究小百科</title>
  <link rel="stylesheet" href="assets/style.css">
</head>
<body>
  <main>
    <h1>LLM 研究小百科</h1>
    <p class="summary">用 Karpathy 的 LLM Wiki 做法，持續整理大型語言模型相關研究的個人知識庫。</p>
    {chr(10).join(sections)}
    <p class="updated">最後更新：{latest}</p>
  </main>
</body>
</html>
"""
(DOCS / "index.html").write_text(index_html, encoding="utf-8")
print(f"已轉出 {len(pages)} 頁到 docs/")
