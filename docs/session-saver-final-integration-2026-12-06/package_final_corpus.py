#!/usr/bin/env python3
"""Package the integrated ten-language Session Saver corpus and verification evidence."""
import csv
import hashlib
import shutil
import tempfile
import zipfile
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS = Path(__file__).resolve().parent
BUILD = Path("/tmp/session-saver-final-integration-20261206-final2")
ZIP_PATH = DOCS / "session-saver-final-localization-corpus-2026-12-06.zip"
LOCALES = ("en", "de", "es", "fr", "it", "ja", "ko", "pt-br", "ru", "zh-hans")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source_paths(locale, route):
    prefix = "" if locale == "en" else locale + "/"
    if locale != "en":
        route = route.removeprefix(f"/{locale}")
    data = Path("src/data/session-saver-category-reference.json")
    if locale != "en":
        data = Path(f"src/data/session-saver-category-reference.{locale}.json")
    if route.startswith("/notes/"):
        return [Path("src/pages") / prefix / route.strip("/") / "index.md"]
    if route == "/tools/session-saver/":
        return [Path("src/pages") / prefix / "tools/session-saver/index.astro"]
    if route == "/tools/chatgpt-export-reference/":
        return [Path("src/pages") / prefix / "tools/chatgpt-export-reference/index.astro", data]
    if route == "/tools/chatgpt-export-reference/compare/":
        return [Path("src/pages") / prefix / "tools/chatgpt-export-reference/compare/index.astro", data]
    if route == "/tools/chatgpt-export-reference/methodology/":
        return [Path("src/pages") / prefix / "tools/chatgpt-export-reference/methodology/index.astro", data]
    if "/products/" in route:
        return [Path("src/pages") / prefix / "tools/chatgpt-export-reference/products/[slug].astro", data]
    if "/methods/" in route:
        return [Path("src/pages") / prefix / "tools/chatgpt-export-reference/methods/[slug].astro", data]
    raise ValueError(f"No source mapping for {locale} {route}")


def combined_hash(paths):
    h = hashlib.sha256()
    for path in sorted(paths):
        h.update(path.as_posix().encode("utf-8"))
        h.update(b"\0")
        h.update(sha(ROOT / path).encode("ascii"))
        h.update(b"\n")
    return h.hexdigest()


class AssetParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.assets = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ("src", "href"):
            value = attrs.get(key, "")
            if value.startswith("/"):
                self.assets.add(value.split("?", 1)[0].split("#", 1)[0])
        for item in attrs.get("srcset", "").split(","):
            value = item.strip().split(" ", 1)[0]
            if value.startswith("/"):
                self.assets.add(value.split("?", 1)[0].split("#", 1)[0])


def main():
    if not BUILD.is_dir():
        raise SystemExit(f"Build directory is missing: {BUILD}")
    inventory_path = DOCS / "combined-locale-route-inventory.csv"
    with inventory_path.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 440:
        raise SystemExit(f"Expected 440 built routes, found {len(rows)}")

    with tempfile.TemporaryDirectory(prefix="session-saver-final-package-") as temp:
        stage = Path(temp)
        source_root = stage / "implementation"
        rendered_root = stage / "rendered"
        asset_urls = set()
        map_rows = []
        url_rows = []
        source_copy_count = 0

        for row in rows:
            locale = row["locale"]
            english_route = row["english_route"]
            route = row["localized_route"]
            built = BUILD / row["built_file"]
            if not built.is_file():
                raise SystemExit(f"Missing rendered resource: {built}")
            target = rendered_root / "site" / route.strip("/") / "index.html"
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(built, target)
            parser = AssetParser()
            parser.feed(built.read_text(encoding="utf-8", errors="replace"))
            asset_urls.update(parser.assets)

            localized_sources = source_paths(locale, route)
            english_sources = source_paths("en", english_route)
            for source in set(localized_sources + english_sources):
                if not (ROOT / source).is_file():
                    raise SystemExit(f"Missing source file: {source}")
            for source in localized_sources:
                out = source_root / source
                out.parent.mkdir(parents=True, exist_ok=True)
                if not out.exists():
                    shutil.copy2(ROOT / source, out)
                    source_copy_count += 1
            if locale != "en":
                url_rows.append((locale, english_route, route))
                map_rows.append((
                    locale, english_route, route,
                    ";".join(p.as_posix() for p in english_sources), combined_hash(english_sources),
                    ";".join(p.as_posix() for p in localized_sources), combined_hash(localized_sources),
                ))

        # Include shared English privacy-policy source for the explicit fallback used by localized product pages.
        privacy = Path("src/pages/tools/session-saver/privacy-policy/index.astro")
        if (ROOT / privacy).is_file():
            dest = source_root / privacy
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / privacy, dest)
            source_copy_count += 1

        copied_assets = 0
        for url in sorted(asset_urls):
            if url.startswith("//") or url.endswith(".xml"):
                continue
            candidate = BUILD / url.lstrip("/")
            if candidate.is_file() and candidate.suffix.lower() not in {".html", ".xml"}:
                target = rendered_root / "site" / url.lstrip("/")
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(candidate, target)
                copied_assets += 1

        url_inventory_path = DOCS / "english-to-localized-url-inventory.csv"
        with url_inventory_path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(("locale", "english_route", "localized_route"))
            writer.writerows(url_rows)
        shutil.copy2(url_inventory_path, stage / url_inventory_path.name)
        source_map_path = DOCS / "source-revision-mapping.csv"
        with source_map_path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(("locale", "english_route", "localized_route", "english_source_files", "english_sources_sha256", "localized_source_files", "localized_sources_sha256"))
            writer.writerows(map_rows)
        shutil.copy2(source_map_path, stage / source_map_path.name)

        verification_files = (
            "combined-locale-route-inventory.csv",
            "verify_ten_locale_hreflang.py",
            "package_final_corpus.py",
            "integration-report.md",
        )
        for name in verification_files:
            source = DOCS / name
            if source.is_file():
                shutil.copy2(source, stage / name)

        # Preserve latest E5/E6/E7 review/provenance documents, omitting code, caches, and package ZIPs.
        provenance_roots = (
            ROOT / "docs/session-saver-full-localization-e5-2026-12-05",
            ROOT / "docs/session-saver-e6-localization-2026-12-05",
            ROOT / "docs/session-saver-localization-e7-2026-12-05",
        )
        for provenance_root in provenance_roots:
            if not provenance_root.is_dir():
                continue
            for source in provenance_root.rglob("*"):
                if not source.is_file() or source.suffix.lower() not in {".md", ".csv", ".json"}:
                    continue
                if "__pycache__" in source.parts:
                    continue
                relative = source.relative_to(ROOT / "docs")
                dest = stage / "upstream-review-records" / relative
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, dest)

        readme = stage / "README.md"
        readme.write_text(
            "# Session Saver ten-language localization corpus\n\n"
            "Integrated source and rendered output for 44 Session Saver resources in ten languages: English, German, Spanish, French, Italian, Japanese, Korean, Brazilian Portuguese, Russian, and Simplified Chinese. This is 440 rendered routes total, including 396 localized counterparts.\n\n"
            "`implementation/` contains the scoped source pages and locale-specific category data. The rendered pages rely on the repository's shared E4 layouts and localization helpers; those shared files were not duplicated or modified here. `rendered/site/` contains the 440 scoped HTML resources and their directly referenced local static assets. The URL and revision inventories, integration report, verifier, and E5/E6/E7 editorial records are included.\n\n"
            "The rendered output was built from the shared project build and verified against its sitemap. Unrelated Pet Sitting and case-study page HTML is excluded. No E8 benchmark results are represented as measured evidence. The archive is a private review artifact and is not a deployment or publication.\n",
            encoding="utf-8",
        )

        ZIP_PATH.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=7) as archive:
            for source in sorted(stage.rglob("*")):
                if source.is_file():
                    archive.write(source, source.relative_to(stage).as_posix())

    print(f"ZIP: {ZIP_PATH}")
    print(f"Routes: {len(rows)}; localized counterparts: {len(url_rows)}; localized source files copied: {source_copy_count}; direct assets: {copied_assets}")
    print(f"SHA-256: {sha(ZIP_PATH)}")


if __name__ == "__main__":
    main()
