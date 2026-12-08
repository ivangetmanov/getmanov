#!/usr/bin/env python3
"""Finish category-only localized evidence notes and stable entity labels."""
import importlib.util
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
GENERATOR = HERE / "localize_corpus.py"
spec = importlib.util.spec_from_file_location("e6localizer", GENERATOR)
localizer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(localizer)

EN_DATA = json.loads((ROOT / "src/data/session-saver-category-reference.json").read_text(encoding="utf-8"))
EN_COMPARE = (ROOT / "src/pages/tools/chatgpt-export-reference/compare/index.astro").read_text(encoding="utf-8")
OWNED = localizer.current_owned()


def exact_product_labels():
    labels = set()
    source_fm, _, _ = localizer.split_frontmatter(EN_COMPARE)
    for match in re.finditer(r'\bname:\s*"([^"]+)"[^\n]*?href:\s*"(/tools/session-saver/|/tools/chatgpt-export-reference/products/[^/]+/)', source_fm):
        labels.add(match.group(1))
    for match in re.finditer(r'\["([^"]+)",\s*"(/tools/session-saver/|/tools/chatgpt-export-reference/products/[^/]+/)"\]', source_fm):
        labels.add(match.group(1))
    labels.add("ChatGPT Session Saver")
    return labels


PRODUCT_LABELS = exact_product_labels()


def restore_product_labels(path: Path):
    text = path.read_text(encoding="utf-8")
    end = text.find("\n---\n", 4)
    if end < 0:
        return
    front = text[:end]
    body = text[end:]
    source_fm, _, _ = localizer.split_frontmatter(EN_COMPARE)
    originals = re.findall(r'\bname:\s*"([^"]+)"', source_fm)
    spans = list(re.finditer(r'\bname:\s*"([^"]+)"', front))
    replacements = []
    for ix, original in enumerate(originals[:len(spans)]):
        if original in PRODUCT_LABELS:
            match = spans[ix]
            replacements.append((match.start(1), match.end(1), original))
    for start, end_pos, value in reversed(replacements):
        front = front[:start] + value + front[end_pos:]
    text = front + body
    path.write_text(text, encoding="utf-8")


def finalize(locale: str):
    data_path = ROOT / f"src/data/session-saver-category-reference.{locale}.json"
    if data_path.relative_to(ROOT).as_posix() not in OWNED:
        raise RuntimeError(f"Unowned locale data file: {data_path}")
    data = json.loads(data_path.read_text(encoding="utf-8"))
    queue = localizer.Queue()
    for source_item, target_item in zip(EN_DATA.get("directory", []), data.get("directory", [])):
        for key in ("identity", "summary"):
            if target_item.get(key) == source_item.get(key):
                target_item[key] = queue.add(source_item[key])
    if queue.values:
        translator = localizer.LocalTranslator(locale)
        translated = queue.translate(translator)
        data = localizer.render_data(data, translated)
        data_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    methodology = ROOT / "src/pages" / locale / "tools/chatgpt-export-reference/methodology/index.astro"
    if methodology.exists():
        if methodology.relative_to(ROOT).as_posix() not in OWNED:
            raise RuntimeError(f"Unowned locale methodology page: {methodology}")
        text = methodology.read_text(encoding="utf-8")
        pattern = r'reference\.sources\.filter\(\(source\) => source\.kind\.includes\("[^"]+"\) \|\| source\.kind\.includes\("[^"]+"\)\)'
        stable_filter = 'reference.sources.filter((source) => source.id.startsWith("OAI-") || source.id.endsWith("-STORE"))'
        if stable_filter not in text:
            text, count = re.subn(pattern, stable_filter, text, count=1)
            if count != 1:
                raise RuntimeError(f"Could not replace translated source-kind filter in {methodology}")
        text = text.replace('"@type": "CollectionPage"', '"@type": "WebPage"', 1)
        methodology.write_text(text, encoding="utf-8")

    compare = ROOT / "src/pages" / locale / "tools/chatgpt-export-reference/compare/index.astro"
    if compare.exists():
        if compare.relative_to(ROOT).as_posix() not in OWNED:
            raise RuntimeError(f"Unowned locale comparison page: {compare}")
        restore_product_labels(compare)
        text = compare.read_text(encoding="utf-8").replace('"@type": "CollectionPage"', '"@type": "WebPage"', 1)
        compare.write_text(text, encoding="utf-8")
    overview = ROOT / "src/pages" / locale / "tools/chatgpt-export-reference/index.astro"
    if overview.exists():
        text = overview.read_text(encoding="utf-8")
        if text.count('"@type": "CollectionPage"') != 1:
            raise RuntimeError(f"Expected one CollectionPage schema in {overview}")


def main():
    # Exact product title/publisher strings remain protected whenever scripts are rerun.
    localizer.BRANDS.extend(p["title"] for p in EN_DATA["profiles"] if p["type"] == "product")
    localizer.BRANDS.extend(p["publisher"] for p in EN_DATA["profiles"] if p.get("publisher"))
    localizer.BRANDS.extend(item["name"] for item in EN_DATA.get("directory", []))
    for locale in localizer.LOCALES:
        finalize(locale)
    print("Category evidence notes, stable source filters, schemas, and exact product labels finalized.")


if __name__ == "__main__":
    main()
