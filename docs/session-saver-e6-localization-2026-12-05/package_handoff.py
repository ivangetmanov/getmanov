#!/usr/bin/env python3
"""Package only E6-owned locale files and research artifacts."""
import hashlib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ARTIFACTS = ROOT / "docs/session-saver-e6-localization-2026-12-05"
MANIFEST = ARTIFACTS / "generated-files.txt"
ARCHIVE = ROOT / "docs/session-saver-e6-localization-2026-12-05.zip"
EXCLUDED_ARTIFACTS = {
    "localize_corpus.py",
    "repair_translation_cache.py",
    "finalize_locale_data.py",
    "numeric-integrity-fallbacks.json",
    "numeric-integrity-corrections.json",
}


def main():
    if not MANIFEST.exists():
        raise SystemExit("No generated-files.txt ownership manifest; localization is incomplete.")
    paths = {
        ROOT / item
        for item in MANIFEST.read_text(encoding="utf-8").splitlines()
        if item.strip() and Path(item).name not in EXCLUDED_ARTIFACTS
    }
    for item in ARTIFACTS.iterdir():
        if item.is_file() and item.name != ARCHIVE.name and item.name not in EXCLUDED_ARTIFACTS:
            paths.add(item)
    missing = [path for path in paths if not path.is_file()]
    if missing:
        raise SystemExit("Missing handoff files:\n" + "\n".join(str(path) for path in missing))
    if any("pet-sitting" in path.as_posix() or "b2b-seo" in path.as_posix() for path in paths):
        raise SystemExit("Excluded material detected in handoff file set.")
    with zipfile.ZipFile(ARCHIVE, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=7) as zf:
        for file in sorted(paths):
            zf.write(file, file.relative_to(ROOT).as_posix())
    with zipfile.ZipFile(ARCHIVE) as zf:
        names = zf.namelist()
        if len(names) != len(set(names)):
            raise SystemExit("Duplicate archive member paths.")
        for name in names:
            archived = zf.read(name)
            source = (ROOT / name).read_bytes()
            if hashlib.sha256(archived).digest() != hashlib.sha256(source).digest():
                raise SystemExit(f"Archive content mismatch: {name}")
    print(f"Created {ARCHIVE.relative_to(ROOT)} with {len(paths)} files ({ARCHIVE.stat().st_size:,} bytes).")


if __name__ == "__main__":
    main()
