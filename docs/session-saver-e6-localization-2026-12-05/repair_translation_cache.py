#!/usr/bin/env python3
"""Discard cache entries containing damaged placeholders so the fixed engine reruns them."""
import json
import re
from pathlib import Path

import localize_corpus as localizer

ROOT = Path(__file__).resolve().parents[2]
CACHE_DIR = Path("/tmp/session-saver-e6-translation-cache")


def main():
    category = json.loads(localizer.CATEGORY_DATA.read_text(encoding="utf-8"))
    brands = list(localizer.BRANDS)
    brands.extend(profile["title"] for profile in category["profiles"] if profile["type"] == "product")
    brands.extend(profile["publisher"] for profile in category["profiles"] if profile.get("publisher"))
    brands.extend(item["name"] for item in category.get("directory", []))
    protected = re.compile("(?:" + localizer.PROTECT_RE.pattern + "|" + "|".join(
        re.escape(brand) for brand in sorted(set(brands), key=len, reverse=True)
    ) + ")")
    marker = re.compile(r"ZXQ[A-Z0-9]{3,32}", re.I)
    total = 0
    for locale in ("de", "fr", "it"):
        path = CACHE_DIR / f"{locale}.json"
        cache = json.loads(path.read_text(encoding="utf-8"))
        # Entries created by the placeholder-based generator may have no visible
        # marker yet still have moved a tag or changed a number/URL. Recompute
        # every source string that contains a protected span using safe segments.
        clean = {
            key: value for key, value in cache.items()
            if not marker.search(key) and not marker.search(value) and not protected.search(key)
        }
        total += len(cache) - len(clean)
        tmp = path.with_suffix(".repair.tmp")
        tmp.write_text(json.dumps(clean, ensure_ascii=False), encoding="utf-8")
        tmp.replace(path)
    print(f"Discarded {total} cache entries containing damaged placeholders; those entries will be retranslated with the corrected protector.")


if __name__ == "__main__":
    main()
