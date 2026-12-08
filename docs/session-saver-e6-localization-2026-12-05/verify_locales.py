#!/usr/bin/env python3
"""Compare generated E6 locale resources with their current English sources."""
import collections
import csv
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
LOCALES = ("de", "fr", "it")
ARTICLE_ROOT = ROOT / "src/pages/notes"
DATA = ROOT / "src/data/session-saver-category-reference.json"
OUT = ROOT / "docs/session-saver-e6-localization-2026-12-05"
NOTE_SLUGS = sorted(p.parent.name for p in ARTICLE_ROOT.glob("*/index.md") if p.parent.name not in {"b2b-seo-guides-postmortem", "llm-visible-research"})


def read(path):
    return path.read_text(encoding="utf-8")


def frontmatter(text):
    end = text.find("\n---\n", 4)
    if end < 0:
        raise AssertionError("missing closing frontmatter")
    return text[:end + 1], text[end + 5:]


MONTHS = {
    "en": {"january": 1, "february": 2, "march": 3, "april": 4, "may": 5, "june": 6, "july": 7, "august": 8, "september": 9, "october": 10, "november": 11, "december": 12},
    "de": {"januar": 1, "februar": 2, "märz": 3, "april": 4, "mai": 5, "juni": 6, "juli": 7, "august": 8, "september": 9, "oktober": 10, "november": 11, "dezember": 12},
    "fr": {"janvier": 1, "février": 2, "mars": 3, "avril": 4, "mai": 5, "juin": 6, "juillet": 7, "août": 8, "septembre": 9, "octobre": 10, "novembre": 11, "décembre": 12},
    "it": {"gennaio": 1, "febbraio": 2, "marzo": 3, "aprile": 4, "maggio": 5, "giugno": 6, "luglio": 7, "agosto": 8, "settembre": 9, "ottobre": 10, "novembre": 11, "dicembre": 12},
}
SPELLED_COUNTS = {
    "en": {"five": "5", "ten": "10"},
    "de": {"fünf": "5", "zehn": "10"},
    "fr": {"cinq": "5", "dix": "10"},
    "it": {"cinque": "5", "dieci": "10"},
}


def numerics(text, locale="en"):
    """Compare numeric meaning across localized date, decimal, and count styles."""
    text = text.lower()
    months = MONTHS.get(locale, {})
    if months:
        month_names = "|".join(sorted((re.escape(name) for name in months), key=len, reverse=True))

        def date_to_iso(match):
            day, month, year = match.group(1), months[match.group(2)], match.group(3)
            return f"{year}-{month:02d}-{int(day):02d}"

        text = re.sub(rf"\b(\d{{1,2}})(?:er|e|º|°)?\.?\s+({month_names})\s+(\d{{4}})\b", date_to_iso, text)
        if locale == "en":
            def month_first_to_iso(match):
                month, day, year = months[match.group(1)], match.group(2), match.group(3)
                return f"{year}-{month:02d}-{int(day):02d}"

            text = re.sub(rf"\b({month_names})\s+(\d{{1,2}})(?:st|nd|rd|th)?[,]?\s+(\d{{4}})\b", month_first_to_iso, text)
        # Decimal commas are the conventional localized form in all three locales.
        if locale != "en":
            text = re.sub(r"(?<!\d)(\d+),(\d{1,2})(?!\d)", r"\1.\2", text)
    text = re.sub(r"\bv(?=\d)", "", text)
    for word, value in SPELLED_COUNTS.get(locale, {}).items():
        text = re.sub(rf"\b{word}\b", value, text)
    return collections.Counter(re.findall(r"\b\d+(?:[.,:/%-]\d+)*\b", text))


def external_urls(text):
    urls = re.findall(r"https?://[^\s)\]}>\"']+", text)
    return collections.Counter(
        url for url in urls
        if urlsplit(url).netloc.lower().split(":", 1)[0] not in {"getmanov.com", "www.getmanov.com", "schema.org"}
    )


def normalized_site_urls(text, locale):
    text = text.replace(f"https://getmanov.com/{locale}/", "https://getmanov.com/")
    return external_urls(text)


def all_strings(value):
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [text for item in value for text in all_strings(item)]
    if isinstance(value, dict):
        return [text for item in value.values() for text in all_strings(item)]
    return []


def shape(text):
    return {
        "headings": len(re.findall(r"^#{1,6}\s", text, re.M)),
        "fences": len(re.findall(r"^(?:```|~~~)", text, re.M)),
        "tables": len(re.findall(r"^\s*\|", text, re.M)),
        "lists": len(re.findall(r"^\s*(?:[-*+]\s+|\d+[.)]\s+)", text, re.M)),
        "figures": len(re.findall(r"<figure\b", text)),
        "images": len(re.findall(r"<img\b", text)),
        "faq_questions": len(re.findall(r"^\s*-\s*question:", text, re.M)),
    }


def expected_note_target(target, locale, data):
    if target.startswith("/notes/"):
        slug = target.removeprefix("/notes/").strip("/")
        if slug in NOTE_SLUGS:
            return f"/{locale}/notes/{slug}/"
    if target == "/tools/session-saver/":
        return f"/{locale}/tools/session-saver/"
    if target.startswith("/tools/chatgpt-export-reference/"):
        root = f"/{locale}/tools/chatgpt-export-reference/"
        if target in {"/tools/chatgpt-export-reference/", "/tools/chatgpt-export-reference/compare/", "/tools/chatgpt-export-reference/methodology/"}:
            return f"/{locale}{target}"
        match = re.match(r"/tools/chatgpt-export-reference/(products|methods)/([^/]+)/", target)
        if match and any(p["type"] == ("product" if match.group(1) == "products" else "method") and p["slug"] == match.group(2) for p in data["profiles"]):
            return root + f"{match.group(1)}/{match.group(2)}/"
    return target


def check_article(locale, slug, reference):
    source_path = ARTICLE_ROOT / slug / "index.md"
    localized_path = ROOT / "src/pages" / locale / "notes" / slug / "index.md"
    source, localized = read(source_path), read(localized_path)
    sfm, sbody = frontmatter(source)
    lfm, lbody = frontmatter(localized)
    issues = []
    if f'locale: {locale}' not in lfm: issues.append("locale missing")
    if f'canonical: "/{locale}/notes/{slug}/"' not in lfm: issues.append("canonical mismatch")
    date = re.search(r'^dateModified:\s*["\']?([^"\'\n]+)', sfm, re.M)
    if date and f'sourceModified: "{date.group(1)}"' not in lfm: issues.append("sourceModified mismatch")
    if shape(source) != shape(localized): issues.append(f"structure changed {shape(source)} -> {shape(localized)}")
    # sourceModified is intentionally duplicated as locale provenance metadata;
    # compare reader-facing article bodies and validate metadata separately.
    if numerics(sbody) != numerics(lbody, locale): issues.append("numeric inventory changed")
    if external_urls(source) != external_urls(localized): issues.append("external URL inventory changed")
    source_targets = re.findall(r"\]\((/[^)]+)\)", sbody)
    localized_targets = re.findall(r"\]\((/[^)]+)\)", lbody)
    expected_targets = []
    for target in source_targets:
        path, marker, fragment = target.partition("#")
        expected = expected_note_target(path, locale, reference)
        expected_targets.append(expected + (marker + fragment if marker else ""))
    if collections.Counter(expected_targets) != collections.Counter(localized_targets):
        issues.append("internal-link targets differ from localized equivalents or English fallback")
    if "ZXQTEXT" in localized or "ZXQFRAG" in localized: issues.append("unrendered placeholder")
    q_source = len(re.findall(r"^\s*-\s*question:", sfm, re.M))
    q_local = len(re.findall(r"^\s*-\s*question:", lfm, re.M))
    if q_source != q_local: issues.append("FAQ count mismatch")
    return {"source": source_path.relative_to(ROOT).as_posix(), "localized": localized_path.relative_to(ROOT).as_posix(), "source_hash": hashlib.sha256(source.encode()).hexdigest(), "source_modified": date.group(1) if date else "", "issues": issues, "shape": shape(localized)}


def main():
    reference = json.loads(read(DATA))
    checks, errors = [], []
    route_rows = []
    editorial_inventory_path = OUT / "editorial-review-inventory.csv"
    editorial_rows = list(csv.DictReader(editorial_inventory_path.open(encoding="utf-8", newline="")))
    reviewed_count = sum(row.get("review_status") == "Reviewed" for row in editorial_rows)
    if len(editorial_rows) != 132: errors.append(f"Editorial review inventory should have 132 resources; found {len(editorial_rows)}")
    if reviewed_count != 132: errors.append(f"All 132 resources must be marked Reviewed; found {reviewed_count}")
    for locale in LOCALES:
        for slug in NOTE_SLUGS:
            row = check_article(locale, slug, reference)
            checks.append((locale, row))
            errors.extend(f"{locale}/{slug}: {issue}" for issue in row["issues"])
            route_rows.append((locale, f"/notes/{slug}/", f"/{locale}/notes/{slug}/", "article"))
        locale_root = ROOT / "src/pages" / locale
        expected_files = [
            locale_root / "tools/session-saver/index.astro",
            locale_root / "tools/chatgpt-export-reference/index.astro",
            locale_root / "tools/chatgpt-export-reference/compare/index.astro",
            locale_root / "tools/chatgpt-export-reference/methodology/index.astro",
            locale_root / "tools/chatgpt-export-reference/products/[slug].astro",
            locale_root / "tools/chatgpt-export-reference/methods/[slug].astro",
        ]
        for path in expected_files:
            if not path.exists(): errors.append(f"{locale}: missing required implementation file {path.relative_to(ROOT)}")
        astro_source_pairs = [
            (ROOT / "src/pages/tools/session-saver/index.astro", locale_root / "tools/session-saver/index.astro"),
            (ROOT / "src/pages/tools/chatgpt-export-reference/index.astro", locale_root / "tools/chatgpt-export-reference/index.astro"),
            (ROOT / "src/pages/tools/chatgpt-export-reference/compare/index.astro", locale_root / "tools/chatgpt-export-reference/compare/index.astro"),
            (ROOT / "src/pages/tools/chatgpt-export-reference/methodology/index.astro", locale_root / "tools/chatgpt-export-reference/methodology/index.astro"),
            (ROOT / "src/pages/tools/chatgpt-export-reference/products/[slug].astro", locale_root / "tools/chatgpt-export-reference/products/[slug].astro"),
            (ROOT / "src/pages/tools/chatgpt-export-reference/methods/[slug].astro", locale_root / "tools/chatgpt-export-reference/methods/[slug].astro"),
        ]
        for source_path, localized_path in astro_source_pairs:
            if not localized_path.exists():
                continue
            source_text, localized_text = read(source_path), read(localized_path)
            if numerics(source_text) != numerics(localized_text, locale): errors.append(f"{locale}: numeric evidence changed in {localized_path.relative_to(ROOT)}")
            if normalized_site_urls(source_text, "") != normalized_site_urls(localized_text, locale): errors.append(f"{locale}: external primary-source URL inventory changed in {localized_path.relative_to(ROOT)}")
        localized_data_path = ROOT / f"src/data/session-saver-category-reference.{locale}.json"
        if not localized_data_path.exists():
            errors.append(f"{locale}: missing localized category data")
            continue
        localized_data = json.loads(read(localized_data_path))
        expected_profile_keys = [(p["type"], p["slug"], p["sourceIds"]) for p in reference["profiles"]]
        actual_profile_keys = [(p["type"], p["slug"], p["sourceIds"]) for p in localized_data["profiles"]]
        if expected_profile_keys != actual_profile_keys: errors.append(f"{locale}: profile identity/source ID inventory changed")
        if [(s["id"], s["url"], s["checkedAt"]) for s in reference["sources"]] != [(s["id"], s["url"], s["checkedAt"]) for s in localized_data["sources"]]:
            errors.append(f"{locale}: source ID, URL, or check-date provenance changed")
        if len(reference.get("directory", [])) != len(localized_data.get("directory", [])):
            errors.append(f"{locale}: adjacent-entity directory count changed")
        else:
            for src_item, item in zip(reference.get("directory", []), localized_data.get("directory", [])):
                if (src_item.get("name"), src_item.get("sourceIds"), src_item.get("externalUrl")) != (item.get("name"), item.get("sourceIds"), item.get("externalUrl")):
                    errors.append(f"{locale}: adjacent-entity identity/provenance changed")
                if (src_item.get("identity"), src_item.get("summary")) == (item.get("identity"), item.get("summary")):
                    errors.append(f"{locale}: adjacent-entity evidence notes remain untranslated: {item.get('name')}")
                src_evidence = " ".join(all_strings({"identity": src_item.get("identity"), "summary": src_item.get("summary")}))
                loc_evidence = " ".join(all_strings({"identity": item.get("identity"), "summary": item.get("summary")}))
                if numerics(src_evidence) != numerics(loc_evidence, locale):
                    errors.append(f"{locale}: adjacent-entity numeric evidence changed: {item.get('name')}")
        for source_profile, profile in zip(reference["profiles"], localized_data["profiles"]):
            if source_profile["type"] == "product" and source_profile["title"] != profile["title"]: errors.append(f"{locale}/{profile['slug']}: competitor identity title changed")
            if source_profile.get("storeId") != profile.get("storeId"): errors.append(f"{locale}/{profile['slug']}: Store ID changed")
            text_keys = ("subtitle", "identity", "overview", "fit", "facts", "limits", "sourceNote")
            src_evidence = " ".join(all_strings({key: source_profile.get(key) for key in text_keys}))
            loc_evidence = " ".join(all_strings({key: profile.get(key) for key in text_keys}))
            if numerics(src_evidence) != numerics(loc_evidence, locale): errors.append(f"{locale}/{profile['slug']}: numeric evidence changed")
            if profile.get("storeId") and profile["storeId"] not in profile.get("identity", ""): errors.append(f"{locale}/{profile['slug']}: Store ID missing from identity statement")
        route_rows.append((locale, "/tools/session-saver/", f"/{locale}/tools/session-saver/", "product landing"))
        for segment, kind in (("", "overview"), ("compare/", "comparison"), ("methodology/", "methodology")):
            route_rows.append((locale, "/tools/chatgpt-export-reference/" + segment, f"/{locale}/tools/chatgpt-export-reference/{segment}", kind))
        for profile in localized_data["profiles"]:
            plural = "products" if profile["type"] == "product" else "methods"
            route_rows.append((locale, f"/tools/chatgpt-export-reference/{plural}/{profile['slug']}/", f"/{locale}/tools/chatgpt-export-reference/{plural}/{profile['slug']}/", profile["type"] + " profile"))

    if len(route_rows) != 132: errors.append(f"URL inventory should have 132 resources; found {len(route_rows)}")
    inventory = OUT / "english-to-localized-url-inventory.csv"
    with inventory.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f); writer.writerow(["locale", "english_url", "localized_url", "resource_type"]); writer.writerows(route_rows)
    revisions = OUT / "source-revision-mapping.csv"
    source_revision_rows = []
    shared_sources = [
        (ROOT / "src/pages/tools/session-saver/index.astro", "tools/session-saver/index.astro", ""),
        (ROOT / "src/pages/tools/chatgpt-export-reference/index.astro", "tools/chatgpt-export-reference/index.astro", ""),
        (ROOT / "src/pages/tools/chatgpt-export-reference/compare/index.astro", "tools/chatgpt-export-reference/compare/index.astro", ""),
        (ROOT / "src/pages/tools/chatgpt-export-reference/methodology/index.astro", "tools/chatgpt-export-reference/methodology/index.astro", ""),
        (ROOT / "src/pages/tools/chatgpt-export-reference/products/[slug].astro", "tools/chatgpt-export-reference/products/[slug].astro", ""),
        (ROOT / "src/pages/tools/chatgpt-export-reference/methods/[slug].astro", "tools/chatgpt-export-reference/methods/[slug].astro", ""),
    ]
    for locale in LOCALES:
        for _, row in (item for item in checks if item[0] == locale):
            source_path = ROOT / row["source"]
            source_revision_rows.append((locale, row["source"], row["localized"], hashlib.sha256(source_path.read_bytes()).hexdigest(), row["source_modified"]))
        locale_data_path = ROOT / f"src/data/session-saver-category-reference.{locale}.json"
        for source_path, localized_suffix, modified in shared_sources:
            localized_path = ROOT / "src/pages" / locale / localized_suffix
            source_revision_rows.append((locale, source_path.relative_to(ROOT).as_posix(), localized_path.relative_to(ROOT).as_posix(), hashlib.sha256(source_path.read_bytes()).hexdigest(), modified))
        source_revision_rows.append((locale, DATA.relative_to(ROOT).as_posix(), locale_data_path.relative_to(ROOT).as_posix(), hashlib.sha256(DATA.read_bytes()).hexdigest(), reference.get("checkedAt", "")))
    with revisions.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f); writer.writerow(["locale", "english_source", "localized_file", "english_sha256", "source_modified_or_checked_at"]); writer.writerows(source_revision_rows)

    report = [
        "# E6 translation completeness and source mapping report",
        "",
        "## Scope",
        "",
        f"- Locales: German (`de`), French (`fr`), Italian (`it`).",
        f"- English informational articles: {len(NOTE_SLUGS)} (including the two E1 additions).",
        "- Additional resources per locale: product landing page (1), category overview/comparison/methodology (3), product profiles (13), method profiles (2).",
        f"- Expected public resources: {len(route_rows) // len(LOCALES)} per locale; {len(route_rows)} English-to-localized mappings total.",
        f"- Resource-level editorial review inventory: {reviewed_count} of {len(editorial_rows)} resources marked Reviewed.",
        "- Excluded: B2B SEO postmortem, LLM-visible research post, pet-sitting content.",
        "",
        "## Translation and integrity method",
        "",
        "The German, French, and Italian resources were localized through direct LLM-based editorial rewriting from the current integrated English sources. Each resource was reviewed as a complete document or coherent section; the existing locale copy was consulted as context, while the English source remained authoritative. No Argos Translate or external/local translation model was used for this remediation. Stable entity IDs, exact competitor names and Store IDs, source IDs, source URLs, evidence classifications, and verification dates were retained.",
        "",
        "The editorial review covers natural terminology, claims, caveats, technical meaning, examples, and contextual links. Automated checks supplement that review by comparing structure, metadata, numbers, and references; they do not certify linguistic quality. No native-speaker validation is claimed.",
        "",
        "## Automated comparison",
        "",
        f"- Article counterparts audited: {len(checks)}.",
        f"- English source-to-file revision rows: {len(source_revision_rows)} (25 article sources, product page, three category pages, two profile templates, and category data per locale).",
        "- For each article, the audit compares canonical/locale/sourceModified, heading and list counts, table rows, code fences, image/figure counts, FAQ question counts, numerically normalized inventories, and external URL inventories. Normalization accounts for localized written dates, decimal commas, and the explicitly mapped number words 5 and 10 used in instructional examples.",
        "- Category data checks stable profile identity/type/slug/source IDs; stable source IDs/URLs/check dates; and exact product titles and Store IDs.",
        "- Numeric formatting may follow local conventions, but dates, prices, versions, counts, and other source values are checked for equivalent meaning.",
        f"- Result: {'PASS' if not errors else 'FAIL'}.",
        "",
        "## Remaining editorial and integration notes",
        "",
        "- Shared E4 layout, locale helper, global navigation, route discovery, and sitemap configuration were not changed. Locale counterparts are file routes and should be discovered by the existing helper and sitemap integration.",
        "- Build and generated-HTML metadata/link results are recorded in `build-metadata-verification.md`.",
        "- Website content localization does not imply that the ChatGPT Session Saver extension UI is localized.",
        "",
        "## Errors",
        "",
        *(errors if errors else ["None."]),
        "",
    ]
    (OUT / "translation-completeness-report.md").write_text("\n".join(report), encoding="utf-8")
    if errors:
        raise SystemExit("Completeness audit failed:\n- " + "\n- ".join(errors))
    print(f"PASS: {len(checks)} article pairs and {len(route_rows)} URL mappings verified.")


if __name__ == "__main__":
    main()
