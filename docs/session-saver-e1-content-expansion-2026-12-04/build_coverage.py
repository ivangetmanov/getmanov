#!/usr/bin/env python3
"""Reconcile the existing R2 scenario/page matrices for E1 without modifying them."""

from __future__ import annotations

import csv
import re
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
R2 = ROOT / "docs" / "session-saver-r2-research-2026-12-04"
OUT = Path(__file__).resolve().parent / "scenario-content-coverage.csv"

NEW_EXPORT = "/notes/find-chatgpt-conversation-in-data-export/"
NEW_MISSING = "/notes/find-missing-chatgpt-conversation/"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def scenario_ids(value: str) -> list[str]:
    found: list[str] = []
    for start, end in re.findall(r"S(\d{2})(?:-S?(\d{2}))?", value or ""):
        first = int(start)
        last = int(end) if end else first
        found.extend(f"S{number:02d}" for number in range(first, last + 1))
    return found


scenarios = read_csv(R2 / "scenario_matrix.csv")
pages = read_csv(R2 / "current_page_coverage.csv")
page_by_scenario: dict[str, list[dict[str, str]]] = defaultdict(list)
for page in pages:
    for scenario_id in scenario_ids(page.get("scenario_ids", "")):
        page_by_scenario[scenario_id].append(page)

# Editorial routing derived from R2's completed inventory and current ownership.
# Groups distinguish new E1 routes, E2 additions to current pages, E3 reference
# resources, and evidence that must precede a public accuracy claim or utility.
routes: dict[str, tuple[str, str, str, str, str]] = {}


def route(
    ids: str,
    owner: str,
    status: str,
    decision: str,
    target: str,
    rationale: str,
) -> None:
    for scenario_id in ids.split():
        routes[scenario_id] = (owner, status, decision, target, rationale)


route(
    "S01",
    "No new asset",
    "Adequate for the narrow active one-chat task",
    "Retain existing coverage",
    "/notes/export-single-chatgpt-conversation/; /notes/export-chatgpt-chats-as-txt/; /tools/session-saver/",
    "A02, A09, A10, A23, and the product page already distinguish one active conversation and searchable TXT/Q&A use. Keep the account-export boundary clear.",
)
route(
    "S02 S04 S11 S13 S14 S15 S16 S42 S43 S48",
    "Evidence first; E2 owns current-page additions",
    "Partial; accuracy, rich-content, or compatibility evidence remains incomplete",
    "Do not create a completeness claim or validator yet",
    "Benchmark method and dated compatibility evidence; relevant E2 owners A01/A03/A04/A08/A13/A16",
    "A repeatable source-to-output benchmark must check first, middle, final, order, and relevant rich content. A nonzero pair count or a narrow hotfix test is not a completeness oracle. Keep product limitations explicit.",
)
route(
    "S03 S05 S06 S07 S08 S09 S10 S12",
    "E2 — existing practical guides/product page",
    "Existing coverage; some mode boundaries and fidelity details need clarification",
    "Use the existing page and add only the missing factual detail",
    "A02/A03/A04/A07/A08/A09/A10/A15/A21 as mapped in the R2 page inventory",
    "The objective is already represented by a current one-chat, manual-copy, PDF, or Q&A page. Clarify selection/pair boundaries and link to adjacent tasks instead of adding a synonym page.",
)
route(
    "S17",
    "E2 — A06 account-export guide",
    "Partial; current eligibility and viewer workflow need refresh",
    "Update existing account-export guidance",
    "/notes/chatgpt-data-export-vs-single-chat-export/",
    "The account-level export task already has a home. Refresh official availability and current ZIP/viewer facts; no separate full-history backup page is justified.",
)
route(
    "S18",
    "E1 — new standalone resource",
    "Brief coverage in a broad comparison; post-download task lacked a how-to",
    "Create focused export-viewer guide",
    NEW_EXPORT,
    "Finding one conversation after downloading an account ZIP is a distinct task with its own steps, local archive privacy boundary, expected result, and limitation. R2 K15 and the December 4 viewer-related refinements support a focused guide; this is not volume evidence.",
)
route(
    "S19 S20",
    "E2 — A06; E3 for neutral method comparison",
    "Partial; selective/date/project extraction and workspace scope are not equivalent to viewer search",
    "Add bounded decision guidance; leave tool comparisons to E3",
    "/notes/chatgpt-data-export-vs-single-chat-export/",
    "The export viewer supports locating included conversations, not a documented selected-chat extraction workflow. Project files and account-scope claims need current official eligibility and separate method evidence.",
)
route(
    "S21 S22 S23 S47",
    "E3 — category and competitor reference",
    "Partial or absent for cross-tool/bulk jobs",
    "Cover in a neutral category resource; do not position Session Saver as the solution",
    "E3-owned comparison/reference resource",
    "Bulk conversion, cross-platform search, archive organization, and scheduled backups are category jobs. Preserve vendor-claim labels and avoid a competing E1 comparison page.",
)
route(
    "S24 S25 S26 S28",
    "E1 — new standalone missing-chat guide; E2 links from A05/A06",
    "Partial or superficial in current broad export/temporary-chat pages",
    "Create one state-based missing-chat decision guide",
    NEW_MISSING,
    "Finding a missing item requires distinguishing account/workspace, search, locked, archived, temporary, service, and deleted states. This independent troubleshooting task is broader than export-method choice; deleted and closed temporary chats have explicit no-recovery boundaries.",
)
route(
    "S27",
    "E2 — A05 temporary-chat guide",
    "Existing topic; current first-party lifecycle needs refresh",
    "Refresh the existing save-before-leaving instructions",
    "/notes/save-export-chatgpt-temporary-chat/",
    "A05 already owns saving an active Temporary Chat. Update from current OpenAI guidance; do not create another temporary-chat URL.",
)
route(
    "S29 S30 S31 S45 S46",
    "E2 — A06 account-export and transfer guidance",
    "Partial; transfer/merge/managed-workspace boundaries need current official detail",
    "Update A06; do not split account migration into another E1 page",
    "/notes/chatgpt-data-export-vs-single-chat-export/",
    "The official workflow makes export JSON available as reference but does not recreate chat records, sidebar, account settings, or workspace access. Eligibility varies by account and workspace. This is an existing method-hub addition.",
)
route(
    "S32 S33",
    "E2 — A22 context-reuse guide",
    "Partial; raw TXT is not a stateful handoff brief",
    "Add a handoff checklist to A22; defer a new URL",
    "/notes/why-long-chatgpt-chats-are-hard-to-reuse-later/",
    "R2 assigns the reusable handoff template to A22 first. K22 is a medium-priority hypothesis without measured volume or a verified distinct query cluster; avoid duplicating the reuse article.",
)
route(
    "S34 S35 S36 S37 S38 S39",
    "E2 — existing audience, format, and mobile guides",
    "Existing task coverage with bounded fidelity/policy details",
    "Add a concise factual subsection only where evidence is current",
    "A08/A09/A10/A11/A17/A18/A19/A21 as mapped in R2",
    "Study notes, provenance, creative archives, knowledge-base transfer, PDF, and mobile are already represented. Keep raw transcript separate from generated study aids and do not assert fidelity or compliance outcomes without tests.",
)
route(
    "S40 S41",
    "E2 — A13/A20 privacy and permission guides",
    "Partial; local-processing statements and Store disclosures need objective wording",
    "Refresh existing privacy/permission pages",
    "/notes/is-chatgpt-export-extension-safe/; /notes/how-browser-extensions-read-active-chatgpt-page/",
    "The topic has existing dedicated pages. Distinguish stated policy, Chrome permission/data disclosures, and independently observed network behavior; do not create a competing privacy guide.",
)
route(
    "S44",
    "E2 — A01/A03 and product page",
    "Partial; saved-run recovery does not verify source completeness",
    "Clarify resumability and partial-result limits",
    "/notes/export-long-chatgpt-chats/; /notes/save-long-chatgpt-conversation-without-scrolling/",
    "Existing pages cover long chats and product behavior. Explain that recovering a partial run is not proof that the source was fully captured.",
)

expected_ids = {f"S{number:02d}" for number in range(1, 49)}
actual_ids = {row["scenario_id"] for row in scenarios}
if actual_ids != expected_ids:
    raise SystemExit(f"R2 input did not contain the expected S01-S48 set: {sorted(actual_ids)}")
if len(scenarios) != 48:
    raise SystemExit(f"Expected 48 source scenarios; found {len(scenarios)}")

fieldnames = [
    "scenario_id",
    "user_objective",
    "conversation_state",
    "ordered_scenario_profile_original",
    "evidence_refs_original",
    "existing_page_ids_from_r2",
    "existing_urls_from_r2",
    "existing_titles_from_r2",
    "existing_coverage_status",
    "r2_uncovered_or_underserved_need",
    "product_fit_from_r2",
    "coverage_decision",
    "owner",
    "content_asset_decision",
    "target_url_or_asset",
    "genuinely_new_information_or_subtask",
    "retrieval_entry_point",
    "evidence_note_and_limit",
]

with OUT.open("w", encoding="utf-8", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=fieldnames)
    writer.writeheader()
    for scenario in scenarios:
        scenario_id = scenario["scenario_id"]
        matched = page_by_scenario.get(scenario_id, [])
        page_ids = list(dict.fromkeys(page["page_id"] for page in matched))
        urls = list(dict.fromkeys(page["current_url"] for page in matched))
        titles = list(dict.fromkeys(page["title"] for page in matched))
        gaps = list(dict.fromkeys(
            page["uncovered_or_underserved_need"].strip()
            for page in matched
            if page.get("uncovered_or_underserved_need", "").strip()
        ))
        product_fit = list(dict.fromkeys(
            page["product_fit_as_currently_framed"].strip()
            for page in matched
            if page.get("product_fit_as_currently_framed", "").strip()
        ))
        if scenario_id in routes:
            owner, status, decision, target, rationale = routes[scenario_id]
        elif matched:
            owner = "E2 — existing article owner"
            status = "Partial or section-level; see mapped page gap"
            decision = "Keep existing URL; add only if the named gap is material"
            target = "; ".join(urls)
            rationale = "The existing R2 page mapping is retained. This scenario does not independently justify a new URL; evaluate the listed uncovered need within the existing article."
        else:
            owner = "Research triage"
            status = "No mapped article in the R2 inventory"
            decision = "Do not create a page from scenario presence alone"
            target = "Reassess only with first-party evidence or a distinct task"
            rationale = "No current page mapping was present in R2; the scenario alone is not sufficient to justify a new resource."
        if scenario_id in {"S24", "S26", "S28"}:
            status = "Related boundary covered by the E1 missing-chat guide; existing owner remains relevant"
            rationale += " The new page handles this as a state within missing-chat triage, not as a separate archive/deletion/Temporary Chat article."
        if scenario_id == "S28":
            rationale += " A05 remains the owner of the active Temporary Chat save workflow."
        writer.writerow({
            "scenario_id": scenario_id,
            "user_objective": scenario["user_objective"],
            "conversation_state": scenario["conversation_state"],
            "ordered_scenario_profile_original": scenario["ordered_scenario_profile"],
            "evidence_refs_original": scenario["evidence_refs"],
            "existing_page_ids_from_r2": "; ".join(page_ids),
            "existing_urls_from_r2": "; ".join(urls),
            "existing_titles_from_r2": "; ".join(titles),
            "existing_coverage_status": status,
            "r2_uncovered_or_underserved_need": (
                " | ".join(gaps)
                if gaps
                else (
                    "R2 lists no specific uncovered need for the mapped page(s)."
                    if matched
                    else "No R2 page row maps this scenario; see its preserved profile and recommended content form."
                )
            ),
            "product_fit_from_r2": " | ".join(product_fit) if product_fit else "No product-fit statement in a mapped page row; retain the original scenario profile and do not infer a new capability.",
            "coverage_decision": decision,
            "owner": owner,
            "content_asset_decision": rationale,
            "target_url_or_asset": target,
            "genuinely_new_information_or_subtask": rationale,
            "retrieval_entry_point": scenario["user_objective"],
            "evidence_note_and_limit": "Original R2 evidence refs are preserved verbatim. Search observations are dated context, not search volume; hypothetical LLM query gaps are not observed retrieval traces.",
        })

print(f"Wrote {len(scenarios)} reconciled rows to {OUT}")
