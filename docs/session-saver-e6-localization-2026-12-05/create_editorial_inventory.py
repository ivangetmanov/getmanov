#!/usr/bin/env python3
"""Create a per-resource editorial status inventory from E6's route manifest."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
URLS = HERE / "english-to-localized-url-inventory.csv"
OUT = HERE / "editorial-review-inventory.csv"

with URLS.open(encoding="utf-8", newline="") as stream:
    rows = list(csv.DictReader(stream))
with OUT.open("w", encoding="utf-8", newline="") as stream:
    writer = csv.DictWriter(stream, fieldnames=[
        "locale", "english_url", "localized_url", "resource_type", "english_source", "localized_file", "review_status", "review_notes"
    ])
    writer.writeheader()
    for row in rows:
        path = row["english_url"]
        if path.startswith("/notes/"):
            slug = path.split("/")[2]
            source = f"src/pages/notes/{slug}/index.md"
            localized = f"src/pages/{row['locale']}/notes/{slug}/index.md"
        elif path == "/tools/session-saver/":
            source = "src/pages/tools/session-saver/index.astro"
            localized = f"src/pages/{row['locale']}/tools/session-saver/index.astro"
        elif "/products/" in path:
            source = "src/pages/tools/chatgpt-export-reference/products/[slug].astro + src/data/session-saver-category-reference.json"
            localized = f"src/pages/{row['locale']}/tools/chatgpt-export-reference/products/[slug].astro + src/data/session-saver-category-reference.{row['locale']}.json"
        elif "/methods/" in path:
            source = "src/pages/tools/chatgpt-export-reference/methods/[slug].astro + src/data/session-saver-category-reference.json"
            localized = f"src/pages/{row['locale']}/tools/chatgpt-export-reference/methods/[slug].astro + src/data/session-saver-category-reference.{row['locale']}.json"
        else:
            suffix = path.removeprefix("/tools/chatgpt-export-reference/")
            suffix = suffix or "index.astro"
            if suffix.endswith("/"):
                suffix = suffix[:-1] + "/index.astro"
            source = f"src/pages/tools/chatgpt-export-reference/{suffix}"
            localized = f"src/pages/{row['locale']}/tools/chatgpt-export-reference/{suffix}"
        writer.writerow({**row, "english_source": source, "localized_file": localized, "review_status": "Pending", "review_notes": ""})
print(f"Wrote {len(rows)} resource rows to {OUT}")
