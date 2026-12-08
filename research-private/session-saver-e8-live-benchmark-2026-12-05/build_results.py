#!/usr/bin/env python3
"""Build the explicit scenario-by-product not-run ledger for E8."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

SCENARIOS = [
    ("short_full_6", "Short complete export", "short_6_reference.jsonl"),
    ("medium_full_30", "Medium complete export", "medium_30_reference.jsonl"),
    ("long_dynamic_584", "Long dynamically loaded export", "long_584_reference.jsonl"),
    ("recent_10_20_30", "Last 10, 20, and 30 pairs", "derived_expectations.json"),
    ("position_up_down", "Current-position Up and Down slices", "derived_expectations.json"),
    ("selective_nonadjacent", "Individual and non-adjacent selection", "rich_4_reference.jsonl"),
    ("order_missing_duplicate", "Message completeness and ordering", "long_584_reference.jsonl"),
    ("rich_content", "Code, tables, links, headings, and lists", "rich_4_reference.jsonl"),
    ("image_only_turns", "Image-only user messages and placeholders", "media_3_reference.jsonl"),
    ("foreground_background", "Foreground versus background capture", "long_584_reference.jsonl"),
    ("interrupted_recovery", "Interruption after pair 127 and recovery", "derived_expectations.json"),
    ("formats_timing_actions", "Formats, duration, and manual steps", "reference_inventory.json"),
]

PRODUCTS = [
    {
        "product_id": "session-saver",
        "name": "ChatGPT Session Saver",
        "store_id": "negkdfmbiophoipcalliiemalkghlidj",
        "version": "2.67",
        "state": "installed_scoped_access_confirmed_run_interrupted",
        "scope": "Free; TXT Q&A export; listing includes whole chat, recent 10/20/30 pairs, position slices, and dynamically loaded history.",
        "live_note": "Installed in isolated Chrome profile. Session Saver showed Has access to this site on the temporary ChatGPT page. The first synthetic prompt attempt was interrupted by a Chrome profile switch; submission status is unknown and no export was verified.",
    },
    {
        "product_id": "chatgpt-exporter-highvis",
        "name": "ChatGPT Exporter - ChatGPT to PDF, MD, and more",
        "store_id": "ilmdofdhpnhffldihboadndccenlnfll",
        "version": "6.18.0",
        "state": "not_installed_permission_scope_rejected",
        "scope": "Listing advertises selected content and multiple formats; PDF has a three-per-day free limit.",
        "live_note": "Chrome requested chatgptexporter.com, chat.openai.com, and chatgpt.com. Install canceled; no permission granted.",
    },
    {
        "product_id": "chatgpt-exporter-experimental",
        "name": "ChatGPT Exporter by ChatGPT Extensions",
        "store_id": "ioddojinokkfofhfcmenbodonlbkagii",
        "version": "1.1.2",
        "state": "not_installed_all_sites_scope",
        "scope": "Listing advertises individual selection and multiple formats; listing declares all-sites host access.",
        "live_note": "Not installed; permission scope was outside the approved boundary.",
    },
    {
        "product_id": "ai-toolbox",
        "name": "AI Toolbox: Folders & Prompt Library",
        "store_id": "jlalnhjkfiogoeonamcnngdndjbneina",
        "version": "not_recorded",
        "state": "not_selected_for_install",
        "scope": "E3 lists free single-chat TXT and paid export formats; exact E8 permission prompt not inspected.",
        "live_note": "R3 mentions the name more often than ChatGPT Exporter in its small sample; no runtime test.",
    },
    {
        "product_id": "openai-account-export",
        "name": "OpenAI ChatGPT account data export",
        "store_id": "not_applicable",
        "version": "help-center workflow",
        "state": "not_run_noncomparable_personal_archive",
        "scope": "Account-wide archive, not a one-conversation extension export.",
        "live_note": "Not requested because it would export unrelated account data.",
    },
    {
        "product_id": "manual-copy",
        "name": "Browser manual copy",
        "store_id": "not_applicable",
        "version": "browser workflow",
        "state": "not_run",
        "scope": "No extension permissions; long virtualized completeness unknown.",
        "live_note": "No source conversation existed in the isolated profile.",
    },
]

def session_status(scenario_id):
    if scenario_id == "selective_nonadjacent":
        return (
            "listed_scope_does_not_advertise_arbitrary_message_selection",
            "not_measured",
            "The listing describes whole chat, recent N pairs, and current-position slices. It does not advertise arbitrary non-adjacent message selection. This is not a failed export.",
        )
    if scenario_id == "formats_timing_actions":
        return (
            "not_run_browser_focus_interrupted",
            "unknown",
            "TXT is listed. PDF, Markdown, JSON, and CSV are not listed as Session Saver export formats; unsupported formats were not attempted. The first prompt attempt was interrupted before an export could be verified.",
        )
    if scenario_id == "image_only_turns":
        return (
            "historical_live_report_only_no_new_run",
            "unknown_for_new_run",
            "R6 reports one historical three-pair 2.67 image-only QA pass, about nine seconds, without preserved raw export. Not newly measured in E8.",
        )
    if scenario_id == "foreground_background":
        return (
            "historical_2_66_background_gap_current_2_67_not_retested",
            "unknown_for_current_version",
            "R6 reports a hidden Last 20 with four intervening source pairs missing on 2.66. Current 2.67 background behavior was not newly retested.",
        )
    return (
        "not_run_browser_focus_interrupted",
        "unknown",
        "No synthetic ChatGPT conversation or export was verified in this wave. The first prompt attempt was interrupted when Chrome focus returned to the personal profile; whether ChatGPT accepted the prompt is unverified. No export action was observed.",
    )

def status_for(product, scenario_id):
    if product["product_id"] == "session-saver":
        return session_status(scenario_id)
    if product["product_id"] == "chatgpt-exporter-highvis":
        return (
            "not_run_permission_scope_rejected",
            "unknown",
            "Install was canceled before use because Chrome requested access to chatgptexporter.com and chat.openai.com as well as chatgpt.com.",
        )
    if product["product_id"] == "chatgpt-exporter-experimental":
        return (
            "not_run_all_sites_host_access_disclosed",
            "unknown",
            "No install was attempted; the listing declares all-sites host access.",
        )
    if product["product_id"] == "ai-toolbox":
        return (
            "not_run_not_selected_for_install",
            "unknown",
            "No install or permission review was performed in E8.",
        )
    if product["product_id"] == "openai-account-export":
        return (
            "not_run_scope_mismatch",
            "not_comparable",
            "Account-wide export is not a one-chat extension workflow and could expose unrelated account history.",
        )
    return (
        "not_run_no_source_conversation",
        "unknown",
        "No synthetic source conversation exists in the isolated profile yet.",
    )

records = []
for product in PRODUCTS:
    for scenario_id, scenario_name, reference in SCENARIOS:
        status, outcome, note = status_for(product, scenario_id)
        records.append({
            "record_id": f"E8-{product['product_id']}-{scenario_id}",
            "evidence_class": "scenario_not_run_or_historical_context",
            "scenario_id": scenario_id,
            "scenario": scenario_name,
            "reference_inventory": f"references/{reference}",
            "product_id": product["product_id"],
            "product_name": product["name"],
            "store_id": product["store_id"],
            "version": product["version"],
            "status": status,
            "performance_outcome": outcome,
            "expected_message_ids": None,
            "observed_message_ids": None,
            "missing_ids": None,
            "duplicate_ids": None,
            "order_match": None,
            "q_and_a_match": None,
            "duration_seconds": None,
            "manual_actions": None,
            "raw_export": None,
            "claim_or_context": note,
        })

with (ROOT / "results.jsonl").open("w", encoding="utf-8", newline="\n") as handle:
    for record in records:
        handle.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")

with (ROOT / "scenario-matrix.csv").open("w", encoding="utf-8", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=[
        "scenario_id", "scenario", "reference_inventory", "product_id",
        "store_id", "version", "status", "performance_outcome", "raw_export"
    ])
    writer.writeheader()
    for record in records:
        writer.writerow({key: record[key] for key in writer.fieldnames})

print(f"Wrote {len(records)} scenario-product rows across {len(SCENARIOS)} scenarios and {len(PRODUCTS)} candidates.")
