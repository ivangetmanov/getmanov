#!/usr/bin/env python3
"""Generate E6 locale counterparts from the integrated English source corpus.

Translation runs locally with preinstalled Argos Translate models. Generated
files are guarded by an ownership manifest; an unknown preexisting file is
never overwritten.
"""
from __future__ import annotations

import csv
import collections
import hashlib
import json
import os
import re
import sys
from threading import Lock
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ARTIFACTS = ROOT / "docs/session-saver-e6-localization-2026-12-05"
LOCALES = {
    "de": {"lang": "de", "name": "Deutsch", "tools": "Werkzeuge", "category": "ChatGPT-Exportreferenz", "compare": "Vergleich", "methodology": "Methodik", "product": "Produktreferenz", "method": "Methodenreferenz", "category_aria": "ChatGPT-Exportreferenz", "term_qa": "Fragen-und-Antworten-Paare", "term_export": "Export", "term_conversation": "Unterhaltung", "term_extension": "Browser-Erweiterung", "term_account": "Konto"},
    "fr": {"lang": "fr", "name": "Français", "tools": "Outils", "category": "Référence sur l’exportation ChatGPT", "compare": "Comparaison", "methodology": "Méthodologie", "product": "Fiche produit", "method": "Fiche méthode", "category_aria": "Référence sur l’exportation ChatGPT", "term_qa": "paires question-réponse", "term_export": "exportation", "term_conversation": "conversation", "term_extension": "extension de navigateur", "term_account": "compte"},
    "it": {"lang": "it", "name": "Italiano", "tools": "Strumenti", "category": "Riferimento per l’esportazione di ChatGPT", "compare": "Confronto", "methodology": "Metodo", "product": "Scheda prodotto", "method": "Scheda metodo", "category_aria": "Riferimento per l’esportazione di ChatGPT", "term_qa": "coppie domanda-risposta", "term_export": "esportazione", "term_conversation": "conversazione", "term_extension": "estensione per browser", "term_account": "account"},
}
NOTE_ROOT = ROOT / "src/pages/notes"
ARTICLE_SOURCES = sorted(p for p in NOTE_ROOT.glob("*/index.md") if p.parent.name not in {"b2b-seo-guides-postmortem", "llm-visible-research"})
PRODUCT_PAGE = ROOT / "src/pages/tools/session-saver/index.astro"
CATEGORY_ROOT = ROOT / "src/pages/tools/chatgpt-export-reference"
STATIC_CATEGORIES = [CATEGORY_ROOT / "index.astro", CATEGORY_ROOT / "compare/index.astro", CATEGORY_ROOT / "methodology/index.astro"]
CATEGORY_DATA = ROOT / "src/data/session-saver-category-reference.json"
MANIFEST = ARTIFACTS / "generated-files.txt"
MAPPING = ARTIFACTS / "english-to-localized-url-inventory.csv"
REPORT = ARTIFACTS / "translation-completeness-report.md"
REVISION = ARTIFACTS / "source-revision-mapping.csv"
ENGINE_ROOT = Path("/tmp/e6-argos")
PACKAGES = Path("/tmp/e6argos-data/argos-translate/packages")
CACHE_DIR = Path("/tmp/session-saver-e6-translation-cache")
MANUAL_OVERRIDES = {
    "de": {
        "src/pages/de/notes/writers-archive-chatgpt-brainstorming-sessions/index.md": {
            "ten headline options;": "zehn Überschriftenideen;",
        },
    },
    "fr": {
        "src/pages/fr/notes/export-chatgpt-chats-as-txt/index.md": {
            "Example filename:": "Exemple de nom de fichier :",
            "A messy TXT file usually becomes a messy PDF, DOCX, or HTML file.": "Un fichier TXT mal structuré devient généralement un fichier PDF, DOCX ou HTML mal structuré.",
        },
        "src/pages/fr/notes/export-long-chatgpt-chats/index.md": {
            "a polished PDF for formal sharing;": "un PDF soigné pour un partage formel ;",
        },
        "src/pages/fr/notes/export-single-chatgpt-conversation/index.md": {
            "a polished PDF for formal sharing;": "un PDF soigné pour un partage formel ;",
            "a polished PDF;": "un PDF soigné ;",
        },
    },
    "it": {},
}

BRANDS = [
    "ChatGPT Session Saver", "ChatGPT Exporter", "AI Chat Exporter", "AI Toolbox",
    "OpenAI", "ChatGPT", "Chrome Web Store", "Chrome", "Claude", "Gemini",
    "Grok", "Carry", "TXT", "JSON", "PDF", "Markdown", "CSV", "HTML",
    "ZIP", "Q&A", "FAQ", "R6", "R5", "R3", "E1", "E2", "E3", "E4",
    "v2.66", "v2.67", "2.66", "2.67", "Ivan Getmanov",
]
PROTECT_RE = re.compile(r"ZXQ(?!BRAND)[A-Z0-9]+QXZ|&(?:#\d+|#x[0-9A-Fa-f]+|[A-Za-z][A-Za-z0-9]+);|https?://[^\s)\]}>]+|`[^`]*`|<[^>]*>|\b(?:[A-Z]{2,6}-[A-Z0-9-]+|[a-f0-9]{32}|[a-p]{32})\b|\b\d+[.)](?=\s)|\*\*|__|~~|\*|_|\b[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+(?:/[^\s)\]}>]+)?|\b\d+(?:[.,:/%-]\d+)*(?:%|x)?\b")
WRITE_LOCK = Lock()
NUMERIC_RE = re.compile(r"\b\d+(?:[.,:/%-]\d+)*\b")


class LocalTranslator:
    def __init__(self, locale: str):
        sys.path.insert(0, str(ENGINE_ROOT))
        os.environ["ARGOS_PACKAGES_DIR"] = str(PACKAGES)
        import ctranslate2
        from argostranslate.package import Package
        folder = next(p for p in PACKAGES.iterdir() if json.loads((p / "metadata.json").read_text()).get("to_code") == locale)
        self.package = Package(folder)
        self.tokenizer = self.package.tokenizer
        self.model = ctranslate2.Translator(str(folder / "model"), device="cpu", inter_threads=4, intra_threads=1, compute_type="int8")
        self.locale = locale
        self.numeric_fallbacks: list[str] = []
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        self.cache_file = CACHE_DIR / f"{locale}.json"
        if self.cache_file.exists():
            try:
                self.cache: dict[str, str] = json.loads(self.cache_file.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                self.cache = {}
        else:
            self.cache = {}
        print(f"[{locale}] loaded local Argos model from {folder.name}", flush=True)

    def prepare(self, value: str) -> tuple[str, dict[str, str]]:
        protected: dict[str, str] = {}
        text = value.replace("lazy-loaded history", "older messages that load as you scroll").replace("lazy-loaded messages", "older messages that load as you scroll")
        # Protect exact product/technical names while leaving surrounding prose translatable.
        for i, brand in enumerate(sorted(BRANDS, key=len, reverse=True)):
            marker = f"ZXQBRAND{i:03d}QXZ"
            pattern = re.compile(re.escape(brand))
            if pattern.search(text):
                text = pattern.sub(marker, text)
                protected[marker] = brand
        def protect(match):
            marker = f"ZXQKEEP{len(protected):04d}QXZ"
            protected[marker] = match.group(0)
            return marker
        text = PROTECT_RE.sub(protect, text)
        return text, protected

    def unprepare(self, value: str, protected: dict[str, str]) -> str:
        for marker, original in protected.items():
            value = re.sub(re.escape(marker), lambda _: original, value, flags=re.I)
        return value

    def translate_many(self, values: list[str]) -> dict[str, str]:
        # Never send opaque tokens through NMT: sentencepiece models can rewrite
        # or drop them. Split around protected spans and translate only prose.
        protect_pattern = re.compile("(?:" + PROTECT_RE.pattern + "|" + "|".join(
            re.escape(brand) for brand in sorted(set(BRANDS), key=len, reverse=True)
        ) + ")")
        parts_by_value: dict[str, list[tuple[str, bool]]] = {}
        jobs: list[str] = []
        for value in dict.fromkeys(values):
            if value in self.cache:
                cached = self.cache[value]
                if NUMERIC_RE.findall(value) != NUMERIC_RE.findall(cached):
                    self.cache[value] = value
                    self.numeric_fallbacks.append(value)
                continue
            parts: list[tuple[str, bool]] = []
            cursor = 0
            for match in protect_pattern.finditer(value):
                if match.start() > cursor:
                    parts.append((value[cursor:match.start()], False))
                parts.append((match.group(0), True))
                cursor = match.end()
            if cursor < len(value):
                parts.append((value[cursor:], False))
            if not parts:
                parts = [(value, False)]
            normalized: list[tuple[str, bool]] = []
            for chunk, protected in parts:
                if protected:
                    normalized.append((chunk, True))
                    continue
                leading = re.match(r"[\s\W_]*", chunk).group(0)
                trailing = re.search(r"[\s\W_]*$", chunk).group(0)
                core = chunk[len(leading):len(chunk) - len(trailing) if trailing else len(chunk)]
                if core and re.search(r"[A-Za-z]", core):
                    normalized.append((leading, True)) if leading else None
                    normalized.append((core, False))
                    normalized.append((trailing, True)) if trailing else None
                    jobs.append(core)
                else:
                    normalized.append((chunk, True))
            parts_by_value[value] = normalized
        unique_jobs = list(dict.fromkeys(jobs))
        if not unique_jobs:
            for value, parts in parts_by_value.items():
                self.cache[value] = "".join(chunk for chunk, _ in parts)
            return {v: self.cache.get(v, v) for v in values}

        translations: dict[str, str] = {}
        batch_size = 48
        for start in range(0, len(unique_jobs), batch_size):
            batch = unique_jobs[start:start + batch_size]
            encoded = [self.tokenizer.encode(chunk) for chunk in batch]
            translated = self.model.translate_batch(encoded, max_batch_size=1, batch_type="tokens", beam_size=1, num_hypotheses=1, replace_unknowns=True)
            for chunk, result in zip(batch, translated):
                output = self.tokenizer.decode(result.hypotheses[0])
                if output.startswith(" "):
                    output = output[1:]
                translations[chunk] = output
            completed = 0
            for value, parts in parts_by_value.items():
                if all(protected or chunk in translations for chunk, protected in parts):
                    candidate = "".join(chunk if protected else translations[chunk] for chunk, protected in parts)
                    if NUMERIC_RE.findall(value) != NUMERIC_RE.findall(candidate):
                        candidate = value
                        self.numeric_fallbacks.append(value)
                    self.cache[value] = candidate
                    completed += 1
            # Atomic checkpoints keep completed full strings if interrupted.
            checkpoint = self.cache_file.with_suffix(".tmp")
            checkpoint.write_text(json.dumps(self.cache, ensure_ascii=False), encoding="utf-8")
            checkpoint.replace(self.cache_file)
            if start == 0 or (start // batch_size + 1) % 25 == 0:
                print(f"[{self.locale}] translated {min(start + batch_size, len(unique_jobs)):,}/{len(unique_jobs):,} text segments; {completed:,} source strings ready", flush=True)
        for value, parts in parts_by_value.items():
            if value not in self.cache:
                candidate = "".join(chunk if protected else translations[chunk] for chunk, protected in parts)
                if NUMERIC_RE.findall(value) != NUMERIC_RE.findall(candidate):
                    candidate = value
                    self.numeric_fallbacks.append(value)
                self.cache[value] = candidate
        checkpoint = self.cache_file.with_suffix(".tmp")
        checkpoint.write_text(json.dumps(self.cache, ensure_ascii=False), encoding="utf-8")
        checkpoint.replace(self.cache_file)
        return {v: self.cache.get(v, v) for v in values}


def translate_text(translator: LocalTranslator, value: str) -> str:
    """Translate a string, chunking long field values at sentence boundaries."""
    if len(value) <= 1300:
        return translator.translate_many([value])[value]
    chunks = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(])", value)
    groups: list[str] = []
    current = ""
    for chunk in chunks:
        if current and len(current) + len(chunk) > 1100:
            groups.append(current)
            current = ""
        current += (" " if current else "") + chunk
    if current:
        groups.append(current)
    result = translator.translate_many(groups)
    return " ".join(result[group] for group in groups)


def hash_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def current_owned() -> set[str]:
    if not MANIFEST.exists():
        return set()
    return set(MANIFEST.read_text().splitlines())


def write_owned(path: Path, content: str, owned: set[str]) -> None:
    rel = path.relative_to(ROOT).as_posix()
    with WRITE_LOCK:
        if path.exists() and rel not in owned:
            raise RuntimeError(f"Refusing to overwrite unowned file: {rel}")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        owned.add(rel)
        MANIFEST.write_text("\n".join(sorted(owned)) + "\n", encoding="utf-8")


def split_frontmatter(text: str) -> tuple[str, str, str]:
    if not text.startswith("---\n"):
        raise ValueError("Expected YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError("Unclosed frontmatter")
    return text[:end + 1], text[end + 5:], text[end + 1:end + 4]


class Queue:
    """Stage exact source strings, translate once in batches, then restore them."""
    def __init__(self):
        self.values: list[str] = []
        self.fragments: dict[str, str] = {}

    def add(self, value: str) -> str:
        if not value.strip() or not re.search(r"[A-Za-z]", value):
            return value
        if len(value) > 1300:
            sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(])", value)
            chunks = []
            for sentence in sentences:
                if len(sentence) <= 1100:
                    chunks.append(sentence)
                    continue
                words = sentence.split()
                part = ""
                for word in words:
                    if part and len(part) + len(word) + 1 > 1000:
                        chunks.append(part)
                        part = ""
                    part += (" " if part else "") + word
                if part:
                    chunks.append(part)
            output = []
            current = ""
            for chunk in chunks:
                if current and len(current) + len(chunk) > 1100:
                    output.append(self.add(current))
                    current = ""
                current += (" " if current else "") + chunk
            if current:
                output.append(self.add(current))
            return " ".join(output)
        token = f"ZXQTEXT{len(self.values):07d}QXZ"
        self.values.append(value)
        return token

    def protect(self, value: str) -> str:
        token = f"ZXQFRAG{len(self.fragments):07d}QXZ"
        self.fragments[token] = value
        return token

    def translate(self, translator: LocalTranslator) -> dict[str, str]:
        results = translator.translate_many(self.values)
        translated = {f"ZXQTEXT{i:07d}QXZ": results[value] for i, value in enumerate(self.values)}
        translated.update(self.fragments)
        return translated


def render_tokens(text: str, translations: dict[str, str]) -> str:
    pattern = re.compile(r"ZXQ(?:TEXT|FRAG)\d{7}QXZ")
    for _ in range(8):
        updated = pattern.sub(lambda m: translations.get(m.group(0), m.group(0)), text)
        if updated == text:
            break
        text = updated
    return text


def render_data(value, translations):
    if isinstance(value, str):
        return render_tokens(value, translations)
    if isinstance(value, list):
        return [render_data(item, translations) for item in value]
    if isinstance(value, dict):
        return {key: render_data(item, translations) for key, item in value.items()}
    return value


def localize_paths(text: str, locale: str, profile_slugs: set[str], method_slugs: set[str], note_slugs: set[str]) -> str:
    paths = {
        "/tools/session-saver/": f"/{locale}/tools/session-saver/",
        "/tools/chatgpt-export-reference/compare/": f"/{locale}/tools/chatgpt-export-reference/compare/",
        "/tools/chatgpt-export-reference/methodology/": f"/{locale}/tools/chatgpt-export-reference/methodology/",
        "/tools/chatgpt-export-reference/": f"/{locale}/tools/chatgpt-export-reference/",
    }
    for slug in sorted(profile_slugs, key=len, reverse=True):
        paths[f"/tools/chatgpt-export-reference/products/{slug}/"] = f"/{locale}/tools/chatgpt-export-reference/products/{slug}/"
    for slug in sorted(method_slugs, key=len, reverse=True):
        paths[f"/tools/chatgpt-export-reference/methods/{slug}/"] = f"/{locale}/tools/chatgpt-export-reference/methods/{slug}/"
    for slug in sorted(note_slugs, key=len, reverse=True):
        paths[f"/notes/{slug}/"] = f"/{locale}/notes/{slug}/"
    assets = {}
    def protect_asset(match):
        token = f"ZXQASSET{len(assets):05d}QXZ"
        assets[token] = match.group(0)
        return token
    text = re.sub(r"/images/[^\s\"')}>]+", protect_asset, text)
    alternatives = "|".join(re.escape(source) for source in sorted(paths, key=len, reverse=True))
    pattern = re.compile(r"(?<!/" + re.escape(locale) + r")(?:" + alternatives + r")(?=[?#\s\"\'<>),.;}|]|$)")
    text = pattern.sub(lambda match: paths[match.group(0)], text)
    for token, asset in assets.items():
        text = text.replace(token, asset)
    return text


def queue_yaml(text: str, queue: Queue) -> str:
    """Translate reader-facing YAML scalar values, retaining all other metadata."""
    out = []
    active_key = None
    for line in text.splitlines(keepends=True):
        key_match = re.match(r"^(\s*-?\s*)(title|description|question|answer|alt):\s*(.*?)(\r?\n)?$", line)
        if key_match:
            prefix, key, value, ending = key_match.groups()
            ending = ending or ""
            active_key = key
            quoted = re.match(r"^(['\"])(.*)\1$", value)
            if quoted:
                quote, text_value = quoted.groups()
                value = quote + queue.add(text_value) + quote
            elif value:
                value = queue.add(value)
            out.append(prefix + key + ": " + value + ending)
        elif active_key == "answer" and line.startswith("    ") and line.strip():
            out.append(queue.add(line.strip()) + ("\n" if line.endswith("\n") else ""))
        else:
            active_key = None
            out.append(line)
    return "".join(out)


def queue_markdown_body(text: str, queue: Queue) -> str:
    """Translate Markdown prose, headings, tables and image labels without touching code/URLs."""
    blocks = re.split(r"(```[\s\S]*?```|~~~[\s\S]*?~~~)", text)
    for i in range(0, len(blocks), 2):
        block = blocks[i]
        # Keep Markdown destinations exact while translating their visible labels.
        def protect_link(match):
            image_marker, label, destination = match.groups()
            label_token = queue.add(label)
            return queue.protect(f"{image_marker}[{label_token}]({destination})")
        block = re.sub(r"(!?)\[([^\]]+)\]\(([^)]+)\)", protect_link, block)
        # Image alt labels and selected accessibility attributes are reader-facing.
        def attr(match):
            return match.group(1) + "=" + match.group(2) + queue.add(match.group(3)) + match.group(2)
        block = re.sub(r"\b(alt|title|aria-label)=(['\"])(.*?)\2", attr, block, flags=re.I)
        lines = block.splitlines(keepends=True)
        for j, line in enumerate(lines):
            newline = "\n" if line.endswith("\n") else ""
            raw = line[:-1] if newline else line
            if not raw.strip() or raw.lstrip().startswith("<!--"):
                continue
            # Keep headings, list markers, blockquotes, and table pipes exactly placed.
            prefix_match = re.match(r"^(\s*(?:#{1,6}\s+|>\s?|(?:[-*+]\s+)|(?:\d+[.)]\s+)))", raw)
            prefix = prefix_match.group(1) if prefix_match else ""
            content = raw[len(prefix):]
            if "|" in content:
                cells = content.split("|")
                lines[j] = prefix + "|".join(queue.add(cell) if cell.strip() not in {"", "---", ":---", "---:"} else cell for cell in cells) + newline
            else:
                lines[j] = prefix + queue.add(content) + newline
        blocks[i] = "".join(lines)
    return "".join(blocks)


def queue_astro_markup(text: str, queue: Queue) -> str:
    """Translate Astro literal frontmatter strings and visible markup text."""
    # Frontmatter string constants hold FAQ content, cards, tables, and metadata.
    def js_string(match):
        quote, value = match.group(1), match.group(2)
        if "${" in value or len(value.strip()) < 14 or not re.search(r"\s", value):
            return match.group(0)
        return quote + queue.add(value) + quote
    text = re.sub(r"([\"'`])((?:\\.|(?!\1)[\s\S])*?)\1", js_string, text)

    # Translate alt/title/description/aria-label literals while leaving the tag itself intact.
    def attr(match):
        name, quote, value = match.groups()
        if re.fullmatch(r"ZXQTEXT\d{7}QXZ", value):
            return match.group(0)
        if len(value.strip()) < 4 or value.startswith("/") or value.startswith("http"):
            return match.group(0)
        return f"{name}={quote}{queue.add(value)}{quote}"
    text = re.sub(r"\b(alt|title|description|aria-label)=(['\"])(.*?)\2", attr, text, flags=re.I)

    # Keep all executable Astro frontmatter byte-for-byte except for translated
    # string and attribute placeholders. Only visible markup is scanned below.
    prefix = ""
    if text.startswith("---\n"):
        frontmatter, text, _ = split_frontmatter(text)
        prefix = frontmatter + "---\n"

    # Traverse markup; keep tags, Astro expressions, style and script blocks opaque.
    out = []
    i = 0
    start = 0
    while i < len(text):
        if text.startswith("<style", i) or text.startswith("<script", i):
            if start < i:
                out.append(queue.add(text[start:i]))
            close_tag = "</style>" if text.startswith("<style", i) else "</script>"
            end = text.find(close_tag, i)
            if end < 0:
                out.append(text[i:])
                return prefix + "".join(out)
            end += len(close_tag)
            out.append(queue.protect(text[i:end]))
            i = start = end
            continue
        if text[i] == "<":
            if start < i:
                out.append(queue.add(text[start:i]))
            end = text.find(">", i + 1)
            if end < 0:
                i += 1
                continue
            out.append(queue.protect(text[i:end + 1]))
            i = start = end + 1
            continue
        if text[i] == "{":
            if start < i:
                out.append(queue.add(text[start:i]))
            depth, quote, escape = 1, None, False
            j = i + 1
            while j < len(text) and depth:
                c = text[j]
                if quote:
                    if escape: escape = False
                    elif c == "\\": escape = True
                    elif c == quote: quote = None
                elif c in "\"'`": quote = c
                elif c == "{": depth += 1
                elif c == "}": depth -= 1
                j += 1
            out.append(queue.protect(text[i:j]))
            i = start = j
            continue
        i += 1
    if start < len(text):
        out.append(queue.add(text[start:]))
    return prefix + "".join(out)


def add_locale_frontmatter(frontmatter: str, locale: str, canonical: str, layout: str, source_modified: str | None = None) -> str:
    fm = re.sub(r"^layout:.*$", f"layout: {layout}", frontmatter, flags=re.M)
    fm = re.sub(r"^canonical:.*$", f'canonical: "{canonical}"', fm, flags=re.M)
    fm = re.sub(r"^locale:.*\n", "", fm, flags=re.M)
    fm = re.sub(r"^sourceModified:.*\n", "", fm, flags=re.M)
    suffix = f'locale: {locale}\n'
    if source_modified:
        suffix += f'sourceModified: "{source_modified}"\n'
    return fm.rstrip("\n") + "\n" + suffix + "---\n"


def translated_data(source: dict, queue: Queue) -> dict:
    result = json.loads(json.dumps(source))
    for key in ("disclosure", "evidenceBoundary"):
        result[key] = queue.add(source[key])
    for ix, profile in enumerate(source["profiles"]):
        target = result["profiles"][ix]
        for key, value in profile.items():
            if key in {"slug", "type", "storeId", "sourceIds", "publisher"}:
                continue
            if key == "title" and profile["type"] == "product":
                continue  # exact product identity is retained
            if isinstance(value, str):
                target[key] = queue.add(value)
            elif key == "fit":
                target[key] = [queue.add(item) for item in value]
            elif key == "limits":
                target[key] = [queue.add(item) for item in value]
            elif key == "facts":
                target[key] = [{**fact, "label": queue.add(fact["label"]), "value": queue.add(fact["value"]), "evidence": queue.add(fact["evidence"])} for fact in value]
    for ix, source_item in enumerate(source["sources"]):
        target = result["sources"][ix]
        for key in ("title", "kind"):
            target[key] = queue.add(source_item[key])
    # Preserve directory entity names as labels while localizing the evidence notes.
    for ix, item in enumerate(source.get("directory", [])):
        result["directory"][ix]["identity"] = queue.add(item["identity"])
        result["directory"][ix]["summary"] = queue.add(item["summary"])
    return result


def relative_import(from_file: Path, target_file: Path) -> str:
    rel = os.path.relpath(target_file, from_file.parent).replace(os.sep, "/")
    return rel if rel.startswith(".") else "./" + rel


def add_static_schema(source: str, locale: str, page_kind: str) -> str:
    l = LOCALES[locale]
    canonical = f"/{locale}/tools/chatgpt-export-reference/"
    if page_kind == "compare":
        canonical += "compare/"
    elif page_kind == "methodology":
        canonical += "methodology/"
    labels = {
        "de": {"overview": "ChatGPT-Exportreferenz: Tools, native Methoden und Unterschiede", "compare": "ChatGPT-Exportmethoden vergleichen", "methodology": "Methodik der ChatGPT-Exportreferenz"},
        "fr": {"overview": "Référence sur l’exportation ChatGPT : outils, méthodes natives et différences", "compare": "Comparer les méthodes d’exportation ChatGPT", "methodology": "Méthodologie de la référence sur l’exportation ChatGPT"},
        "it": {"overview": "Riferimento per l’esportazione di ChatGPT: strumenti, metodi nativi e differenze", "compare": "Confrontare i metodi di esportazione di ChatGPT", "methodology": "Metodo del riferimento per l’esportazione di ChatGPT"},
    }
    name = labels[locale][page_kind if page_kind in labels[locale] else "overview"]
    desc = {
        "de": "Quellenbasierter Überblick über ChatGPT-Exporttools und -methoden, ihren Umfang, Formate, Datenschutzhinweise und bekannte Grenzen.",
        "fr": "Guide sourcé des outils et méthodes d’exportation ChatGPT, de leur portée, de leurs formats, de leurs déclarations de confidentialité et de leurs limites connues.",
        "it": "Guida con fonti agli strumenti e ai metodi di esportazione di ChatGPT, con ambito, formati, dichiarazioni sulla privacy e limiti noti.",
    }[locale]
    schema = "\nconst structuredData = { \"@context\": \"https://schema.org\", \"@type\": \"CollectionPage\", name: " + json.dumps(name, ensure_ascii=False) + ", description: " + json.dumps(desc, ensure_ascii=False) + ", url: \"https://getmanov.com" + canonical + "\", inLanguage: " + json.dumps(locale) + " };\n"
    closing = source.find("\n---\n", 4)
    if closing < 0:
        raise ValueError("Static Astro frontmatter not found")
    source = source[:closing] + schema + source[closing:]
    # Add localized breadcrumbs and schema to the shared E4 component.
    source = source.replace("<CategoryReferenceLayout\n", "<CategoryReferenceLayout\n  structuredData={structuredData}\n  breadcrumbs={{ tools: " + json.dumps(l["tools"], ensure_ascii=False) + ", category: " + json.dumps(l["category"], ensure_ascii=False) + ", ariaLabel: " + json.dumps(l["category_aria"], ensure_ascii=False) + ", toolsHref: \"/tools/\", categoryHref: \"" + f"/{locale}/tools/chatgpt-export-reference/" + "\" }}\n", 1)
    return source


def add_dynamic_profile_setup(source: str, locale: str, page_kind: str) -> str:
    is_product = page_kind == "product"
    plural = "products" if is_product else "methods"
    base = f"/{locale}/tools/chatgpt-export-reference/{plural}/"
    localized_data = ROOT / f"src/data/session-saver-category-reference.{locale}.json"
    source = re.sub(r'from "[^\"]*session-saver-category-reference\.json";', f'from "{relative_import(ROOT / "src/pages" / locale / "tools/chatgpt-export-reference" / plural / "[slug].astro", localized_data)}";', source, count=1)
    source = source.replace(f'const canonical = "/tools/chatgpt-export-reference/{plural}/"', f'const canonical = "{base}"')
    source = source.replace('" Reference | ChatGPT Export Knowledge Center"', '" ' + ("Referenz | ChatGPT-Exportreferenz" if locale == "de" else "| Référence sur l’exportation ChatGPT" if locale == "fr" else "| Riferimento per l’esportazione di ChatGPT") + '"')
    l = LOCALES[locale]
    name_suffix = {"de": " · Produktreferenz", "fr": " · Fiche produit", "it": " · Scheda prodotto"}[locale] if is_product else {"de": " · Methodenreferenz", "fr": " · Fiche méthode", "it": " · Scheda metodo"}[locale]
    schema = (
        "\nconst pageUrl = \"https://getmanov.com" + base + "\" + profile.slug + \"/\";\n"
        "const structuredData = { \"@context\": \"https://schema.org\", \"@type\": \"WebPage\", name: profile.title + " + json.dumps(name_suffix, ensure_ascii=False) + ", description: profile.overview, url: pageUrl, inLanguage: " + json.dumps(locale) + " };\n"
    )
    closing = source.find("\n---\n", 4)
    source = source[:closing] + schema + source[closing:]
    category = LOCALES[locale]["category"]
    breadcrumbs = "breadcrumbs={{ tools: " + json.dumps(l["tools"], ensure_ascii=False) + ", category: " + json.dumps(category, ensure_ascii=False) + ", ariaLabel: " + json.dumps(l["category_aria"], ensure_ascii=False) + ", toolsHref: \"/tools/\", categoryHref: \"" + f"/{locale}/tools/chatgpt-export-reference/" + "\" }}"
    source = source.replace("<CategoryReferenceLayout ", "<CategoryReferenceLayout structuredData={structuredData} " + breadcrumbs + " ", 1)
    return source


def make_locale_source(locale: str, translator: LocalTranslator, owned: set[str]):
    queue = Queue()
    staged: list[tuple[Path, str, str, str | None]] = []
    note_slugs = {p.parent.name for p in ARTICLE_SOURCES}
    en_data = json.loads(CATEGORY_DATA.read_text(encoding="utf-8"))
    profile_slugs = {p["slug"] for p in en_data["profiles"] if p["type"] == "product"}
    method_slugs = {p["slug"] for p in en_data["profiles"] if p["type"] == "method"}

    for source in ARTICLE_SOURCES:
        text = source.read_text(encoding="utf-8")
        fm, body, _ = split_frontmatter(text)
        fm = queue_yaml(fm, queue)
        body = queue_markdown_body(body, queue)
        source_modified = re.search(r'^dateModified:\s*["\']?([^"\'\n]+)', fm, re.M)
        canonical = f"/{locale}/notes/{source.parent.name}/"
        dest = ROOT / "src/pages" / locale / "notes" / source.parent.name / "index.md"
        staged.append((dest, fm + "---\n" + body, "article", source_modified.group(1).strip() if source_modified else None))

    product = PRODUCT_PAGE.read_text(encoding="utf-8")
    dest = ROOT / "src/pages" / locale / "tools/session-saver/index.astro"
    staged.append((dest, queue_astro_markup(product, queue), "product", None))

    for source in STATIC_CATEGORIES:
        kind = "overview" if source == CATEGORY_ROOT / "index.astro" else "compare" if source.parent.name == "compare" else "methodology"
        dest = ROOT / "src/pages" / locale / "tools/chatgpt-export-reference" / ("index.astro" if kind == "overview" else f"{kind}/index.astro")
        source_text = source.read_text(encoding="utf-8")
        if kind == "methodology":
            source_text = source_text.replace(
                'reference.sources.filter((source) => source.kind.includes("OpenAI") || source.kind.includes("Official listing"))',
                'reference.sources.filter((source) => source.id.startsWith("OAI-") || source.id.endsWith("-STORE"))',
            )
        staged.append((dest, queue_astro_markup(source_text, queue), kind, None))

    for kind, source in (("product", CATEGORY_ROOT / "products/[slug].astro"), ("method", CATEGORY_ROOT / "methods/[slug].astro")):
        dest = ROOT / "src/pages" / locale / "tools/chatgpt-export-reference" / ("products/[slug].astro" if kind == "product" else "methods/[slug].astro")
        staged.append((dest, queue_astro_markup(source.read_text(encoding="utf-8"), queue), kind + "-template", None))

    data = translated_data(en_data, queue)
    data_path = ROOT / f"src/data/session-saver-category-reference.{locale}.json"

    translations = queue.translate(translator)
    print(f"[{locale}] rendered {len(queue.values):,} text fields", flush=True)
    revisions = []
    url_rows = []
    for dest, content, kind, source_modified in staged:
        content = render_tokens(content, translations)
        if kind == "article":
            slug = dest.parent.name
            source = next(p for p in ARTICLE_SOURCES if p.parent.name == slug)
            en_fm, _, _ = split_frontmatter(source.read_text(encoding="utf-8"))
            layout = relative_import(dest, ROOT / "src/layouts/ArticleLayout.astro")
            fm, body, _ = split_frontmatter(content)
            fm = add_locale_frontmatter(fm, locale, f"/{locale}/notes/{slug}/", layout, source_modified)
            content = fm + localize_paths(body, locale, profile_slugs, method_slugs, note_slugs)
            revisions.append((source.relative_to(ROOT).as_posix(), dest.relative_to(ROOT).as_posix(), hash_file(source), source_modified or ""))
            url_rows.append((f"/notes/{slug}/", f"/{locale}/notes/{slug}/", "article"))
        elif kind == "product":
            layout = relative_import(dest, ROOT / "src/layouts/BaseLayout.astro")
            content = re.sub(r'^import BaseLayout from ["\'][^"\']+["\'];', f'import BaseLayout from "{layout}";', content, count=1, flags=re.M)
            content = localize_paths(content, locale, profile_slugs, method_slugs, note_slugs)
            # The schema is authored here rather than inferred from translated page copy.
            content = content.replace('"@type": "SoftwareApplication",', '"@type": "SoftwareApplication",\n      "inLanguage": ' + json.dumps(locale) + ',')
            content = content.replace('"@type": "FAQPage",', '"@type": "FAQPage",\n      "inLanguage": ' + json.dumps(locale) + ',')
            source = PRODUCT_PAGE
            revisions.append((source.relative_to(ROOT).as_posix(), dest.relative_to(ROOT).as_posix(), hash_file(source), ""))
            url_rows.append(("/tools/session-saver/", f"/{locale}/tools/session-saver/", "product landing"))
        elif kind in {"overview", "compare", "methodology"}:
            source = STATIC_CATEGORIES[["overview", "compare", "methodology"].index(kind)]
            content = localize_paths(content, locale, profile_slugs, method_slugs, note_slugs)
            layout = relative_import(dest, ROOT / "src/components/CategoryReferenceLayout.astro")
            data_rel = relative_import(dest, data_path)
            content = re.sub(r'^import CategoryReferenceLayout from ["\'][^"\']+["\'];', f'import CategoryReferenceLayout from "{layout}";', content, count=1, flags=re.M)
            content = re.sub(r'^import reference from ["\'][^"\']+["\'];', f'import reference from "{data_rel}";', content, count=1, flags=re.M)
            content = add_static_schema(content, locale, kind)
            path = f"/{locale}/tools/chatgpt-export-reference/" + ("" if kind == "overview" else kind + "/")
            revisions.append((source.relative_to(ROOT).as_posix(), dest.relative_to(ROOT).as_posix(), hash_file(source), ""))
            url_rows.append(("/tools/chatgpt-export-reference/" + ("" if kind == "overview" else kind + "/"), path, "category page"))
        elif kind.endswith("-template"):
            profile_type = kind.removesuffix("-template")
            source = CATEGORY_ROOT / ("products/[slug].astro" if profile_type == "product" else "methods/[slug].astro")
            content = localize_paths(content, locale, profile_slugs, method_slugs, note_slugs)
            content = add_dynamic_profile_setup(content, locale, profile_type)
            layout = relative_import(dest, ROOT / "src/components/CategoryReferenceLayout.astro")
            content = re.sub(r'^import CategoryReferenceLayout from ["\'][^"\']+["\'];', f'import CategoryReferenceLayout from "{layout}";', content, count=1, flags=re.M)
            revisions.append((source.relative_to(ROOT).as_posix(), dest.relative_to(ROOT).as_posix(), hash_file(source), ""))
        rel_dest = dest.relative_to(ROOT).as_posix()
        for source_text, localized_text in MANUAL_OVERRIDES.get(locale, {}).get(rel_dest, {}).items():
            content = content.replace(source_text, localized_text)
        write_owned(dest, content, owned)

    json_content = json.dumps(render_data(data, translations), ensure_ascii=False, indent=2) + "\n"
    write_owned(data_path, json_content, owned)
    revisions.append((CATEGORY_DATA.relative_to(ROOT).as_posix(), data_path.relative_to(ROOT).as_posix(), hash_file(CATEGORY_DATA), en_data.get("checkedAt", "")))
    for profile in en_data["profiles"]:
        plural = "products" if profile["type"] == "product" else "methods"
        url_rows.append((f"/tools/chatgpt-export-reference/{plural}/{profile['slug']}/", f"/{locale}/tools/chatgpt-export-reference/{plural}/{profile['slug']}/", profile["type"] + " profile"))
    return revisions, url_rows


def main():
    if len(ARTICLE_SOURCES) != 25:
        raise RuntimeError(f"Expected 25 current English articles; found {len(ARTICLE_SOURCES)}")
    ARTIFACTS.mkdir(parents=True, exist_ok=True)
    owned = current_owned()
    identity_source = json.loads(CATEGORY_DATA.read_text(encoding="utf-8"))
    BRANDS.extend(p["title"] for p in identity_source["profiles"] if p["type"] == "product")
    BRANDS.extend(p["publisher"] for p in identity_source["profiles"] if p.get("publisher"))
    BRANDS.extend(item["name"] for item in identity_source.get("directory", []))
    all_revisions, all_urls = [], []
    def run(locale):
        translator = LocalTranslator(locale)
        revisions, urls = make_locale_source(locale, translator, owned)
        return locale, revisions, urls, translator.numeric_fallbacks
    with ThreadPoolExecutor(max_workers=3) as pool:
        numeric_fallbacks = {}
        for locale, revisions, urls, fallback_strings in pool.map(run, LOCALES):
            all_revisions.extend((locale, *row) for row in revisions)
            all_urls.extend((locale, *row) for row in urls)
            resolved = {source for overrides in MANUAL_OVERRIDES.get(locale, {}).values() for source in overrides}
            numeric_fallbacks[locale] = [value for value in fallback_strings if value not in resolved]
    with MAPPING.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["locale", "english_url", "localized_url", "resource_type"])
        writer.writerows(all_urls)
    with REVISION.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["locale", "english_source", "localized_file", "english_sha256", "source_modified_or_checked_at"])
        writer.writerows(all_revisions)
    (ARTIFACTS / "numeric-integrity-fallbacks.json").write_text(
        json.dumps(numeric_fallbacks, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    corrections = [
        {"locale": locale, "localized_file": file, "source_text": source_text, "localized_text": localized_text,
         "reason": "Manual target-language correction after the local model changed numeric-token inventory."}
        for locale, files in MANUAL_OVERRIDES.items()
        for file, mappings in files.items()
        for source_text, localized_text in mappings.items()
    ]
    (ARTIFACTS / "numeric-integrity-corrections.json").write_text(
        json.dumps(corrections, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Generated {len(all_urls)} localized public URL mappings and {len(all_revisions)} source mappings.", flush=True)


if __name__ == "__main__":
    main()


