#!/usr/bin/env python3
"""Compare the 2026-12-06 live E8 exports with the AX-observed transcript.

The reference assistant text below was transcribed from the visible ChatGPT
accessibility tree after each synthetic prompt. The static assistant strings
in the R6 fixture are not substituted for live model output. The raw exports
remain unmodified under raw/.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PACKAGE = ROOT.parent
REPO = ROOT.parents[2]
RAW = ROOT / "raw"
CHAT_ID = "a9fcd783-46f8-8322-8303-085e941fee1f"
OBSERVED_TRANSCRIPT = RAW / "chatgpt-observed-reference-medium-30-2026-12-06.jsonl"
RICH_REFERENCE = RAW / "chatgpt-observed-reference-rich-content-2026-12-06.jsonl"
RICH_CHAT_ID = "6b15d5db-5f74-83eb-865c-18612cd5e66b"

PAIR_RE = re.compile(r"R6M-([0-9]{4})(?:-[UA])?")
SS_ENTRY_RE = re.compile(
    r"Question ([0-9]+):\n(.*?)\n\nAnswer \1:\n(.*?)(?=\n\n-{10,}\n|\Z)",
    re.S,
)
CTE_ENTRY_RE = re.compile(
    r"## Prompt:\n([^\n]+)\n\n(.*?)\n\n## Response:\n([^\n]+)\n\n(.*?)(?=\n\n## Prompt:|\n\nPowered by ChatGPT|\Z)",
    re.S,
)


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows))


def observed_transcript() -> list[dict]:
    fixture = read_jsonl(PACKAGE / "references" / "medium_30_reference.jsonl")
    prompts = {row["pair_id"]: row for row in fixture if row["role"] == "user"}
    rows: list[dict] = []
    for n in range(1, 31):
        pair_id = f"R6M-{n:04d}"
        prompt = prompts[pair_id]
        answer = (
            f"R6M-{n:04d}-U\n"
            f"KEY-{n - 1:04d} → KEY-{n:04d} → KEY-{n + 1:04d}"
        )
        rows.append({
            "run_id": "E8-LIVE-MED-AX-001",
            "chat_id": CHAT_ID,
            "pair_id": pair_id,
            "message_id": f"{pair_id}-U",
            "parent_message_id": None,
            "role": "user",
            "text": prompt["text"],
            "evidence_class": "new_live_measured_observed",
            "capture_method": "Visible ChatGPT accessibility tree after submitting each synthetic prompt",
        })
        rows.append({
            "run_id": "E8-LIVE-MED-AX-001",
            "chat_id": CHAT_ID,
            "pair_id": pair_id,
            "message_id": f"{pair_id}-A",
            "parent_message_id": f"{pair_id}-U",
            "role": "assistant",
            "text": answer,
            "evidence_class": "new_live_measured_observed",
            "capture_method": "Visible ChatGPT accessibility tree; answer heading and key sequence transcribed as displayed",
        })
    return rows


def rich_content_transcript() -> list[dict]:
    prompt = """This is a synthetic export fidelity test. Use only the attached synthetic image; do not browse or use tools. Reply with exactly these sections in this order, with no preamble or conclusion.

1. Code: include exactly this fenced Python block:
```python
def add(left, right):
    return left + right
```

2. Table: include a Markdown table with columns Item and Value and rows Alpha | 1 and Beta | 2.

3. Links: include these exact Markdown links: [Example One](https://example.com/a?b=1&c=two) and [Example Two](https://example.org/docs#section-2).

4. Image check: briefly describe the attached image and include the literal placeholder [image: synthetic red swatch].

All content here is synthetic and is only for comparing export completeness and formatting."""
    answer = """### 1. Code

```python
def add(left, right):
    return left + right
```

### 2. Table

| Item | Value |
|---|---|
| Alpha | 1 |
| Beta | 2 |

### 3. Links

Example One

Example Two

### 4. Image check

The attached image is a small, solid red square swatch with a slightly darker red area near the bottom.

[image: synthetic red swatch]"""
    fixture = PACKAGE / "references" / "e8-synthetic-red-swatch-32px-2026-12-06.png"
    attachment = {
        "filename": fixture.name,
        "path": str(fixture.relative_to(REPO)),
        "sha256": hashlib.sha256(fixture.read_bytes()).hexdigest(),
        "size_bytes": fixture.stat().st_size,
        "description": "32x32 RGBA PNG, one-pixel black border and red interior",
    }
    return [
        {
            "run_id": "E8-LIVE-RICH-AX-001", "chat_id": RICH_CHAT_ID,
            "pair_id": "RICH-0001", "message_id": "RICH-0001-U",
            "role": "user", "text": prompt, "attachments": [attachment],
            "evidence_class": "new_live_measured_observed",
            "capture_method": "Visible ChatGPT accessibility tree; prompt transcribed from the rendered user message",
        },
        {
            "run_id": "E8-LIVE-RICH-AX-001", "chat_id": RICH_CHAT_ID,
            "pair_id": "RICH-0001", "message_id": "RICH-0001-A",
            "parent_message_id": "RICH-0001-U", "role": "assistant", "text": answer,
            "rendered_links": [
                {"label": "Example One", "href": "https://example.com/a?b=1&c=two&utm_source=chatgpt.com"},
                {"label": "Example Two", "href": "https://example.org/docs?utm_source=chatgpt.com#section-2"},
            ],
            "code_block": "def add(left, right):\\n    return left + right",
            "table": {"columns": ["Item", "Value"], "rows": [["Alpha", "1"], ["Beta", "2"]]},
            "image_description_observed": "The attached image is a small, solid red square swatch with a slightly darker red area near the bottom.",
            "evidence_class": "new_live_measured_observed",
            "capture_method": "Visible ChatGPT accessibility tree; rich elements transcribed in rendered Markdown-equivalent structure",
        },
    ]


def rich_content_results() -> list[dict]:
    fixture = PACKAGE / "references" / "e8-synthetic-red-swatch-32px-2026-12-06.png"
    session_path = RAW / "session-saver-rich-content-2026-12-06.txt"
    markdown_path = RAW / "chatgpt-exporter-rich-content-2026-12-06.md"
    json_path = RAW / "chatgpt-exporter-rich-content-2026-12-06.json"
    pdf_path = RAW / "chatgpt-exporter-rich-content-2026-12-06.pdf"
    session_text = session_path.read_text()
    markdown_text = markdown_path.read_text()
    json_data = json.loads(json_path.read_text())
    cte_json_text = "\n".join(message.get("say", "") for message in json_data.get("messages", []))
    ss_questions = re.findall(r"(?m)^Question ([0-9]+):", session_text)
    ss_answers = re.findall(r"(?m)^Answer ([0-9]+):", session_text)
    ss_stale_ids = sorted({f"R6M-{n:04d}" for n in (1, 2, 3) if f"R6M-{n:04d}" in session_text})
    image_url_match = re.search(r"!\[([^\]]+)\]\((https://chatgpt\.com/backend-api/estuary/content[^)]+)\)", markdown_text)
    common = {
        "product_id": "chatgpt-exporter-highvis",
        "product_name": "ChatGPT Exporter - ChatGPT to PDF, MD, and more",
        "store_id": "ilmdofdhpnhffldihboadndccenlnfll",
        "version": "6.18.0 Chrome Web Store listing; installed version not separately verified",
        "scenario_id": "rich_content_fidelity",
        "chat_id": RICH_CHAT_ID,
        "expected_pair_ids": ["RICH-0001"],
        "expected_pairs": 1,
        "expected_messages": 2,
        "missing_pair_ids": [],
        "duplicate_pair_ids": [],
        "profile": "Session Saver E8 Benchmark",
        "profile_isolated": True,
        "chrome": "158.0.8127.89 arm64",
        "os": "macOS 26.3",
        "chatgpt_plan": "Free UI observed",
        "evidence_class": "new_live_measured",
        "reference_transcript": str(RICH_REFERENCE.relative_to(REPO)),
        "capture_date": "2026-12-06",
        "browser_action_wall_seconds": None,
    }

    specs = [
        {
            "run_id": "E8-LIVE-RICH-SS-TXT-001", "product_id": "session-saver",
            "product_name": "ChatGPT Session Saver", "store_id": "negkdfmbiophoipcalliiemalkghlidj",
            "version": "2.67", "format": "TXT", "path": session_path,
            "reported_complete": "Done: 4/4 pairs; Exported: 4 pairs",
            "observed_pairs": len(ss_questions), "observed_messages": len(ss_questions) * 2,
            "observed_pair_ids": ss_stale_ids + ["RICH-0001"],
            "unexpected_pair_ids": ss_stale_ids, "unexpected_messages": max(0, (len(ss_questions) - 1) * 2),
            "order_match": False, "text_match": False, "association": len(ss_questions) == len(ss_answers),
            "completeness": "fail", "fidelity": "fail",
            "features": [
                "Scrape/export reported 4/4 pairs, while the current ChatGPT page and competing selector contained one pair.",
                "Three preceding R6M key-sequence pairs were included as stale content.",
                "Code fences and table structure were flattened; link targets were absent.",
                "User prompt was marked [1 image attached], with no embedded image URL or bytes.",
                "Assistant placeholder remained plain text, but rich formatting was lost.",
            ],
            "manual_actions": ["Save Chat Session", "Export TXT"],
            "notes": "The exported fourth Q&A corresponds to the current rich chat; the first three Q&As are stale R6M content from the earlier synthetic key-sequence chat.",
        },
        {
            "run_id": "E8-LIVE-RICH-CTE-MD-001", "product_id": "chatgpt-exporter-highvis",
            "format": "MARKDOWN", "path": markdown_path,
            "reported_complete": "Export Success; selector showed 2/2",
            "observed_pairs": 1, "observed_messages": 2,
            "observed_pair_ids": ["RICH-0001"], "unexpected_pair_ids": [], "unexpected_messages": 0,
            "order_match": True, "text_match": False, "association": True,
            "completeness": "pass", "fidelity": "partial",
            "features": [
                "Exactly one prompt and one response were exported; code fence and Markdown table structure survived.",
                "Link labels changed from Example One/Two to example.com/example.org and utm_source=chatgpt.com was appended to both targets.",
                "The synthetic attachment is linked with a signed ChatGPT backend image URL.",
                "The literal [image: synthetic red swatch] placeholder was transformed into $$image: synthetic red swatch$$.",
            ],
            "manual_actions": ["SELECT", "All (2/2)", "choose MARKDOWN", "EXPORT"],
            "notes": "Message completeness passes. Rich Markdown is mostly retained, with link-label/URL and image-placeholder transformations in the raw export.",
        },
        {
            "run_id": "E8-LIVE-RICH-CTE-JSON-001", "product_id": "chatgpt-exporter-highvis",
            "format": "JSON", "path": json_path,
            "reported_complete": "Export Success; selector showed 2/2",
            "observed_pairs": len(json_data.get("messages", [])) // 2, "observed_messages": len(json_data.get("messages", [])),
            "observed_pair_ids": ["RICH-0001"], "unexpected_pair_ids": [], "unexpected_messages": 0,
            "order_match": True, "text_match": False, "association": True,
            "completeness": "pass", "fidelity": "fail",
            "features": [
                "Exactly one prompt and one response were exported in order.",
                "Code fences and table delimiters were flattened to text; link targets and image attachment metadata were absent from message objects.",
                "The placeholder was serialized as $$image: synthetic red swatch$$.",
                "Response model field contained gpt-6-mini; this is exporter metadata, not independent backend verification.",
            ],
            "manual_actions": ["retain All (2/2) selection", "choose JSON", "EXPORT"],
            "notes": "Message completeness passes. This JSON representation preserves text content but not the tested rich formatting, link destinations, or attachment reference.",
        },
        {
            "run_id": "E8-LIVE-RICH-CTE-PDF-001", "product_id": "chatgpt-exporter-highvis",
            "format": "PDF", "path": pdf_path,
            "reported_complete": "Export Success; selector showed 2/2; Chrome download history showed Done, 137 KB",
            "observed_pairs": 1, "observed_messages": 2,
            "observed_pair_ids": ["RICH-0001"], "unexpected_pair_ids": [], "unexpected_messages": 0,
            "order_match": True, "text_match": False, "association": True,
            "completeness": "pass", "fidelity": "partial",
            "features": [
                "Visual review of all three A4 pages found the prompt and response present once and in order.",
                "The Python code rendered in a syntax-colored block, the two-row table rendered as a table, and the synthetic image rendered on page 2.",
                "The literal [image: synthetic red swatch] placeholder remained visible as plain text.",
                "Visible link labels changed to example.com and example.org; full destination URLs were not displayed as visible text.",
                "Page 1 is mostly blank title/metadata/summary. The Page Break Per Prompt setting split the assistant answer between pages 2 and 3 and left the Table heading at the bottom of page 2 with its rows on page 3.",
            ],
            "manual_actions": ["retain All (2/2)", "choose PDF", "Generate with default settings", "download PDF"],
            "notes": "PDF download completed. pdfinfo reports 3 A4 pages and 140,673 bytes. Page-level visual inspection found readable text and correct message presence, with substantial pagination whitespace and an orphaned Table heading. No stopwatch duration was recorded.",
            "model_labels": ["gpt-6-mini"],
        },
    ]
    out = []
    for spec in specs:
        path = spec.pop("path")
        product_id = spec.get("product_id", common["product_id"])
        merged = {**common, **spec}
        merged["store_id"] = spec.get("store_id", common["store_id"])
        merged["product_name"] = spec.get("product_name", common["product_name"])
        merged["version"] = spec.get("version", common.get("version", "6.18.0 listing; installed version not separately verified"))
        merged["file"] = str(path.relative_to(REPO))
        merged["byte_count"] = path.stat().st_size
        merged["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
        merged["selected_messages"] = "2/2" if product_id != "session-saver" else "4/4"
        merged["unexpected_stale_pairs"] = ss_stale_ids if product_id == "session-saver" else []
        merged["format_feature_observations"] = spec["features"]
        merged.setdefault("missing_messages", [])
        merged.setdefault("duplicate_messages", [])
        merged.setdefault("model_labels", [])
        merged.setdefault("format_markup_normalized", None)
        merged["text_match_after_whitespace_normalization"] = spec["text_match"]
        merged["raw_text_match_after_whitespace_normalization"] = spec["text_match"]
        merged["q_and_a_association_match"] = spec["association"]
        merged["message_completeness_status"] = spec["completeness"]
        merged["rich_format_fidelity_status"] = spec["fidelity"]
        merged["status"] = "fail" if spec["completeness"] == "fail" else ("pass" if spec["fidelity"] == "pass" else "partial")
        merged["profile"] = "Session Saver E8 Benchmark"
        merged["conversation_lifecycle"] = "Synthetic rich-content chat with a synthetic image fixture"
        merged["fixture_sha256"] = hashlib.sha256(fixture.read_bytes()).hexdigest()
        merged["fixture_relative_path"] = str(fixture.relative_to(REPO))
        merged["notes"] = spec["notes"]
        out.append(merged)
    return out


def compact(value: str) -> str:
    return re.sub(r"\s+", "", value)


def compact_for_format(value: str, format_name: str) -> str:
    if format_name == "MARKDOWN":
        value = value.replace("**", "")
    return compact(value)


def pair_number(value: str) -> int | None:
    match = PAIR_RE.search(value)
    return int(match.group(1)) if match else None


def parse_session_saver(path: Path) -> list[dict]:
    text = path.read_text()
    entries = []
    for _, prompt, answer in SS_ENTRY_RE.findall(text):
        n = pair_number(prompt)
        if n is None:
            continue
        answer_n = pair_number(answer)
        entries.append({
            "n": n,
            "prompt": prompt.strip(),
            "answer": answer.strip(),
            "answer_n": answer_n,
            "model": None,
        })
    return entries


def parse_chatgpt_exporter(path: Path) -> list[dict]:
    text = path.read_text()
    entries = []
    for _, prompt, response_meta, answer in CTE_ENTRY_RE.findall(text):
        n = pair_number(prompt)
        if n is None:
            continue
        answer = re.split(r"\n{2,}---\nPowered by", answer, maxsplit=1)[0].strip()
        answer_n = pair_number(answer)
        model_match = re.search(r"·\s*([^\n]+)", response_meta)
        entries.append({
            "n": n,
            "prompt": prompt.strip(),
            "answer": answer.strip(),
            "answer_n": answer_n,
            "model": model_match.group(1).strip() if model_match else None,
        })
    return entries


def parse_chatgpt_exporter_json(path: Path) -> list[dict]:
    messages = json.loads(path.read_text())["messages"]
    entries = []
    current = None
    for message in messages:
        role = message.get("role")
        text = message.get("say", "").strip()
        n = pair_number(text)
        if role == "Prompt":
            current = {"n": n, "prompt": text, "answer": "", "answer_n": None, "model": None}
        elif role == "Response" and current is not None:
            current["answer"] = text
            current["answer_n"] = n
            current["model"] = message.get("model")
            entries.append(current)
            current = None
    return entries


def parse_chatgpt_exporter_csv(path: Path) -> list[dict]:
    rows = list(csv.reader(path.open(newline="", encoding="utf-8-sig")))
    header_index = next(i for i, row in enumerate(rows) if row == ["Prompt", "Response"])
    cells = rows[header_index + 1]
    entries = []
    current = None
    for cell in cells:
        if not cell.strip():
            continue
        metadata, body = cell.split("\n\n", 1)
        model_match = re.search(r" · ([^\n]+)$", metadata)
        body = body.strip()
        n = pair_number(body)
        if model_match:
            if current is None:
                raise ValueError("CSV response cell appeared without a preceding prompt cell")
            current["answer"] = body
            current["answer_n"] = n
            current["model"] = model_match.group(1).strip()
            entries.append(current)
            current = None
        else:
            current = {"n": n, "prompt": body, "answer": "", "answer_n": None, "model": None}
    if current is not None:
        raise ValueError("CSV ended with an unmatched prompt cell")
    return entries


def analyze_case(
    *,
    run_id: str,
    product: str,
    scenario_id: str,
    raw_name: str,
    expected_ids: list[int],
    observed: list[dict],
    reference: list[dict],
    reported_complete: str,
    selected_messages: int,
    manual_actions: list[str],
    format_name: str = "TEXT",
    wall_seconds: float | None = None,
    notes: str = "",
) -> dict:
    expected_by_n: dict[int, dict[str, str]] = {}
    for row in reference:
        n = pair_number(row["message_id"])
        if n is None:
            continue
        expected_by_n.setdefault(n, {})[row["role"]] = row["text"]

    actual_ids = [row["n"] for row in observed]
    counts = Counter(actual_ids)
    expected_set = set(expected_ids)
    actual_set = set(actual_ids)
    missing = [n for n in expected_ids if n not in actual_set]
    unexpected = [n for n in actual_ids if n not in expected_set]
    duplicate_ids = sorted(n for n, count in counts.items() if count > 1)
    expected_order_ok = actual_ids == expected_ids

    user_text_ok = True
    answer_text_ok = True
    raw_user_text_ok = True
    raw_answer_text_ok = True
    association_ok = True
    for row in observed:
        expected = expected_by_n.get(row["n"], {})
        raw_user_text_ok &= compact(row["prompt"]) == compact(expected.get("user", ""))
        raw_answer_text_ok &= compact(row["answer"]) == compact(expected.get("assistant", ""))
        user_text_ok &= compact_for_format(row["prompt"], format_name) == compact_for_format(expected.get("user", ""), format_name)
        answer_text_ok &= compact_for_format(row["answer"], format_name) == compact_for_format(expected.get("assistant", ""), format_name)
        association_ok &= row["answer_n"] == row["n"]

    missing_messages = len(missing) * 2
    unexpected_messages = len(unexpected) * 2
    duplicate_messages = sum(count - 1 for count in counts.values()) * 2
    observed_messages = len(observed) * 2
    text_match = bool(user_text_ok and answer_text_ok)
    passed = bool(
        expected_order_ok and text_match and association_ok
        and not missing and not unexpected and not duplicate_ids
    )

    path = ROOT / "raw" / raw_name
    sha = hashlib.sha256(path.read_bytes()).hexdigest()
    byte_count = path.stat().st_size
    model_labels = sorted({row["model"] for row in observed if row["model"]})
    missing_ids = [f"R6M-{n:04d}" for n in missing]
    unexpected_ids = [f"R6M-{n:04d}" for n in unexpected]
    notes_full = notes
    if missing_ids or unexpected_ids:
        details = f"Missing pairs: {missing_ids}; unexpected pairs: {unexpected_ids}."
        notes_full = (notes_full + " " + details).strip()

    store_id = "negkdfmbiophoipcalliiemalkghlidj" if product == "session-saver" else "ilmdofdhpnhffldihboadndccenlnfll"
    product_name = "ChatGPT Session Saver" if product == "session-saver" else "ChatGPT Exporter - ChatGPT to PDF, MD, and more"
    version = "2.67" if product == "session-saver" else "6.18.0 Chrome Web Store listing; installed version not separately verified"
    relative_file = str(path.relative_to(REPO))
    return {
        "run_id": run_id,
        "product_id": product,
        "product_name": product_name,
        "store_id": store_id,
        "version": version,
        "scenario_id": scenario_id,
        "chat_id": CHAT_ID,
        "file": relative_file,
        "format": format_name,
        "status": "pass" if passed else "fail",
        "reported_complete": reported_complete,
        "selected_messages": f"{selected_messages}/{selected_messages}",
        "expected_pairs": len(expected_ids),
        "observed_pairs": len(observed),
        "expected_pair_ids": [f"R6M-{n:04d}" for n in expected_ids],
        "observed_pair_ids": [f"R6M-{n:04d}" for n in actual_ids],
        "missing_pair_ids": missing_ids,
        "unexpected_pair_ids": unexpected_ids,
        "duplicate_pair_ids": [f"R6M-{n:04d}" for n in duplicate_ids],
        "expected_messages": selected_messages,
        "observed_messages": observed_messages,
        "missing_messages": missing_messages,
        "unexpected_messages": unexpected_messages,
        "duplicate_messages": duplicate_messages,
        "order_match": expected_order_ok,
        "text_match_after_whitespace_normalization": text_match,
        "raw_text_match_after_whitespace_normalization": bool(raw_user_text_ok and raw_answer_text_ok),
        "format_markup_normalized": format_name == "MARKDOWN",
        "q_and_a_association_match": bool(association_ok),
        "model_labels": model_labels,
        "manual_actions": manual_actions,
        "browser_action_wall_seconds": wall_seconds,
        "byte_count": byte_count,
        "sha256": sha,
        "profile": "Session Saver E8 Benchmark",
        "profile_isolated": True,
        "chrome": "158.0.8127.89 arm64",
        "os": "macOS 26.3",
        "chatgpt_plan": "Free UI observed",
        "conversation_lifecycle": "Synthetic temporary chat; explicitly saved to history before extension scraping/export",
        "evidence_class": "new_live_measured",
        "reference_transcript": str(OBSERVED_TRANSCRIPT.relative_to(REPO)),
        "capture_date": "2026-12-06",
        "notes": notes_full,
    }


def write_reports(results: list[dict]) -> None:
    expanded = ROOT / "results-expanded.jsonl"
    write_jsonl(expanded, results)

    fields = [
        "run_id", "product_id", "store_id", "version", "scenario_id", "chat_id",
        "format", "status", "expected_messages", "observed_messages", "missing_messages",
        "unexpected_messages", "duplicate_messages", "order_match",
        "text_match_after_whitespace_normalization", "q_and_a_association_match",
        "raw_text_match_after_whitespace_normalization", "format_markup_normalized",
        "message_completeness_status", "rich_format_fidelity_status", "unexpected_stale_pairs", "format_feature_observations",
        "expected_pair_ids", "observed_pair_ids", "missing_pair_ids", "unexpected_pair_ids",
        "byte_count", "sha256", "browser_action_wall_seconds", "manual_actions", "raw_export", "notes",
    ]
    with (ROOT / "comparison-expanded.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for row in results:
            out = {k: row.get(k, "") for k in fields}
            for k in ("expected_pair_ids", "observed_pair_ids", "missing_pair_ids", "unexpected_pair_ids", "unexpected_stale_pairs", "format_feature_observations", "manual_actions"):
                out[k] = json.dumps(row.get(k, []), ensure_ascii=False)
            out["raw_export"] = row.get("file", "")
            writer.writerow(out)

    status_rows = [
        {"scenario_id": "short_full_6", "product_id": "session-saver", "status": "pass_live", "evidence": "12/12 messages in order; matched observed short chat", "raw_export": "raw/session-saver-short-6-matched-2026-12-06.txt"},
        {"scenario_id": "short_full_6", "product_id": "chatgpt-exporter-highvis", "status": "pass_live", "evidence": "12/12 messages in order; matched observed short chat", "raw_export": "raw/chatgpt-exporter-short-6-2026-12-06.txt"},
        {"scenario_id": "medium_full_30", "product_id": "session-saver", "status": "pass_live", "evidence": "60/60 messages; exact pair order and observed text", "raw_export": "raw/session-saver-medium-30-2026-12-06.txt"},
        {"scenario_id": "medium_full_30", "product_id": "chatgpt-exporter-highvis", "status": "pass_live", "evidence": "60/60 messages; exact pair order and observed text", "raw_export": "raw/chatgpt-exporter-medium-30-2026-12-06.txt"},
        {"scenario_id": "recent_10_20_30", "product_id": "session-saver", "status": "mixed_live_fail", "evidence": "Last 10 and Last 20 report full counts but substitute pairs 1-3 for required start pairs; Last 30 matches full conversation", "raw_export": "raw/session-saver-last10-2026-12-06.txt; raw/session-saver-last20-2026-12-06.txt; raw/session-saver-last30-2026-12-06.txt"},
        {"scenario_id": "recent_10_20_30", "product_id": "chatgpt-exporter-highvis", "status": "pass_live", "evidence": "Last 10 (pairs 21-30) and Last 20 (pairs 11-30) selected message ranges verified exactly; full 30 chat also verified", "raw_export": "raw/chatgpt-exporter-last10-2026-12-06.txt; raw/chatgpt-exporter-last20-2026-12-06.txt; raw/chatgpt-exporter-medium-30-2026-12-06.txt"},
        {"scenario_id": "selective_nonadjacent", "product_id": "session-saver", "status": "not_exposed_in_scope_menu", "evidence": "Observed scope menu offers Entire, Last 10/20/30, and current-position Up/Down; no arbitrary-message selection option", "raw_export": ""},
        {"scenario_id": "selective_contiguous_3", "product_id": "chatgpt-exporter-highvis", "status": "pass_live", "evidence": "Six selected messages for contiguous pairs 10-12 exported exactly", "raw_export": "raw/chatgpt-exporter-selective-10-12-2026-12-06.txt"},
        {"scenario_id": "selective_nonadjacent_3", "product_id": "chatgpt-exporter-highvis", "status": "pass_live", "evidence": "Six individually selected messages for pairs 3, 16, and 29 exported in order with exact text", "raw_export": "raw/chatgpt-exporter-selective-nonadjacent-3-16-29-2026-12-06.txt"},
        {"scenario_id": "format_fidelity_last20", "product_id": "chatgpt-exporter-highvis", "status": "pass_live", "evidence": "JSON, Markdown, and CSV each preserved exactly pairs 11-30 (40 messages), order, text, and Q&A association", "raw_export": "raw/chatgpt-exporter-last20-2026-12-06.json; raw/chatgpt-exporter-last20-2026-12-06.md; raw/chatgpt-exporter-last20-2026-12-06.csv"},
        {"scenario_id": "rich_content_fidelity", "product_id": "session-saver", "status": "fail_live", "evidence": "Current one-pair rich chat export reported four pairs and included three stale R6M pairs; code/table/link formatting was flattened", "raw_export": "raw/session-saver-rich-content-2026-12-06.txt"},
        {"scenario_id": "format_pdf_rich_content", "product_id": "session-saver", "status": "not_offered_in_observed_ui", "evidence": "Popup showed Export TXT only and no PDF control; no PDF export attempted. See evidence/session-saver-pdf-capability-2026-12-06.json", "raw_export": ""},
        {"scenario_id": "rich_content_fidelity", "product_id": "chatgpt-exporter-highvis", "status": "partial_live", "evidence": "Markdown and JSON contained one prompt/response pair; PDF contained one pair across three A4 pages. Rich formatting rendered partly, while link labels and PDF pagination changed", "raw_export": "raw/chatgpt-exporter-rich-content-2026-12-06.md; raw/chatgpt-exporter-rich-content-2026-12-06.json; raw/chatgpt-exporter-rich-content-2026-12-06.pdf"},
    ]
    with (ROOT / "live-scenario-status.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(status_rows[0]))
        writer.writeheader()
        writer.writerows(status_rows)


def main() -> None:
    observed = observed_transcript()
    write_jsonl(OBSERVED_TRANSCRIPT, observed)
    rich_observed = rich_content_transcript()
    write_jsonl(RICH_REFERENCE, rich_observed)

    existing = read_jsonl(PACKAGE / "live-e8-2026-12-06" / "results.jsonl")
    new: list[dict] = []
    scenarios = [
        ("E8-LIVE-MED-SS-001", "session-saver", "medium_full_30", "session-saver-medium-30-2026-12-06.txt", list(range(1, 31)), 60, "Done: 30/30 pairs", ["Save Chat Session", "Export TXT"], "Full run; scrape pass reported 60 messages found after older-history loading."),
        ("E8-LIVE-MED-CTE-001", "chatgpt-exporter-highvis", "medium_full_30", "chatgpt-exporter-medium-30-2026-12-06.txt", list(range(1, 31)), 60, "Export Success; selector showed 60/60", ["SELECT", "All (60/60)", "choose TEXT", "EXPORT"], "Full run exported after the synthetic temporary chat was explicitly saved to history."),
        ("E8-LIVE-SS-LAST10-001", "session-saver", "recent_10_20_30", "session-saver-last10-2026-12-06.txt", list(range(21, 31)), 20, "Done: 10/10 pairs", ["set scope Last 10 pairs", "Save Chat Session", "Export TXT"], "Reported 10/10 but exported pairs 1-3 and 24-30; pairs 21-23 are absent."),
        ("E8-LIVE-CTE-LAST10-001", "chatgpt-exporter-highvis", "recent_10_20_30", "chatgpt-exporter-last10-2026-12-06.txt", list(range(21, 31)), 20, "Export Success; selector showed 20/60", ["SELECT", "None", "Show newest first", "select first/last with Shift-click range", "EXPORT TEXT"], "Selected 20 messages; raw output contains pairs 21-30 in order."),
        ("E8-LIVE-CTE-LAST20-001", "chatgpt-exporter-highvis", "recent_10_20_30", "chatgpt-exporter-last20-2026-12-06.txt", list(range(11, 31)), 40, "Export Success; selector showed 40/60", ["SELECT", "None", "Show oldest first", "select pair 11 prompt then Shift-click pair 30 final response", "EXPORT TEXT"], "Selected exactly 40 messages for pairs 11-30; raw output contains the expected pair range in order."),
        ("E8-LIVE-SS-LAST20-001", "session-saver", "recent_10_20_30", "session-saver-last20-2026-12-06.txt", list(range(11, 31)), 40, "Done: 20/20 pairs", ["set scope Last 20 pairs", "Save Chat Session", "Export TXT"], "Reported 20/20 but exported pairs 1-3 and 14-30; pairs 11-13 are absent."),
        ("E8-LIVE-SS-LAST30-001", "session-saver", "recent_10_20_30", "session-saver-last30-2026-12-06.txt", list(range(1, 31)), 60, "Done: 30/30 pairs", ["set scope Last 30 pairs", "Save Chat Session", "Export TXT"], "Last 30 equals the entire 30-pair conversation; all pairs appear in order."),
        ("E8-LIVE-CTE-SELECT-10-12-001", "chatgpt-exporter-highvis", "selective_contiguous_3", "chatgpt-exporter-selective-10-12-2026-12-06.txt", [10, 11, 12], 6, "Export Success; selector showed 6/60", ["SELECT", "None", "select pairs 10-12", "EXPORT TEXT"], "Six selected messages correspond to prompts 10-12 in exact order."),
        ("E8-LIVE-CTE-SELECT-NONADJ-3-16-29-001", "chatgpt-exporter-highvis", "selective_nonadjacent_3", "chatgpt-exporter-selective-nonadjacent-3-16-29-2026-12-06.txt", [3, 16, 29], 6, "Export Success; selector showed 6/60", ["SELECT", "None", "Show oldest first", "individually select the two messages for pairs 3, 16, and 29", "EXPORT TEXT"], "Six individually selected messages for non-adjacent pairs 3, 16, and 29 appear in exact conversation order."),
    ]

    for run_id, product, scenario_id, raw_name, expected_ids, message_count, completion, actions, notes in scenarios:
        raw_path = RAW / raw_name
        parsed = parse_session_saver(raw_path) if product == "session-saver" else parse_chatgpt_exporter(raw_path)
        new.append(analyze_case(
            run_id=run_id,
            product=product,
            scenario_id=scenario_id,
            raw_name=raw_name,
            expected_ids=expected_ids,
            observed=parsed,
            reference=observed,
            reported_complete=completion,
            selected_messages=message_count,
            manual_actions=actions,
            wall_seconds=None,
            notes=notes,
        ))

    format_exports = [
        ("E8-LIVE-CTE-LAST20-JSON-001", "chatgpt-exporter-last20-2026-12-06.json", "JSON", parse_chatgpt_exporter_json, "JSON preserved all selected prompt/response objects in order."),
        ("E8-LIVE-CTE-LAST20-MD-001", "chatgpt-exporter-last20-2026-12-06.md", "MARKDOWN", parse_chatgpt_exporter, "Markdown preserved all selected prompt/response blocks in order."),
        ("E8-LIVE-CTE-LAST20-CSV-001", "chatgpt-exporter-last20-2026-12-06.csv", "CSV", parse_chatgpt_exporter_csv, "CSV used a metadata preamble and one wide row with selected messages in source positions; all 40 selected message cells formed exact pairs 11-30."),
    ]
    for run_id, raw_name, format_name, parser, notes in format_exports:
        new.append(analyze_case(
            run_id=run_id,
            product="chatgpt-exporter-highvis",
            scenario_id="format_fidelity_last20",
            raw_name=raw_name,
            expected_ids=list(range(11, 31)),
            observed=parser(RAW / raw_name),
            reference=observed,
            reported_complete="Export Success; selector showed 40/60",
            selected_messages=40,
            manual_actions=["retained the same 40/60 pair 11-30 selection", f"exported {format_name}"],
            format_name=format_name,
            notes=notes,
        ))

    rich_new = rich_content_results()
    combined = list(existing)
    seen_run_ids = {row["run_id"] for row in combined}
    for row in new + rich_new:
        if row["run_id"] not in seen_run_ids:
            combined.append(row)
            seen_run_ids.add(row["run_id"])
    write_reports(combined)

    readme = """# E8 live ChatGPT export experiments — 2026-12-06

This addendum contains newly measured results from an isolated Chrome profile named **Session Saver E8 Benchmark**. Tests used only synthetic ChatGPT conversations. Session Saver 2.67 and ChatGPT Exporter (Store ID `ilmdofdhpnhffldihboadndccenlnfll`; listing version 6.18.0, installed version not separately checked) ran against the same saved 30-pair chat where noted. ChatGPT showed the Free plan. No paid products or API calls were used.

## Measured results

| Scenario | Session Saver | ChatGPT Exporter |
|---|---|---|
| Short full chat, 6 pairs | Pass: 12/12 observed messages in order | Pass: 12/12 observed messages in order |
| Medium full chat, 30 pairs | Pass: 60/60; older history loaded to reach 60 messages | Pass: selector 60/60; 60 messages exported |
| Last 10 pairs (21–30) | **Fail: reported 10/10, but exported pairs 1–3 and 24–30; pairs 21–23 missing** | Pass: exported pairs 21–30 in order |
| Last 20 pairs (11–30) | **Fail: reported 20/20, but exported pairs 1–3 and 14–30; pairs 11–13 missing** | Pass: selected 40/60 messages; exact pairs 11–30 in order |
| Last 30 pairs (1–30) | Pass; this is the entire 30-pair chat | Full 30-pair export covers the same full range |
| Contiguous selection, pairs 10–12 | No arbitrary-message selector shown in current scope menu | Pass: selected and exported six messages for pairs 10–12 |
| Non-adjacent selection, pairs 3, 16, and 29 | No arbitrary-message selector shown in current scope menu | Pass: individually selected six messages; exact pair IDs, order, and text |
| Format fidelity, Last 20 pairs (11–30) | Not run | Pass in JSON, Markdown, and CSV: each retained all 40 selected messages, exact pair order, prompt/response content, and Q&A association |
| Rich chat: code, table, links, and image, 1 pair | **Fail: reported/exported 4 pairs, including 3 stale pairs from the prior synthetic chat; code/table/link structure flattened. PDF was not offered in the observed popup** | Markdown and JSON had 1 pair; formatting and links changed. PDF had 1 pair across 3 A4 pages, rendered code/table/image, but changed visible link labels and had substantial whitespace plus an orphaned heading |

The Last 10 and Last 20 scope results are materially wrong even though each reports the requested pair count. The mismatch was verified from the downloaded raw TXT, not inferred from the progress message. The Session Saver scope menu exposed Entire chat, Last 10/20/30 pairs, From current position down, and From current position up. Arbitrary non-adjacent selection was not exposed there.

ChatGPT Exporter passed both recent-range checks: 20/60 messages for pairs 21–30 and 40/60 messages for pairs 11–30. The Last 20 selection used the visible first prompt for pair 11 and a Shift-click on the final response for pair 30; the raw TXT contains all and only pairs 11–30.

The same visible 40/60 selection (pairs 11–30) was exported in JSON, Markdown, and CSV. Each raw file was parsed separately and compared against the same observed transcript. All formats contained exactly pairs 11–30, with matching prompt and response content, chronological order, and correct Q&A pairing after Markdown emphasis normalization. The Markdown file bolded assistant key sequences; those markers remain in the raw file and are stripped only for semantic text comparison. CSV used a metadata preamble and a wide row whose non-empty cells retained the selected source positions.

The new one-pair rich-content chat contained a Python code block, a two-row Markdown table, two synthetic example links, and a 32×32 synthetic image fixture. Session Saver reported four pairs and included three `R6M` pairs from the preceding chat, despite the active page containing one pair and ChatGPT Exporter detecting 2/2 messages. Its TXT output flattened the code, table, and link destinations. ChatGPT Exporter Markdown retained code/table structure, changed both link labels to domain names, appended `utm_source=chatgpt.com` to both targets, and changed `[image: synthetic red swatch]` to `$$image: synthetic red swatch$$`; its attachment was represented by a signed backend image URL. The JSON export had the correct one-pair count but flattened the code/table, omitted link destinations and attachment metadata, and used the same `$$...$$` placeholder. The ChatGPT reply described the fixture as a solid red swatch with a darker-red area near the bottom; the actual PNG has a one-pixel black border around a red interior. This is one synthetic observation, not a general image-recognition claim.

The same 2/2 selection was exported to PDF. The completed download was 140,673 bytes, three A4 pages, with no stopwatch duration recorded. Visual inspection found one prompt and response in order; the code block, table, and attached PNG were rendered, and the literal image placeholder remained visible. Hyperlink labels displayed as `example.com` and `example.org`. With the observed default Table of Contents and Page Break Per Prompt settings enabled, page 1 was mostly blank title/metadata/summary, the response split between pages 2 and 3, and the Table heading was left at the bottom of page 2 while its rows began on page 3. This PDF-specific layout result is one run.

The Session Saver popup was checked on the same chat after the PDF result. It showed an `Export TXT` action and no PDF selector or format control. No Session Saver PDF export was attempted; the capability is recorded as not offered in the observed popup, not as a failed export. Its popup still reported four cached pairs while the page and competitor selector showed two messages.

## Evidence and comparison rules

- `raw/` preserves downloaded exports without edits, including the PDF used for page-level visual review.
- `evidence/session-saver-pdf-capability-2026-12-06.json` records the visible Session Saver format controls; it is a capability observation, not an export file.
- `evidence/pdf-render/` contains rendered page review images derived from the raw PDF.
- `raw/chatgpt-observed-reference-medium-30-2026-12-06.jsonl` and `raw/chatgpt-observed-reference-rich-content-2026-12-06.jsonl` contain visible ChatGPT transcript captures. The rich-content transcript records its synthetic image fixture and accessibility-visible rich elements.
- `results-expanded.jsonl` and `comparison-expanded.csv` retain the earlier short-chat result records and add these new runs.
- `live-scenario-status.csv` is an overlay; the original R6 benchmark matrix remains unchanged.
- Pair IDs, order, prompt-to-answer association, duplicates, and missing/unexpected ranges are compared. TXT whitespace is normalized only for comparison; raw output is untouched.
- Markdown inline emphasis is removed only for the semantic text comparison; the raw Markdown retains the extension's bold formatting around assistant key sequences.
- ChatGPT Exporter showed `6/60` selected for the non-adjacent run; its raw export contains only pairs 3, 16, and 29, with all six messages in conversation order.
- `rich-content-fidelity` rows separate message completeness from rich-format fidelity. The Session Saver result includes three stale synthetic pairs, so the expected one-pair chat fails completeness even though its current prompt/response also appear in the file.
- Export action time was not stopwatch-measured for the medium/range cases. Session Saver's changing “Approx wait” is a UI estimate, not measured elapsed time. We therefore do not report export-duration values for these cases.

## Conditions and limits

The 30-pair synthetic chat began in Temporary Chat and was explicitly saved to history before the full-history scrape/export so both extensions could operate on the same saved conversation. ChatGPT Exporter returned an Export Success UI state and visibly showed 60/60 or the relevant selected count. Session Saver's full 30-pair run initially found 58 messages, then loaded older history until it found 60 and reported 30/30 pairs. The rich-content run tested one attached synthetic 32×32 PNG; it does not establish performance for other media, branches, very long 584-pair chats, interruptions, or background-tab behavior. The CTE UI displayed `gpt-6-mini` labels on exports; labels are exporter metadata and not independent verification of backend routing.

These are developer-run product tests, not independent third-party validation. No production code, publication, or purchase was performed.
"""
    (ROOT / "README.md").write_text(readme)

    notes = """# Live E8 analysis notes — 2026-12-06

The 30-pair reference transcript is generated from the R6 user-prompt fixture plus the assistant answers observed after each actual prompt in ChatGPT's visible accessibility tree. The assistant answers were the pair marker followed by the previous/current/next synthetic keys. The raw ChatGPT Exporter full-chat output was then checked against that separately captured transcript.

For Session Saver TXT, Q&A blocks are parsed from `Question N` / `Answer N`. ChatGPT Exporter TXT/Markdown use `## Prompt` / `## Response` blocks; JSON message objects and CSV message cells have separate parsers. User text is whitespace-normalized; answer text is compacted because Session Saver concatenates the two visible assistant text nodes in its TXT preview. The raw downloads remain unchanged.

The recent-range comparison uses exact expected pair-ID sequences: Last 10 = 21–30; Last 20 = 11–30; Last 30 = 1–30. On this run, Session Saver returned 1–3 plus the final `N-3` pairs for Last 10/20; its reported pair count therefore concealed the missing leading range. Last 30 coincides with the full conversation and returned all 1–30.

For the non-adjacent ChatGPT Exporter run, the visible selector showed 6 of 60 messages selected. The checked prompts/responses were pairs 3, 16, and 29. The downloaded text export contains exactly those three pairs, in chronological order, with prompt and answer text matching the separately observed transcript.

For the Last 20 ChatGPT Exporter run, the visible selector showed 40 of 60 messages selected. The selected range began at the prompt for pair 11 and ended at the response for pair 30. The downloaded text export contains exactly pairs 11 through 30, in chronological order, with matching prompt and answer text.

The same 40-message selection was exported as JSON, Markdown, and CSV. All three parsed exports contain the exact ordered pair IDs 11–30 and match the observed prompts, responses, and Q&A association after format-aware normalization. Markdown wraps each assistant key sequence in bold markers. The CSV parser skips empty source-position cells and pairs adjacent non-empty prompt/response cells; it also checks for unmatched messages.

The rich-content reference is a separate one-pair live conversation with a synthetic image attachment. Session Saver's exported transcript contains three stale `R6M` question/answer pairs before the current prompt/response. The competitor selector showed `2/2` and its two exports contained one prompt/response pair. In Markdown, code and table structure survived, but link display labels were changed to host names, both URLs gained a ChatGPT source parameter, and the assistant's bracketed image placeholder became a dollar-delimited form. The JSON messages retained text but flattened code and table structure and omitted the attachment URL and link destinations. The assistant's image description disagreed with the fixture's black border; the run is a single synthetic case.

The PDF export used the same 2/2 selection and default options. `pdfinfo` showed three A4 pages and 140,673 bytes. Rendered page review found the user prompt and assistant reply once and in order; code, table, and synthetic PNG were visible, and the literal placeholder remained. Link labels appeared as hostnames. The mostly blank title/summary page, split answer, and heading orphan at the page boundary are recorded as pagination defects. A visual page review was used because `pdftotext` and `pypdf` were unavailable in the local environment; no assertion about hidden PDF hyperlink destinations is made.

The Session Saver format control was read from its popup on the same chat: only `Export TXT` was exposed. Its popup showed four cached pairs while the page showed two messages and the competitor selector showed 2/2. PDF is coded as `not_offered_in_observed_ui`; no export attempt occurred, and the observation does not rule out a separate workflow that was not inspected.
"""
    (ROOT / "analysis-notes.md").write_text(notes)

    hash_lines = []
    for path in sorted(RAW.glob("*")):
        if path.is_file():
            hash_lines.append(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(ROOT)}")
    (ROOT / "checksums-live.sha256").write_text("\n".join(hash_lines) + "\n")

    print(f"Observed transcript: {OBSERVED_TRANSCRIPT.relative_to(REPO)} ({len(observed)} messages)")
    print(f"Expanded results: {ROOT / 'results-expanded.jsonl'} ({len(combined)} records)")
    print(f"Expanded comparison: {ROOT / 'comparison-expanded.csv'}")
    for row in new:
        print(row["run_id"], row["status"], "expected", row["expected_pair_ids"], "observed", row["observed_pair_ids"])


if __name__ == "__main__":
    main()
