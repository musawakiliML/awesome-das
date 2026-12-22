#!/usr/bin/env python3
"""Generate Hugo pages and a search index from the repository's Markdown."""
import json
import re
from pathlib import Path

SITE = Path(__file__).resolve().parent
ROOT = SITE.parent
SOURCE = ROOT / "resources"
if not SOURCE.is_dir():
    SOURCE = SITE / "examples" / "resources"
    print("No root resources/ found; using bundled example resources.")
OUTPUT = SITE / "content" / "resources"
OUTPUT.mkdir(parents=True, exist_ok=True)
DATA = SITE / "data"
DATA.mkdir(exist_ok=True)

TITLES = {
    "fundamentals": "Fundamentals",
    "books-and-courses": "Books & Courses",
    "papers": "Research Papers",
    "datasets": "Datasets",
    "software-and-libraries": "Software & Libraries",
    "data-formats": "Data Formats",
    "machine-learning": "Machine Learning",
    "seismology": "Seismology",
    "volcanology": "Volcanology",
    "applications": "Applications",
    "organizations-and-communities": "Organizations & Communities",
}
ORDER = {slug: i for i, slug in enumerate(TITLES)}
ENTRY = re.compile(r"^\s*[-*]\s+(?P<prefix>.*?)\[(?P<name>[^\]]+)\]\((?P<url>https?://\S+?)\)(?:\s*[-–—]\s*(?P<desc>.*))?\s*$")

def yaml_string(value):
    return json.dumps(value, ensure_ascii=False)

def clean_body(text):
    # Strip front matter and one leading H1; Hugo supplies the page title.
    text = re.sub(r"\A---\s*\n.*?\n---\s*\n", "", text, count=1, flags=re.S)
    return re.sub(r"\A\s*# [^\n]+\n", "", text, count=1).strip()

def entries(body, category):
    section = category
    for line in body.splitlines():
        match = re.match(r"^#{2,6}\s+(.*)", line)
        if match:
            section = match.group(1).strip()
        item = ENTRY.match(line)
        if item:
            yield {"name": (item["prefix"] + item["name"]).strip(),
                   "url": item["url"], "description": item["desc"] or "",
                   "category": category, "section": section}

def main():
    catalog, categories = [], []
    desired = {"_index.md"}
    for file in sorted(SOURCE.glob("*.md"), key=lambda f: (ORDER.get(f.stem, 99), f.stem)):
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", file.stem):
            continue
        raw = file.read_text(encoding="utf-8")
        body = clean_body(raw)
        first_h1 = re.search(r"^# (.+)$", raw, re.M)
        title = TITLES.get(file.stem, first_h1.group(1) if first_h1 else file.stem.replace("-", " ").title())
        found = list(entries(body, title))
        # Don't expose empty scaffolding pages.
        if not found:
            continue
        destination = OUTPUT / file.name
        desired.add(file.name)
        destination.write_text(f"---\ntitle: {yaml_string(title)}\nweight: {ORDER.get(file.stem, 99)+1}\n---\n\n{body}\n", encoding="utf-8")
        categories.append({"slug": file.stem, "title": title, "count": len(found)})
        catalog.extend(found)
    for old in OUTPUT.glob("*.md"):
        if old.name not in desired:
            old.unlink()
    (OUTPUT / "_index.md").write_text("---\ntitle: Resources\n---\n", encoding="utf-8")
    (DATA / "catalog.json").write_text(json.dumps({"categories": categories, "entries": catalog}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Generated {len(categories)} categories and indexed {len(catalog)} resource entries from {SOURCE}.")

if __name__ == "__main__":
    main()
