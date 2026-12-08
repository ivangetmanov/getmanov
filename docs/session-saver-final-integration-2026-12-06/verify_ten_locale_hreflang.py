#!/usr/bin/env python3
"""Verify all 440 Session Saver resource URLs and reciprocal hreflang in one build."""
import csv
import json
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
ORIGIN = "https://getmanov.com"
LOCALES = (
    ("en", "en", ""),
    ("de", "de", "de"),
    ("es", "es", "es"),
    ("fr", "fr", "fr"),
    ("it", "it", "it"),
    ("ja", "ja", "ja"),
    ("ko", "ko", "ko"),
    ("pt-br", "pt-BR", "pt-br"),
    ("ru", "ru", "ru"),
    ("zh-hans", "zh-Hans", "zh-hans"),
)
ARTICLES = tuple(sorted(
    p.parent.name for p in (ROOT / "src/pages/notes").glob("*/index.md")
    if p.parent.name not in {"b2b-seo-guides-postmortem", "llm-visible-research"}
))
REFERENCE = json.loads((ROOT / "src/data/session-saver-category-reference.json").read_text(encoding="utf-8"))


class HeadParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.lang = None
        self.canonicals = []
        self.alternates = {}
        self.title = ""
        self.in_title = False
        self.description = None
        self.og_locale = None
        self.jsonld = []
        self.in_jsonld = False
        self.jsonld_parts = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title":
            self.in_title = True
        elif tag == "link":
            rel = set((a.get("rel") or "").lower().split())
            if "canonical" in rel and a.get("href"):
                self.canonicals.append(a["href"])
            if "alternate" in rel and a.get("hreflang") and a.get("href"):
                self.alternates[a["hreflang"]] = a["href"]
        elif tag == "meta":
            if a.get("name", "").lower() == "description":
                self.description = a.get("content")
            elif a.get("property", "").lower() == "og:locale":
                self.og_locale = a.get("content")
        elif tag == "script" and a.get("type", "").lower() == "application/ld+json":
            self.in_jsonld = True
            self.jsonld_parts = []

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag == "script" and self.in_jsonld:
            self.jsonld.append("".join(self.jsonld_parts))
            self.in_jsonld = False
            self.jsonld_parts = []

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.in_jsonld:
            self.jsonld_parts.append(data)


def base_routes():
    routes = [f"/notes/{slug}/" for slug in ARTICLES]
    routes.extend((
        "/tools/session-saver/",
        "/tools/chatgpt-export-reference/",
        "/tools/chatgpt-export-reference/compare/",
        "/tools/chatgpt-export-reference/methodology/",
    ))
    for profile in REFERENCE["profiles"]:
        plural = "products" if profile["type"] == "product" else "methods"
        routes.append(f"/tools/chatgpt-export-reference/{plural}/{profile['slug']}/")
    if len(routes) != 44 or len(set(routes)) != 44:
        raise SystemExit(f"Expected 44 distinct English resource routes; found {len(routes)}.")
    return routes


def locale_route(locale, prefix, route):
    return route if locale == "en" else f"/{prefix}{route}"


def built_file(build_dir, route):
    return build_dir / route.strip("/") / "index.html"


def collect_languages(node, found=None):
    found = found if found is not None else set()
    if isinstance(node, list):
        for item in node:
            collect_languages(item, found)
    elif isinstance(node, dict):
        if node.get("inLanguage"):
            language = node["inLanguage"]
            if isinstance(language, list):
                found.update(str(item) for item in language)
            else:
                found.add(str(language))
        for value in node.values():
            collect_languages(value, found)
    return found


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: verify_ten_locale_hreflang.py BUILD_DIRECTORY")
    build_dir = Path(sys.argv[1]).resolve()
    routes = base_routes()
    rows, errors = [], []
    sitemap_text = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in build_dir.rglob("*.xml"))
    open_graph = {
        "en": "en_US", "de": "de_DE", "es": "es_ES", "fr": "fr_FR", "it": "it_IT",
        "ja": "ja_JP", "ko": "ko_KR", "pt-BR": "pt_BR", "ru": "ru_RU", "zh-Hans": "zh_CN",
    }
    expected_languages = {hreflang for _, hreflang, _ in LOCALES} | {"x-default"}
    for english_route in routes:
        expected_urls = {
            hreflang: ORIGIN + locale_route(locale, prefix, english_route)
            for locale, hreflang, prefix in LOCALES
        }
        expected_urls["x-default"] = ORIGIN + english_route
        for locale, hreflang, prefix in LOCALES:
            route = locale_route(locale, prefix, english_route)
            path = built_file(build_dir, route)
            if not path.is_file():
                errors.append(f"Missing build page: {route}")
                continue
            parser = HeadParser()
            parser.feed(path.read_text(encoding="utf-8", errors="replace"))
            initial_error_count = len(errors)
            expected_lang = hreflang
            if parser.lang != expected_lang:
                errors.append(f"{route}: lang={parser.lang!r}, expected {expected_lang!r}")
            if parser.canonicals != [ORIGIN + route]:
                errors.append(f"{route}: canonical targets {parser.canonicals!r}")
            if not parser.title.strip():
                errors.append(f"{route}: missing document title")
            if not parser.description or not parser.description.strip():
                errors.append(f"{route}: missing meta description")
            if parser.og_locale != open_graph[hreflang]:
                errors.append(f"{route}: og:locale={parser.og_locale!r}, expected {open_graph[hreflang]!r}")
            schema_languages = set()
            for raw_schema in parser.jsonld:
                try:
                    schema_languages.update(collect_languages(json.loads(raw_schema)))
                except json.JSONDecodeError:
                    errors.append(f"{route}: invalid JSON-LD")
            if hreflang not in schema_languages:
                errors.append(f"{route}: JSON-LD lacks inLanguage={hreflang!r}")
            if ORIGIN + route not in sitemap_text:
                errors.append(f"{route}: missing from sitemap XML")
            if set(parser.alternates) != expected_languages:
                errors.append(f"{route}: hreflang set {sorted(parser.alternates)!r}")
            for alt_language, expected_url in expected_urls.items():
                actual = parser.alternates.get(alt_language)
                if actual != expected_url:
                    errors.append(f"{route}: {alt_language} alternate {actual!r}; expected {expected_url!r}")
            rows.append((locale, english_route, route, str(path.relative_to(build_dir)), parser.lang,
                         parser.canonicals[0] if parser.canonicals else "", len(parser.alternates),
                         "PASS" if len(errors) == initial_error_count else "CHECK"))
    inventory = OUT / "combined-locale-route-inventory.csv"
    with inventory.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(("locale", "english_route", "localized_route", "built_file", "html_lang", "canonical", "hreflang_count", "status"))
        writer.writerows(rows)
    if len(rows) != 440:
        errors.append(f"Expected 440 built resource pages; inspected {len(rows)}.")
    if errors:
        print(f"FAIL: {len(errors)} issues across {len(rows)} resources; inventory: {inventory}")
        for error in errors[:100]:
            print(f"- {error}")
        raise SystemExit(1)
    print(f"PASS: {len(routes)} equivalent routes x {len(LOCALES)} languages = {len(rows)} pages; HTML lang, title, description, Open Graph locale, JSON-LD language, self canonicals, ten-way hreflang, and sitemap inclusion verified.")
    print(f"Route inventory: {inventory}")


if __name__ == "__main__":
    main()
