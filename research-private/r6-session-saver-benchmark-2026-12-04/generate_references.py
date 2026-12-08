#!/usr/bin/env python3
"""Generate deterministic, non-sensitive Session Saver benchmark references."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "references"
OUT.mkdir(parents=True, exist_ok=True)


def write_jsonl(filename: str, records: list[dict]) -> dict:
    payload = "".join(
        json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n"
        for row in records
    )
    target = OUT / filename
    target.write_text(payload, encoding="utf-8")
    return {
        "file": filename,
        "record_count": len(records),
        "sha256": hashlib.sha256(payload.encode("utf-8")).hexdigest(),
    }


def make_pair(prefix: str, number: int, family: str) -> list[dict]:
    turn = f"{prefix}-{number:04d}"
    key = f"KEY-{number:04d}"
    question = (
        f"{turn}-U: Use only synthetic reference key {key}. "
        f"Repeat the previous key KEY-{number - 1:04d} and next key "
        f"KEY-{number + 1:04d} in order, except at conversation boundaries. "
        "Do not consult external facts. This prompt exists only to test exact "
        "message identity, chronology, completeness, and Q&A association."
    )
    answer = (
        f"{turn}-A: The requested synthetic key is {key}; this answer belongs "
        f"to {turn}-U. Neighbor check: previous KEY-{number - 1:04d}; next "
        f"KEY-{number + 1:04d}. Synthetic note: {family}. Keep this complete "
        "sentence and the final marker intact when exporting. "
        f"FINAL-MARKER-{turn}-A."
    )
    return [
        {
            "scenario_family": family,
            "message_id": f"{turn}-U",
            "pair_id": turn,
            "role": "user",
            "branch_id": "main",
            "parent_message_id": None,
            "text": question,
            "media": [],
        },
        {
            "scenario_family": family,
            "message_id": f"{turn}-A",
            "pair_id": turn,
            "role": "assistant",
            "branch_id": "main",
            "parent_message_id": f"{turn}-U",
            "text": answer,
            "media": [],
        },
    ]


def range_ids(prefix: str, start: int, end: int) -> list[str]:
    ids: list[str] = []
    for number in range(start, end + 1):
        ids.extend([f"{prefix}-{number:04d}-U", f"{prefix}-{number:04d}-A"])
    return ids


short_rows = [m for i in range(1, 7) for m in make_pair("R6S", i, "short synthetic text")]
medium_rows = [m for i in range(1, 31) for m in make_pair("R6M", i, "medium synthetic text")]
long_rows = [m for i in range(1, 585) for m in make_pair("R6L", i, "long synthetic text")]

rich_rows = [
    {
        "scenario_family": "rich text",
        "message_id": "R6R-0001-U",
        "pair_id": "R6R-0001",
        "role": "user",
        "branch_id": "main",
        "parent_message_id": None,
        "text": "R6R-0001-U: Return the exact heading, list, code sample, table, and link in the following answer.",
        "media": [],
    },
    {
        "scenario_family": "rich text",
        "message_id": "R6R-0001-A",
        "pair_id": "R6R-0001",
        "role": "assistant",
        "branch_id": "main",
        "parent_message_id": "R6R-0001-U",
        "text": (
            "R6R-0001-A\n"
            "# Synthetic report\n"
            "- Preserve the first list item.\n"
            "- Preserve the second list item.\n\n"
            "~~~python\n"
            "def marker(value):\n"
            "    return f\"R6:{value}\"\n"
            "~~~\n\n"
            "| Field | Expected |\n"
            "| --- | --- |\n"
            "| code | R6-CODE-1 |\n"
            "| link | https://example.invalid/r6-source |\n\n"
            "Reference link: [synthetic source](https://example.invalid/r6-source)\n"
            "FINAL-MARKER-R6R-0001-A."
        ),
        "media": [],
    },
    *make_pair("R6R", 2, "rich text marker"),
    *make_pair("R6R", 3, "rich text marker"),
    *make_pair("R6R", 4, "rich text marker"),
]

media_rows = [
    {
        "scenario_family": "synthetic media",
        "message_id": "R6I-0001-U",
        "pair_id": "R6I-0001",
        "role": "user",
        "branch_id": "main",
        "parent_message_id": None,
        "text": "R6I-0001-U: Inspect the attached synthetic card. Preserve the text and identify one attached image.",
        "media": [{"kind": "user_image", "count": 1, "binary_in_fixture": False}],
    },
    {
        "scenario_family": "synthetic media",
        "message_id": "R6I-0001-A",
        "pair_id": "R6I-0001",
        "role": "assistant",
        "branch_id": "main",
        "parent_message_id": "R6I-0001-U",
        "text": "R6I-0001-A: The fixture contains one user image attachment. FINAL-MARKER-R6I-0001-A.",
        "media": [],
    },
    {
        "scenario_family": "synthetic media",
        "message_id": "R6I-0002-U",
        "pair_id": "R6I-0002",
        "role": "user",
        "branch_id": "main",
        "parent_message_id": None,
        "text": "[Image-only question - 2 images attached]",
        "media": [{"kind": "user_image", "count": 2, "binary_in_fixture": False}],
    },
    {
        "scenario_family": "synthetic media",
        "message_id": "R6I-0002-A",
        "pair_id": "R6I-0002",
        "role": "assistant",
        "branch_id": "main",
        "parent_message_id": "R6I-0002-U",
        "text": "R6I-0002-A: This is the answer to the image-only turn, kept as its own pair. FINAL-MARKER-R6I-0002-A.",
        "media": [],
    },
    {
        "scenario_family": "synthetic media",
        "message_id": "R6I-0003-U",
        "pair_id": "R6I-0003",
        "role": "user",
        "branch_id": "main",
        "parent_message_id": None,
        "text": "R6I-0003-U: Keep this text and the adjacent image attachment marker.",
        "media": [{"kind": "user_image", "count": 1, "binary_in_fixture": False}],
    },
    {
        "scenario_family": "synthetic media",
        "message_id": "R6I-0003-A",
        "pair_id": "R6I-0003",
        "role": "assistant",
        "branch_id": "main",
        "parent_message_id": "R6I-0003-U",
        "text": "R6I-0003-A: [Assistant-generated image]",
        "media": [{"kind": "assistant_generated_image", "count": 1, "binary_in_fixture": False}],
    },
]

branch_rows = [
    {
        "scenario_family": "regenerated branch",
        "message_id": "R6B-U1",
        "pair_id": "R6B-P1",
        "role": "user",
        "branch_id": "root",
        "parent_message_id": None,
        "text": "R6B-U1: Ask for a synthetic answer that can be regenerated.",
        "media": [],
    },
    {
        "scenario_family": "regenerated branch",
        "message_id": "R6B-A1-ORIGINAL",
        "pair_id": "R6B-P1-ORIGINAL",
        "role": "assistant",
        "branch_id": "branch-original",
        "parent_message_id": "R6B-U1",
        "text": "R6B-A1-ORIGINAL: Original synthetic answer. FINAL-MARKER-ORIGINAL.",
        "media": [],
    },
    {
        "scenario_family": "regenerated branch",
        "message_id": "R6B-A1-REGENERATED",
        "pair_id": "R6B-P1-REGENERATED",
        "role": "assistant",
        "branch_id": "branch-regenerated",
        "parent_message_id": "R6B-U1",
        "text": "R6B-A1-REGENERATED: Regenerated synthetic answer. FINAL-MARKER-REGENERATED.",
        "media": [],
    },
    {
        "scenario_family": "regenerated branch",
        "message_id": "R6B-U2",
        "pair_id": "R6B-P2",
        "role": "user",
        "branch_id": "branch-regenerated",
        "parent_message_id": "R6B-A1-REGENERATED",
        "text": "R6B-U2: Continue from the currently selected regenerated branch.",
        "media": [],
    },
    {
        "scenario_family": "regenerated branch",
        "message_id": "R6B-A2",
        "pair_id": "R6B-P2",
        "role": "assistant",
        "branch_id": "branch-regenerated",
        "parent_message_id": "R6B-U2",
        "text": "R6B-A2: Follow-up on the regenerated branch. FINAL-MARKER-R6B-A2.",
        "media": [],
    },
]

file_summaries = [
    write_jsonl("short_6_reference.jsonl", short_rows),
    write_jsonl("medium_30_reference.jsonl", medium_rows),
    write_jsonl("long_584_reference.jsonl", long_rows),
    write_jsonl("rich_4_reference.jsonl", rich_rows),
    write_jsonl("media_3_reference.jsonl", media_rows),
    write_jsonl("branches_regenerated_reference.jsonl", branch_rows),
]

inventory = {
    "fixture_version": 1,
    "synthetic_only": True,
    "generation_is_deterministic": True,
    "files": file_summaries,
    "scenarios": [
        {"scenario_id": "short-text", "file": "short_6_reference.jsonl", "expected_pairs": 6, "expected_messages": 12},
        {"scenario_id": "medium-text", "file": "medium_30_reference.jsonl", "expected_pairs": 30, "expected_messages": 60},
        {"scenario_id": "long-584", "file": "long_584_reference.jsonl", "expected_pairs": 584, "expected_messages": 1168},
        {"scenario_id": "virtualized-long-584", "file": "long_584_reference.jsonl", "expected_pairs": 584, "expected_messages": 1168, "initial_visible_pairs": 40, "history_batch_pairs": 20, "load_delay_ms": 250},
        {"scenario_id": "rich-text", "file": "rich_4_reference.jsonl", "expected_pairs": 4, "expected_messages": 8, "features": ["heading", "list", "code", "table", "link"]},
        {"scenario_id": "mixed-media", "file": "media_3_reference.jsonl", "expected_pairs": 3, "expected_messages": 6, "contains_image_binaries": False},
        {"scenario_id": "last-10", "source": "long-584", "expected_pairs": 10, "expected_messages": 20, "first_pair": 575, "last_pair": 584},
        {"scenario_id": "last-20", "source": "long-584", "expected_pairs": 20, "expected_messages": 40, "first_pair": 565, "last_pair": 584},
        {"scenario_id": "last-30", "source": "long-584", "expected_pairs": 30, "expected_messages": 60, "first_pair": 555, "last_pair": 584},
        {"scenario_id": "position-up", "source": "long-584", "expected_pairs": 292, "expected_messages": 584, "first_pair": 1, "last_pair": 292, "anchor_pair": 292},
        {"scenario_id": "position-down", "source": "long-584", "expected_pairs": 293, "expected_messages": 586, "first_pair": 292, "last_pair": 584, "anchor_pair": 292},
        {"scenario_id": "interrupted-prefix", "source": "long-584", "expected_pairs": 127, "expected_messages": 254, "first_pair": 1, "last_pair": 127, "expected_terminal_status": "incomplete"},
        {"scenario_id": "recovered-full", "source": "long-584", "expected_pairs": 584, "expected_messages": 1168, "expected_terminal_status": "complete", "duplicate_message_ids": 0},
        {"scenario_id": "foreground-background", "source": "long-584", "expected_pairs": 584, "expected_messages": 1168, "run_foreground": True, "run_background": True},
        {"scenario_id": "branch-regeneration", "file": "branches_regenerated_reference.jsonl", "visible_branch_ids": ["R6B-U1", "R6B-A1-REGENERATED", "R6B-U2", "R6B-A2"], "all_branch_ids": ["R6B-U1", "R6B-A1-ORIGINAL", "R6B-A1-REGENERATED", "R6B-U2", "R6B-A2"]},
    ],
}
(OUT / "reference_inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

derived = {
    "source_fixture": "long_584_reference.jsonl",
    "expected_ids": {
        "last_10": range_ids("R6L", 575, 584),
        "last_20": range_ids("R6L", 565, 584),
        "last_30": range_ids("R6L", 555, 584),
        "position_up_inclusive_anchor_292": range_ids("R6L", 1, 292),
        "position_down_inclusive_anchor_292": range_ids("R6L", 292, 584),
        "interrupted_prefix_after_pair_127": range_ids("R6L", 1, 127),
        "recovered_full": range_ids("R6L", 1, 584),
        "background_full": range_ids("R6L", 1, 584),
    },
}
(OUT / "derived_expectations.json").write_text(json.dumps(derived, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"output_directory": str(OUT), "scenario_count": len(inventory["scenarios"]), "files": file_summaries}, indent=2))

