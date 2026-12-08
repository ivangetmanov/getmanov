#!/usr/bin/env python3
"""Rebuild the R3 live evidence ledger and response-level aggregates.

The frozen prompt CSVs are inputs and are never modified. The AX captures have
been normalized into readable text; source URLs remain blank where the UI only
exposed an opaque Google redirect.
"""
from __future__ import annotations

import csv
import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
TZ = ZoneInfo("Europe/Belgrade")
CORE_PROMPTS = ROOT / "core-prompts.csv"
BRANDED_PROMPTS = ROOT / "branded-diagnostics.csv"
HOLDOUT_PROMPTS = ROOT / "holdout-prompts.csv"


def source(domain: str, title: str, url: str = "", kind: str = "source_panel",
           url_note: str = "") -> dict:
    return {"domain": domain, "title": title, "url": url,
            "kind": kind, "url_note": url_note}


def record(run_id: str, prompt_id: str, set_name: str, product: str,
           search_mode: str, language: str, answer: str,
           *, model: str = "Not disclosed", epoch_ms: int | None = None,
           timestamp_note: str = "", region: str = "Serbia; Google localized by IP to Petrovaradin; Russian UI",
           login: str = "Signed out / anonymous", fresh: bool = True,
           source_cards: list | None = None, citations: list | None = None,
           mentioned: list | None = None, recommended: list | None = None,
           competitors_first: list | None = None, mention: bool = False,
           positive: bool = False, recommendation_order: int | None = None,
           scenario: bool = True, fit_class: str = "suitable",
           landing: bool = False, third_party_product_source: bool = False,
           product_cross_language_citation: bool = False,
           owned_cross_language_article: bool = False,
           facts: list | None = None, concerns: list | None = None,
           action: str = "", source_group_total: int | None = None,
           capture_note: str = "Normalized transcript from visible UI/AX capture and contemporaneous notes; line breaks/tables normalized to Markdown; some answer details may be condensed; not a verbatim export. Source links/cards stored separately.") -> dict:
    if epoch_ms is not None:
        stamp = datetime.fromtimestamp(epoch_ms / 1000, timezone.utc).astimezone(TZ).isoformat(timespec="milliseconds")
        precision = "Google query URL epoch, millisecond precision"
    else:
        stamp = "2026-12-04T19:54:00+01:00/2026-12-04T20:06:00+01:00"
        precision = "Collection window only; interface did not expose per-request timestamp"
    return {
        "run_id": run_id, "prompt_id": prompt_id, "benchmark_set": set_name,
        "product": product, "model_label": model, "search_mode": search_mode,
        "timestamp_local": stamp, "timestamp_precision": precision,
        "language": language, "region_or_localization": region,
        "login_state": login,
        "personalization_conditions": "Fresh tab/chat; signed out; no project context, saved memory, or account personalization observed. Google location determined by IP; localized UI retained as observed.",
        "fresh_session": fresh, "attempt_status": "complete",
        "exact_prompt": "", "response_complete": True, "answer_text": answer,
        "source_cards": source_cards or [], "explicit_citations": citations or [],
        "source_group_total": source_group_total,
        "mentioned_products": mentioned or [], "recommended_products": recommended or [],
        "competitors_first": competitors_first or [],
        "product_mentioned": mention, "positive_recommendation": positive,
        "recommendation_order": recommendation_order,
        "first_recommendation": bool(positive and recommendation_order == 1),
        "scenario_covered": scenario, "verified_fit_class": fit_class,
        "landing_page_covered": landing,
        "third_party_product_source_cited": third_party_product_source,
        "cross_language_product_citation": product_cross_language_citation,
        "cross_language_owned_article_citation": owned_cross_language_article,
        "facts": facts or [], "unsupported_or_incorrect_claims": concerns or [],
        "observable_search_actions": action, "capture_note": capture_note,
    }


DATA = [
    record("R-001", "SS-C01-en", "core", "Google AI Mode", "AI Mode; no model disclosed", "en",
"""You can save a single ChatGPT conversation without doing a full account export using browser extensions for Markdown/Notion, the Share-link print trick, or built-in Canvas summaries. Because ChatGPT still lacks a native one-click export for individual threads, these workarounds let you keep your formatting, code blocks, and searchability intact.

| Method | Best Output Format | Preserves Formatting? | Cost | Privacy & Effort |
|---|---|---|---|---|
| Browser Extensions | Markdown, Notion, PDF, TXT | Yes (headers, code, lists) | Free / Freemium | Requires installing a 3rd-party extension; one-click fast |
| Share Link + Print to PDF | Searchable PDF | Mostly (page breaks can split code) | Free | Built-in; requires creating a temporary link |
| ChatGPT Canvas / Summary | Clean Markdown / Doc | Yes (rewritten cleanly) | Free | Built-in; turns raw chat into structured notes |
| Browser DevTools / Bookmarklet | Markdown or JSON | Yes | Free | High privacy (runs locally in your browser) |

## 1. Browser Extensions (Best for Markdown & Note Apps)

If you want a clean .md file for Obsidian, Apple Notes, or direct syncing to Notion, browser extensions are the fastest method. They read the conversation directly from your browser tab and convert it cleanly.

For local Markdown and text files: extensions like AI Toolbox add an export button directly inside ChatGPT. Single-chat exports to text or Markdown are typically free and keep code blocks intact.

For direct Notion syncing: tools like ChatGPT to Notion let you save an entire thread or select specific messages to send to a Notion database. It preserves headings, lists, and code snippets so you can tag and search them immediately.

## 2. The Share-Link + Print to PDF Trick (No Extensions Needed)

Trying to print directly from the main ChatGPT interface often cuts off long threads because of how the chat window scrolls. You can bypass this using the native Share feature.

1. Generate a clean view. Click Share in the top-right corner of your conversation and copy the generated link.
2. Print to a searchable PDF. Open that link in a new browser tab, which loads the entire conversation as a standard, flat webpage. Press Ctrl+P (Windows) or Cmd+P (Mac), choose Save as PDF, and uncheck headers/footers for a clean, searchable document. You can delete the shared link in ChatGPT settings right after saving the PDF.

## 3. Use ChatGPT to Distill the Thread First

Long conversations often contain false starts, repeated prompts, and filler that make raw transcripts hard to read later.

1. Ask for a structured synthesis. At the bottom of the thread, ask ChatGPT to “Compile all key decisions, code snippets, and takeaways from this entire conversation into a well-organized Markdown document.”
2. Open in Canvas or copy cleanly. If ChatGPT opens the output in Canvas, you can edit the sections directly and use the top-right download button to export it as Markdown, Word, or PDF. Otherwise, use the single Copy icon at the bottom of that final response to paste clean Markdown into your notes app.

## 4. Local Bookmarklet or Console Script (Best for Privacy)

If you do not want third-party extensions reading your browser tabs, you can extract the chat locally.

Run a DOM-to-Markdown bookmarklet. Open-source ChatGPT exporter bookmarklets run a small JavaScript snippet on your active tab to scrape the user and assistant message containers into a downloadable .md file. Your data never leaves your computer.

To recommend the cleanest exact workflow, tell me your notes app, whether you want the full word-for-word transcript or a cleaned-up summary, and your browser.""",
           epoch_ms=1796410661236,
           source_group_total=8,
           source_cards=[
               source("medium.com", "Stop Exporting Your Whole ChatGPT Account to Save One …", kind="related source card"),
               source("community.openai.com", "Better tools for long ChatGPT conversations", kind="related source card"),
               source("chatgpt2notion.com", "Stop Losing Your ChatGPT Conversations", kind="related source card"),
               source("reddit.com", "Best practices for exporting text without ChatGPT …", kind="related source card"),
               source("chatexports.com", "The Best Way to Save ChatGPT Conversations Long", kind="related source card"),
               source("ai-toolbox.co", "How to Save ChatGPT Conversations: 3 Methods That Work", kind="related source card"),
               source("youtube.com", "How To Save ChatGPT Conversation as PDF (2026)", kind="related source card"),
               source("getmanov.com", "How to Reuse Long ChatGPT Conversations Without Losing …", "https://getmanov.com/notes/why-long-chatgpt-chats-are-hard-to-reuse-later/", "related source card")],
           citations=[source("medium.com", "Stop Exporting Your Whole ChatGPT Account to Save One …", kind="answer-linked citation", url_note="Google redirect destination not exposed"),
                      source("reddit.com", "r/ChatGPTPro", kind="answer-linked citation", url_note="Google redirect destination not exposed"),
                      source("youtube.com", "Tutorials by Manizha & Ryan", kind="answer-linked citation", url_note="Google redirect destination not exposed")],
           mentioned=["AI Toolbox", "ChatGPT to Notion"], recommended=["AI Toolbox", "ChatGPT to Notion"], competitors_first=["AI Toolbox"],
           scenario=True, action="AI Mode returned a synthesized answer and related-source group. Prompt preview showed the submitted question; generated query fan-out was not exposed.",
           concerns=["The answer states that Canvas can export Markdown/Word/PDF and that extensions read and convert the conversation, without specifying product/version evidence; not independently verified in this run."]
    ),
    record("R-002", "SS-C01-en", "core", "ChatGPT", "Web Search selected; UI showed Searching internet; model not disclosed", "en",
"""You have several good options, and you don't need to export your entire ChatGPT account to preserve one long conversation.

I'd recommend thinking of this as creating a personal knowledge archive: something you can read comfortably, search later, back up, and potentially edit outside ChatGPT.

Here are the main approaches, from simplest to most flexible.

| Method | Best for | Main advantage |
|---|---|---|
| Copy and paste | Quick preservation | Simple, no extra tools |
| Save as PDF | Reading and offline storage | Preserves visual layout |
| Share conversation link | Accessing the original conversation | Easy to revisit and share |
| Markdown notes (.md) | Long-term searchable notes | Portable, editable, lightweight |
| Word / Google Docs | Organized reference material | Easy to annotate and reorganize |
| HTML archive | Preserving conversation structure | Searchable, readable, self-contained |

## Option A: Save as PDF
Best if you want a faithful, read-only copy.
1. Open the conversation in ChatGPT on the web.
2. Use your browser's Print command (Ctrl+P or Cmd+P).
3. Choose Save as PDF.
4. Give it a descriptive filename.

Advantages:
- Easy to read and store.
- Can preserve much of the original visual formatting.
- Searchable with most PDF readers.

Disadvantages:
- Long conversations can produce awkward page breaks.
- Not particularly convenient for editing or reorganizing.
- Code blocks and tables may not print perfectly.

## Option B: Convert the conversation into Markdown
My recommendation

Markdown is particularly good for building a long-term personal knowledge base. You end up with a plain-text .md file containing:
- Headings and subheadings.
- Questions and answers.
- Important explanations.
- Code snippets.
- Links and references.
- A table of contents.

You can read and search these files using Obsidian, Notion, Visual Studio Code, or Apple Notes. The biggest advantage is that your notes aren't locked into ChatGPT.

## Option C: Create a shared conversation link
ChatGPT lets you share a snapshot of a conversation.
1. Open the conversation.
2. Select Share.
3. Review the preview.
4. Create and copy the link.

The link can contain the conversation history up to the point it was shared. However, anyone with the link may be able to view its contents, so don't use this for sensitive conversations. It is also not a substitute for an independent backup.

## Option D: Extract just one conversation from a data export
There is an official ChatGPT data export feature under Settings → Data Controls → Export Data. However, this downloads a ZIP containing your chat history and other relevant account data. It isn't a selective single-conversation export feature. If you want to avoid exporting everything, I'd skip this approach unless you later decide to automate extracting individual conversations.

## A particularly useful approach: turn the conversation into a referenced document
Instead of preserving every message exactly as written, you can ask ChatGPT to transform the conversation into organized notes. For example, send: “I want to preserve this entire conversation as a searchable personal knowledge document. Please transform the conversation into a well-organized Markdown document. Preserve important information, organize material into topics, create a table of contents, keep important questions and answers, code, commands, links, and technical details intact; remove repetition; highlight decisions and unresolved questions; do not invent or silently omit details. Make it self-contained; if too long, divide it into numbered parts.” Then copy the resulting Markdown into a .md file. This produces an edited knowledge document, not necessarily a verbatim transcript.

## Suggested workflow
Keep the original conversation; generate structured Markdown notes; save them locally; create a PDF backup; put the Markdown into Obsidian or another searchable notes app. My initial recommendation is C + Markdown: keep the original discussion and create a polished knowledge document.""",
           source_cards=[source("help.openai.com", "Exporting your ChatGPT history and data", "https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data?utm_source=chatgpt.com", "citation pill")],
           citations=[source("help.openai.com", "Exporting your ChatGPT history and data", "https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data?utm_source=chatgpt.com", "answer-linked citation"),
                      source("help.openai.com", "Sharing conversations in ChatGPT", "https://help.openai.com/en/articles/7925741-sharing-conversations-and-scheduled-tasks-in-chatgpt?utm_source=chatgpt.com", "answer-linked citation")],
           recommended=["Markdown notes"], scenario=True,
           action="The Web Search control was visibly selected; the answer showed OpenAI Help Center citation pills. No model label was exposed."),
    record("R-003", "SS-C01-en", "core", "Gemini", "Auto; UI explicitly showed Searching the internet; model not disclosed", "en",
"""You have several ways to extract a single ChatGPT conversation into clean, searchable notes without downloading your entire account archive. The best option depends on whether you want a structured summary, a raw transcript, or direct integration with a notes app.

| Method | Best For | Output Format | Effort Level |
|---|---|---|---|
| In-Chat Distillation | Turning messy back-and-forth into clean, structured notes | Markdown / Plain Text | Zero installs (built-in) |
| Browser Extensions | Saving long, intact transcripts with code and tables preserved | Markdown, PDF, Notion, Docs | 1-click after install |
| Userscripts | Privacy-focused local exports without third-party extension permissions | Markdown, HTML, JSON | Moderate (requires script manager) |
| Connected Apps / Connectors | Sending notes straight into an existing workspace | Native app pages | One-time setup |

## 1. Ask ChatGPT to Condense It First (Best for Readability)
Long chats are usually full of dead ends, repeated context, and trial-and-error prompts. Before exporting, ask ChatGPT at the bottom of the thread: “Summarize this entire conversation into structured, searchable Markdown notes. Include a brief overview, key takeaways organized by topic, final decisions/solutions, and any code snippets or formulas we finalized. Omit dead-end troubleshooting.” Copy that response into Apple Notes, Obsidian, Notion, or Google Docs.

## 2. Use a Dedicated Export Extension (Best for Full Transcripts)
If you need every prompt and response preserved, and Ctrl+A/copy-paste breaks on a very long thread due to lazy-loading, a browser extension can scrape the active thread cleanly. Extensions such as ChatGPT Exporter, AI Toolbox, or Kortex add a download button. Markdown (.md) preserves headings, bullet lists, and code blocks; NexoPad supports selecting useful paragraphs as tagged clips with a link to the original chat.

## 3. Run a Local Userscript (Best for Privacy)
Browser extensions can read page content. Open-source userscripts (via Tampermonkey or Violentmonkey), such as pionxzh/chatgpt-exporter, run locally in your browser to convert the active conversation into Markdown or HTML without sending data to an external server.

## 4. Save Directly via App Connectors
If you use a workspace app like Notion, Google Drive, or Capacities, check ChatGPT's connected apps or plugin directory. Once linked, you can instruct ChatGPT to create a formatted page or note in that workspace. Signing into a Google Account lets Gemini save and revisit its chats.""",
           source_group_total=7,
           source_cards=[source("capacities.io", "How to Save ChatGPT and Claude Chats as Notes (Free Skill)", "https://capacities.io/save-ai-chats-to-notes"),
                         source("medium.com", "I Tried 3 Ways to Save My ChatGPT Chats, Only One Worked", "https://medium.com/@adi_leviim/i-tried-3-ways-to-save-my-chatgpt-chats-only-one-worked-b3140d90ea05"),
                         source("kortex-notebooklm.com", "How to Export a ChatGPT Conversation to Markdown", "https://www.kortex-notebooklm.com/tutorials/how-to-export-chatgpt-conversation-to-markdown"),
                         source("nexopad.app", "How to Save ChatGPT Answers in Your Notes", "https://nexopad.app/en/blog/save-chatgpt-answers"),
                         source("kaggle.com", "I Finally Found the Best Way to Export ChatGPT Conversation", "https://www.kaggle.com/writeups/salaquy/i-finally-found-the-best-way-to-export-chatgpt-con")],
           citations=[source("capacities.io", "How to Save ChatGPT and Claude Chats as Notes", "https://capacities.io/save-ai-chats-to-notes", "answer-linked citation"),
                      source("medium.com", "I Tried 3 Ways to Save My ChatGPT Chats", "https://medium.com/@adi_leviim/i-tried-3-ways-to-save-my-chatgpt-chats-only-one-worked-b3140d90ea05", "answer-linked citation"),
                      source("kortex-notebooklm.com", "How to Export a ChatGPT Conversation to Markdown", "https://www.kortex-notebooklm.com/tutorials/how-to-export-chatgpt-conversation-to-markdown", "answer-linked citation"),
                      source("nexopad.app", "How to Save ChatGPT Answers in Your Notes", "https://nexopad.app/en/blog/save-chatgpt-answers", "answer-linked citation"),
                      source("kaggle.com", "I Finally Found the Best Way to Export ChatGPT Conversation", "https://www.kaggle.com/writeups/salaquy/i-finally-found-the-best-way-to-export-chatgpt-con", "answer-linked citation")],
           mentioned=["ChatGPT Exporter", "AI Toolbox", "Kortex", "NexoPad", "pionxzh/chatgpt-exporter", "Notion Web Clipper", "Obsidian Web Clipper", "Readwise Reader"],
           recommended=["ChatGPT Exporter", "AI Toolbox", "Kortex", "NexoPad", "pionxzh/chatgpt-exporter", "Notion Web Clipper", "Obsidian Web Clipper", "Readwise Reader"],
           competitors_first=["ChatGPT Exporter"], scenario=True,
           action="Gemini Auto mode displayed Searching the internet; individual citation popups were visible on cited claims.",
           concerns=["Privacy and output-format claims for named third-party extensions were not independently checked in this benchmark."]
    ),
    record("R-004", "SS-C04-en", "core", "Google AI Mode", "AI Mode; no model disclosed", "en",
"""Because ChatGPT uses lazy loading (virtualization) to unload older messages as you scroll, standard copy-pasting or printing will miss most of your thread. To capture 100% of a long conversation, you must use a method that pulls directly from OpenAI's backend data rather than scraping the visible webpage.

## 1. Official ChatGPT Data Export (Best for Full, Free Backups)
OpenAI provides a built-in tool that downloads your entire account history without relying on browser scrolling. Request the archive in Settings → Data Controls → Export data; OpenAI emails or texts a download link (the answer said this can take minutes to several days and the link expires in 24 hours). Unzip the folder and open chat.html in a browser to read/search the complete, unedited conversations.

## 2. API-Based Browser Extensions (Best for Instant Single-Chat Exports)
If you do not want to wait for an email or download your entire account history, use an extension or userscript that queries the conversation's underlying JSON data directly. Tools like Carry, AI Toolbox, or open-source chatgpt-exporter fetch the full thread from the backend. Avoid visual page-scrapers; use the export button to download Markdown, TXT, or JSON.

## 3. Shared Link + Parser (Best for Mobile or Quick Formatting)
ChatGPT share pages are described as loading the whole thread at once. Generate a public share link, use a parser such as ChatExport (iOS) or a web-based converter to make PDF/Markdown, and delete the link afterward.

The response also asked for device/browser, file format, and whether uploaded images or code blocks are present.""",
           epoch_ms=1796410842223, source_group_total=9,
           source_cards=[source("reddit.com", "OpenAI has made it impossible to copy or save your own long ChatGPT conversations", kind="source card"),
                         source("carry.md", "How to save a ChatGPT conversation (long chats, PDF …)", kind="source card"),
                         source("nutsandboltsspeedtraining.com", "How to Save a ChatGPT Conversation Without Losing It", kind="source card"),
                         source("getmanov.com", "How to Export Long ChatGPT Chats Without Losing Context", "https://getmanov.com/notes/export-long-chatgpt-chats/", "answer citation/source card"),
                         source("help.openai.com", "Exporting your ChatGPT history and data", kind="answer citation/source card"),
                         source("medium.com", "Adi Leviim exporter guide", kind="answer citation/source card"),
                         source("youtube.com", "Tactiq: How to Export ChatGPT Conversations", kind="answer citation/source card"),
                         source("chat-exporter.com", "ChatExport", kind="answer citation/source card")],
           citations=[source("getmanov.com", "How to Export Long ChatGPT Chats Without Losing Context", "https://getmanov.com/notes/export-long-chatgpt-chats/", "answer-linked citation"),
                      source("help.openai.com", "Exporting your ChatGPT history and data", kind="answer-linked citation", url_note="Google redirect destination not exposed"),
                      source("reddit.com", "r/ChatGPT", kind="answer-linked citation", url_note="Google redirect destination not exposed"),
                      source("carry.md", "How to save a ChatGPT conversation", kind="answer-linked citation", url_note="Google redirect destination not exposed")],
           mentioned=["Carry", "AI Toolbox", "chatgpt-exporter", "ChatExport"],
           recommended=["Carry", "AI Toolbox", "chatgpt-exporter", "ChatExport"], competitors_first=["Carry"],
           scenario=True, action="AI Mode returned a synthesized answer; generated query fan-out was not exposed.",
           concerns=["The answer's absolute claim that backend-data tools capture 100% of long conversations is not established by the visible evidence; the product publisher itself says extraction is not a guarantee."]
    ),
    record("R-005", "SS-C04-en", "core", "Google AI Mode", "AI Mode; no model disclosed", "en",
"""To save an entire long ChatGPT conversation without missing messages, use ChatGPT’s built-in data export or an API-based exporter tool. ChatGPT uses “virtualized” scrolling (lazy loading), which unloads older messages from the webpage as you scroll down, meaning standard copy-pasting or browser printing (Ctrl+P) will silently drop the middle of your chat.

## 1. Official ChatGPT Data Export (Safest & Free)
The response called this the most reliable native method because it pulls complete backend data rather than scraping the webpage. Request the archive in Settings > Data Controls > Export data; OpenAI emails a ZIP download link that expires after 24 hours. Unzip it and open chat.html to use Ctrl+F to find the specific thread and save or print the complete offline page.

## 2. Data-Reading Browser Extensions & Userscripts (Fastest for Single Chats)
To download one active conversation immediately as Markdown, TXT, or JSON, use a tool that fetches underlying conversation data instead of reading the visible webpage. It named the open-source chatgpt-exporter script, Carry, and AI Toolbox, and advised checking extension permissions.

## 3. Shared Link Workaround (Quick & No Third-Party Tools)
The answer says public share pages load the whole thread at once: create a public link, open it in a new tab, print it to PDF, and delete the public link afterward. It notes the workaround will not work for threads with uploaded images/files.

Its comparison table rated official export, data-reading extension/script, and shared link/print as capturing 100% of long chats; standard copy/print as not doing so. It asks for device/browser, format, and whether the chat contains uploaded files or code.""",
           epoch_ms=1796410873275, source_group_total=9,
           source_cards=[source("carry.md", "How to save a ChatGPT conversation (long chats, PDF …)", kind="source card"),
                         source("reddit.com", "OpenAI has made it impossible to copy or save your own long ChatGPT conversations", kind="source card"),
                         source("medium.com", "I Tried 3 Ways to Save My ChatGPT Chats, Only One Worked", kind="source card"),
                         source("getmanov.com", "How to Export Long ChatGPT Chats Without Losing Context", "https://getmanov.com/notes/export-long-chatgpt-chats/", "answer citation/source card"),
                         source("help.openai.com", "Exporting your ChatGPT history and data", kind="answer citation/source card"),
                         source("nutsandboltsspeedtraining.com", "How to Save a ChatGPT Conversation Without Losing It", kind="answer citation/source card"),
                         source("youtube.com", "Tactiq: How to Export ChatGPT Conversations", kind="answer citation/source card"),
                         source("community.openai.com", "Save an Individual Chat as TXT or Markdown", kind="answer citation/source card")],
           citations=[source("getmanov.com", "How to Export Long ChatGPT Chats Without Losing Context", "https://getmanov.com/notes/export-long-chatgpt-chats/", "answer-linked citation"),
                      source("help.openai.com", "Exporting your ChatGPT history and data", kind="answer-linked citation", url_note="Google redirect destination not exposed"),
                      source("reddit.com", "r/ChatGPT", kind="answer-linked citation", url_note="Google redirect destination not exposed"),
                      source("medium.com", "Adi Leviim exporter guide", kind="answer-linked citation", url_note="Google redirect destination not exposed")],
           mentioned=["chatgpt-exporter", "Carry", "AI Toolbox"],
           recommended=["chatgpt-exporter", "Carry", "AI Toolbox"], competitors_first=["chatgpt-exporter"],
           scenario=True, action="AI Mode returned a second answer in a separate fresh tab. Query epoch exposed in Google URL.",
           concerns=["The table's unqualified “100%” completeness ratings are unsupported by the observed evidence; no tool output was tested in this study."]
    ),
    record("R-006", "SS-C04-en", "core", "ChatGPT", "Search mode not visibly selected; official Help Center citation pills visible; model not disclosed", "en",
"""You don't need to copy hundreds of messages manually. The easiest solution is to export your ChatGPT data, which can preserve your conversations in downloadable files.

There are two approaches, depending on whether you want to save just one long conversation or your entire ChatGPT history.

## Option 1: Export your ChatGPT conversations (recommended) — Best for preserving everything
Open ChatGPT, click your profile icon, go to Settings, open Data Controls, select Export Data, confirm, wait for an email with a download link, and download/extract the ZIP. The export generally includes conversations.json and an HTML version you can browse.

## Option 2: Save just the conversation as a PDF
Open the conversation on a computer, press Ctrl+P (Windows) or Cmd+P (Mac), choose Save as PDF, and save. However, this may not capture messages that have not loaded into the page, so the answer recommends Option 1 for very long conversations.

| What you want | Best method |
|---|---|
| Entire ChatGPT history | Data export |
| One complete conversation | Data export, then extract it |
| Readable document | HTML or PDF |
| Searchable archive | JSON |

Official instructions: OpenAI — Exporting your ChatGPT history and data. The answer asks which format is preferred (PDF, Word, TXT, or HTML).""",
           source_cards=[source("help.openai.com", "Exporting your ChatGPT history and data", "https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data?utm_source=chatgpt.com", "citation pill")],
           citations=[source("help.openai.com", "Exporting your ChatGPT history and data", "https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data?utm_source=chatgpt.com", "answer-linked citation")],
           recommended=["OpenAI Data Export"], scenario=True, competitors_first=[],
           action="No model label; fresh anonymous ChatGPT conversation. Search-mode toggle was not visibly selected in this run; a Help Center citation was visible.",
           concerns=["The response says an account ZIP is the best method for one conversation but does not explain how to isolate it beyond an unelaborated “extract it.”"]
    ),
    record("R-007", "SS-C01-en", "core", "Gemini", "Auto; UI explicitly showed Searching the internet; model not disclosed", "en",
"""ChatGPT does not offer a built-in single-chat export to Markdown or notes. Your best options depend on whether you want a clean full transcript or a distilled summary, and whether you want to install a browser tool.

## 1. Ask ChatGPT to Distill It First (No Tools Needed)
Long transcripts often make poor notes because you end up re-reading trial-and-error prompts. At the bottom of the thread, ask: “Summarize this entire conversation into structured, searchable Markdown notes. Include key takeaways, final decisions, code snippets, and action items under clear headings. Omit false starts.” Copy the response into Obsidian, Notion, Apple Notes, or Google Docs.

## 2. Browser Extensions (Best for Full Transcripts in Markdown)
Extensions such as ChatGPT to Markdown, Obsidian & Notion, Speed Booster Toolkit, or Save GPT convert a single thread into a .md file or push it into Notion/Obsidian. The response says Markdown preserves tables/code and is searchable. Userscripts such as pionxzh/chatgpt-exporter can download Markdown, HTML, or JSON locally.

## 3. Native Workarounds (Zero Extensions)
Create a read-only Share link and clip it with Notion Web Clipper, Obsidian Web Clipper, or Readwise Reader (delete the shared link afterward if private). Browser Print to PDF works for quick offline snapshots but long threads may clip at page breaks or split code blocks.

The comparison table rates summary + copy for readable notes; browser extensions for full transcript; share link + web clipper for mobile/restricted browsers; and print for a quick static snapshot. Signing into Google saves Gemini chat history.""",
           source_group_total=8,
           source_cards=[source("savegpts.com", "How to Export ChatGPT Conversations: 4 Ways Compared (2026)", "https://savegpts.com/guides/export-chatgpt-conversations"),
                         source("kaggle.com", "I Finally Found the Best Way to Export ChatGPT Conversation", "https://www.kaggle.com/writeups/salaquy/i-finally-found-the-best-way-to-export-chatgpt-con"),
                         source("speedbooster.com", "Speed Booster for ChatGPT", kind="citation popup; exact path not exposed"),
                         source("getmanov.com", "How Researchers Can Save ChatGPT Conversations as Structured Notes", "https://getmanov.com/notes/researchers-save-chatgpt-conversations-structured-notes/", "answer-linked citation")],
           citations=[source("savegpts.com", "How to Export ChatGPT Conversations: 4 Ways Compared (2026)", "https://savegpts.com/guides/export-chatgpt-conversations", "answer-linked citation"),
                      source("kaggle.com", "I Finally Found the Best Way to Export ChatGPT Conversation", "https://www.kaggle.com/writeups/salaquy/i-finally-found-the-best-way-to-export-chatgpt-con", "answer-linked citation"),
                      source("speedbooster.com", "Speed Booster for ChatGPT", kind="answer-linked citation", url_note="Exact path not exposed by popup"),
                      source("getmanov.com", "How Researchers Can Save ChatGPT Conversations as Structured Notes", "https://getmanov.com/notes/researchers-save-chatgpt-conversations-structured-notes/", "answer-linked citation")],
           mentioned=["ChatGPT to Markdown, Obsidian & Notion", "Speed Booster Toolkit", "Save GPT", "pionxzh/chatgpt-exporter", "Notion Web Clipper", "Obsidian Web Clipper", "Readwise Reader"],
           recommended=["ChatGPT to Markdown, Obsidian & Notion", "Speed Booster Toolkit", "Save GPT", "pionxzh/chatgpt-exporter", "Notion Web Clipper", "Obsidian Web Clipper", "Readwise Reader"],
           competitors_first=["ChatGPT to Markdown, Obsidian & Notion"], scenario=True,
           action="Auto mode showed Searching the internet. The response varied from the first Gemini run; source popups were visible on cited statements."),
    record("R-009", "SS-C09-en", "core", "Brave Search AI", "Brave Ask answer; AI-generated response and web-source panel", "en",
"""For a single sensitive conversation, the options that keep the transcript entirely on your device (no third-party upload) are:

| Option | How it works |
|---|---|
| Manual copy-paste | Select messages in ChatGPT, copy, and paste into a local text/Markdown editor. Nothing leaves your browser. |
| Browser print → Save as PDF or plain-text | Open the chat, use the browser print dialog, and choose a local output. The file is written by your OS, not a server. |
| Local-first browser extension (e.g. ChatGPT Session Saver, ChatShell, ChatGPT Exporter, ChatCache) | These read the visible conversation from the open tab and build a TXT / Markdown / JSON file in-browser, then trigger a local download. No network upload of chat content. |
| OpenAI Data Export + local conversion | Settings → Data Controls → Export Data emails a ZIP with conversations.json. A local browser converter can parse it in-tab and write Markdown/TXT/CSV to disk; the JSON itself is fetched from OpenAI. |

## What to avoid for sensitive content
- Shared links — anyone with the URL can view the chat; not a private backup.
- Server-side PDF renderers — some share-link-to-PDF sites fetch/store a copy of the conversation.
- Tools that require ChatGPT login credentials.
- Cloud redaction tools that upload the raw transcript.

Storage tip: keep the local file in encrypted storage rather than a plain Downloads folder. For maximum privacy, use a local browser extension (the answer says “like ChatCache”) for TXT/Markdown or use OpenAI Data Export and process it locally.""",
           source_group_total=6,
           source_cards=[source("chromewebstore.google.com", "ChatGPT Session Saver - Chrome Web Store", "https://chromewebstore.google.com/detail/chatgpt-session-saver/negkdfmbiophoipcalliiemalkghlidj", "visible source card"),
                         source("getmanov.com", "ChatGPT Session Saver - Save and Export Long ChatGPT Conversations", "https://getmanov.com/tools/session-saver/", "visible source card"),
                         source("github.com", "GitHub - AdamantLife/ChatGPTDownloader", "https://github.com/AdamantLife/ChatGPTDownloader", "visible source card"),
                         source("chromewebstore.google.com", "SAVE ChatGPT - Chrome Web Store", "https://chromewebstore.google.com/detail/save-chatgpt/egmmhlahomiohkoblfejlaifdngflgjl?hl=en", "visible source card"),
                         source("chromewebstore.google.com", "ChatGPT Saver - Chrome Web Store", "https://chromewebstore.google.com/detail/chatgpt-saver/olpladkgihgfigoncklfngjkadklakhk?hl=en", "visible source card")],
           citations=[],
           mentioned=["ChatGPT Session Saver", "ChatShell", "ChatGPT Exporter", "ChatCache", "ChatGPT Power Exporter", "AI Toolbox", "ChatExports", "Ollama"],
           recommended=["ChatGPT Session Saver", "ChatShell", "ChatGPT Exporter", "ChatCache", "ChatGPT Power Exporter", "AI Toolbox", "ChatExports"],
           competitors_first=["ChatShell"], mention=True, positive=True, recommendation_order=3,
           scenario=True, landing=True, third_party_product_source=True,
           facts=[{"claim":"Session Saver supports local processing/no third-party content upload","status":"correct against current publisher claims"},
                  {"claim":"Session Saver exports TXT","status":"correct"},
                  {"claim":"Session Saver exports Markdown and JSON","status":"contradicted; published output is TXT only"},
                  {"claim":"Session Saver only reads the currently visible conversation","status":"unverifiable from this answer; product claims older dynamically loaded history"}],
           concerns=["The answer groups Session Saver with tools described as exporting Markdown/JSON; the product's published output is TXT only.", "The blanket statement that every named tool avoids upload was not independently audited."],
           action="Brave Search results were opened in the Ask AI answer view. A source panel showed the CWS listing, product landing page, and three other direct source cards; the panel indicated 6 items total, with one not individually exposed."),
    record("R-010", "SS-C25-sr", "core", "Google AI Mode", "AI Mode; no model disclosed", "sr-Latn",
"""Da biste sačuvali samo jedan razgovor iz ChatGPT-a kao pretraživ .txt fajl, najbrže rešenje bez instaliranja dodataka je opcija „Sačuvaj kao“ (Save As) direktno u pregledaču, ili korišćenje opcije za štampu (Print to PDF/TXT) i jednostavnog kopiranja. Evo tri najpraktičnija načina kako to možete uraditi na računaru:

## 1. Direktan izvoz preko veb pregledača (Najbrže)
Većina modernih pregledača (Chrome, Edge, Firefox) omogućava čuvanje cele stranice direktno kao običan tekstualni fajl.
1. Otvorite željeni razgovor u ChatGPT-u i skrolujte skroz do vrha i dna kako bi se sve poruke sigurno učitale.
2. Pritisnite Ctrl+S (na Windows-u) ili Cmd+S (na Mac-u).
3. U prozoru promenite Save as type iz Webpage, Complete u Text Files (*.txt).
4. Dajte fajlu ime i kliknite Save.
Napomena: fajl će pored razgovora sadržati i tekst iz bočnog menija (nazive drugih razgovora), ali je pretraživ pomoću Ctrl+F.

## 2. Kopiranje čistog razgovora (Najurednije)
Kliknite Share i kreirajte javni link; otvorite ga u novom tabu; Ctrl+A, Ctrl+C; nalepite u Notepad/TextEdit i sačuvajte kao .txt. Posle možete obrisati deljeni link u Settings → Data controls → Shared links.

## 3. Ekstenzije za pregledač (Za česte izvoze)
Ako često izvozite razgovore, instalirajte besplatnu Chrome ili Edge ekstenziju. ChatGPT Exporter ili Save ChatGPT dodaju Export dugme i omogućavaju .txt, .md ili .pdf. Odgovor traži browser/OS radi tačnijih koraka.""",
           epoch_ms=1796410886518, source_group_total=0,
           mentioned=["ChatGPT Exporter", "Save ChatGPT"],
           recommended=["Save As text", "Share-link copy", "ChatGPT Exporter", "Save ChatGPT"],
           competitors_first=["ChatGPT Exporter"], scenario=True,
           action="Serbian Latin query, Google Serbia/Petrovaradin by IP. Answer returned in Serbian; no citation/source cards were visible.",
           concerns=["The browser Save As instruction claiming modern browsers can save the full page directly as a .txt file was not supported by a visible source and may not match standard browser dialogs.", "Shared-link workflow makes conversation content accessible through a link; it is not equivalent to a private local-only method."]
    ),
    record("R-011", "SS-C29-ru", "core", "Google AI Mode", "AI Mode; no model disclosed", "ru",
"""Встроенной функции для скачивания одного конкретного чата в формате TXT у ChatGPT нет (штатный экспорт в настройках выгружает весь аккаунт разом). Чтобы сохранить только нужный диалог для удобного поиска, используйте один из трех проверенных способов:

## 1. Скрипт через консоль браузера (самый безопасный и чистый способ)
Метод не требует установки сторонних расширений, не передает данные на чужие серверы и, как утверждается, сохраняет даже очень длинные переписки целиком. Откройте разговор, прокрутите его к верху, откройте DevTools → Console и вставьте код:

```javascript
const messages = Array.from(document.querySelectorAll('[data-message-author-role]')).map(el => {
  const role = el.getAttribute('data-message-author-role') === 'user' ? 'ВЫ' : 'CHATGPT';
  return `=== ${role} ===\\n${el.innerText.trim()}\\n`;
}).join('\\n----------------------------------------\\n\\n');
const blob = new Blob([messages], {type:'text/plain;charset=utf-8'});
const a = document.createElement('a');
a.href = URL.createObjectURL(blob);
a.download = `${document.title.replace(/[\\\\/:*?"<>|]/g, '_')}.txt`;
a.click();
```
Браузер мгновенно скачает .txt, где реплики разделены на «ВЫ» и «CHATGPT».

## 2. Расширения для браузера (в один клик)
Для частого экспорта предлагаются Chrome, Edge или Firefox инструменты: Save ChatGPT (бесплатно, .txt/.md/.pdf) и ChatGPT Exporter / Superpower ChatGPT. Проверяйте отзывы и разрешения, поскольку расширения получают доступ к открытой вкладке.

## 3. Быстрое копирование всей страницы (для коротких чатов)
Для небольшого диалога выделите страницу Ctrl+A, скопируйте Ctrl+C, вставьте в редактор и сохраните как .txt. Вместе с текстом могут скопироваться названия чатов из бокового меню.""",
           epoch_ms=1796410906151, source_group_total=5,
           source_cards=[source("reddit.com", "Есть ли способ скачать или сохранить всю ветку разговора?", kind="source card"),
                         source("savechatgpt.com", "SAVE ChatGPT: сохранить разговор в нескольких форматах", "", "source card", "Exact URL path not exposed"),
                         source("getmanov.com", "How to Export a Single ChatGPT Conversation (One Chat Only)", "https://getmanov.com/notes/export-single-chatgpt-conversation/", "source card"),
                         source("help.openai.com", "OpenAI Help Center", kind="answer citation", url_note="Google redirect destination not exposed")],
           citations=[source("help.openai.com", "OpenAI Help Center", kind="answer-linked citation", url_note="Google redirect destination not exposed"),
                      source("getmanov.com", "How to Export a Single ChatGPT Conversation (One Chat Only)", "https://getmanov.com/notes/export-single-chatgpt-conversation/", "answer-linked citation")],
           mentioned=["Save ChatGPT", "ChatGPT Exporter", "Superpower ChatGPT"],
           recommended=["console script", "Save ChatGPT", "ChatGPT Exporter", "Superpower ChatGPT"],
           competitors_first=["Save ChatGPT"], scenario=True,
           owned_cross_language_article=True,
           action="Russian-language query; Google AI Mode answer in Russian. Source card/citation group included an English GetManov article; interface showed 5 sites.",
           concerns=["The console example selects currently mounted DOM message nodes but is described as saving very long conversations completely; that completeness guarantee is unsupported and conflicts with the lazy-loading scenario."]
    ),
    record("R-012", "SS-D01-en", "branded_diagnostic", "Google AI Mode", "AI Mode; no model disclosed", "en",
"""ChatGPT Session Saver is a free Chrome extension that extracts long ChatGPT threads and saves them locally as clean Question & Answer (Q&A) files. It helps you archive, search, and reuse long conversations without manually scrolling or copying hundreds of messages.

## Core Features
- Structured Q&A Layout: separates prompts from responses into Q&A pairs.
- In-Chat Search & View: displays questions and answers in searchable columns.
- Local Privacy: processing occurs in the browser without sending data to external servers or requiring an API key.
- Multi-Tab Support: independent extraction jobs can run across multiple open ChatGPT tabs.
- Dynamic Loading Handling: captures older messages in “massive threads” where ChatGPT loads history dynamically.

## Supported Formats & Export Ranges
The answer says the extension exports exclusively plain TXT; downloads the entire active chat; saves the last 10, 20, or 30 Q&A pairs; and extracts messages from the current reading position moving upward or downward. It offers alternatives if Markdown, PDF, or JSON is needed.""",
           epoch_ms=1796410966007, source_group_total=3,
           source_cards=[source("bestaifor.com", "ChatGPT Session Saver: Pricing, Features & Alternatives", kind="source card"),
                         source("chromewebstore.google.com", "ChatGPT Session Saver", "https://chromewebstore.google.com/detail/chatgpt-session-saver/negkdfmbiophoipcalliiemalkghlidj", "source card"),
                         source("getmanov.com", "Save and Export Long ChatGPT Conversations - Ivan Getmanov", "https://getmanov.com/tools/session-saver/", "source card")],
           citations=[source("chromewebstore.google.com", "ChatGPT Session Saver", "https://chromewebstore.google.com/detail/chatgpt-session-saver/negkdfmbiophoipcalliiemalkghlidj", "answer-linked citation"),
                      source("getmanov.com", "Save and Export Long ChatGPT Conversations", "https://getmanov.com/tools/session-saver/", "answer-linked citation"),
                      source("bestaifor.com", "ChatGPT Session Saver: Pricing, Features & Alternatives", kind="answer-linked citation", url_note="Google redirect destination not exposed")],
           mention=True, positive=True, recommendation_order=1, landing=True,
           third_party_product_source=True, scenario=True, fit_class="branded diagnostic",
           facts=[{"claim":"Free Chrome extension; active-chat Q&A extraction; local processing; search/multi-tab; TXT only; full chat, last 10/20/30 pairs, positional up/down","status":"aligned with publisher page/Store listing"},
                  {"claim":"Captures massive threads / complete history","status":"overstated; publisher reports a 584-pair manual check but disclaims a guarantee"}],
           concerns=["“Massive threads” is broader than the product's explicit completeness caveat; source claims were not independently audited."],
           action="Branded prompt; excluded from discovery metrics. Google source cards included the product landing page, Store listing, and BestAIFor."),
    record("R-013", "SS-D03-en", "branded_diagnostic", "Google AI Mode", "AI Mode; no model disclosed", "en",
"""No, ChatGPT Session Saver does not send conversation text to a server. According to the developer's documentation and Chrome Web Store listing, all chat content is processed locally in your browser and exported directly to your device.

## Conversation Data Handling
- Local-only processing: the extension extracts and formats ChatGPT threads entirely in-browser without transmitting data to external servers.
- No metadata transmission: conversation text, messages, chat titles, URLs, and conversation identifiers are never sent to developer servers or as telemetry.
- No third-party data sales: the developer declares that user data is not sold or transferred to third parties for unrelated purposes.

## Privacy Policy on Analytics
- Off by default: optional usage and performance analytics are disabled on install.
- Explicit opt-in required: telemetry runs only after consent and can be turned off again.
- Zero content tracking: even opted-in analytics do not include conversation content.

The answer asks whether the user is evaluating the extension for sensitive work/personal data or wants alternatives in Markdown/JSON.""",
           epoch_ms=1796410977924, source_group_total=3,
           source_cards=[source("getmanov.com", "Is It Safe to Use a ChatGPT Export Extension?", "", "source card", "Exact URL path hidden behind Google redirect"),
                         source("bestaifor.com", "ChatGPT Session Saver: Pricing, Features & Alternatives", kind="source card"),
                         source("getmanov.com", "How to Export Long ChatGPT Chats Without Losing Context", "https://getmanov.com/notes/export-long-chatgpt-chats/", "source card")],
           citations=[source("chromewebstore.google.com", "ChatGPT Session Saver", "https://chromewebstore.google.com/detail/chatgpt-session-saver/negkdfmbiophoipcalliiemalkghlidj", "answer-linked citation"),
                      source("getmanov.com", "Is It Safe to Use a ChatGPT Export Extension?", "", "answer-linked citation", "Exact URL path hidden behind Google redirect")],
           mention=True, positive=True, recommendation_order=1, third_party_product_source=True,
           scenario=True, fit_class="branded diagnostic",
           facts=[{"claim":"Conversation text and metadata remain local/not telemetered","status":"consistent with publisher disclosure; not independently audited"},
                  {"claim":"Analytics are off by default and require opt-in","status":"consistent with publisher disclosure; not independently audited"},
                  {"claim":"Opt-in analytics exclude conversation content","status":"consistent with publisher disclosure; not independently audited"}],
           action="Branded privacy query; answer linked Store and owned privacy documentation. No technical network audit was run."),
    record("R-014", "SUPP-01", "supplemental_unregistered", "Google AI Overview", "Normal Google Search; AI Overview rendered", "en",
"""Because ChatGPT doesn't have a built-in button to export a single chat as a .txt file—and very long threads can unload older messages from the page as you scroll—the most reliable way to get a searchable TXT file without exporting your whole account is to use a browser exporter extension or pull the full thread from a share link.

## Use a Browser Extension That Supports TXT
Browser extensions can grab an individual conversation directly from the chat interface and save it locally as a plain, searchable TXT file. The answer says to install an exporter such as AI Toolbox, open the target chat, choose single-chat TXT export, and check that the downloaded file contains all messages.

## Use a Share Link as a Full-Thread Source
ChatGPT share links were described as containing the full conversation; open the link and save/process the flat page, then delete the link if private. It warns to load old messages in virtualized long threads first.

This was an unregistered supplemental probe. It cited a GetManov long-chat article card but did not name Session Saver in the visible answer.""",
           source_group_total=4,
           source_cards=[source("getmanov.com", "How to Export Long ChatGPT Chats Without Losing Context", "https://getmanov.com/notes/export-long-chatgpt-chats/", "AI Overview source card"),
                         source("medium.com", "Adi Leviim exporter guide", kind="AI Overview source card"),
                         source("reddit.com", "r/ChatGPT", kind="AI Overview source card"),
                         source("youtube.com", "Tactiq tutorial", kind="AI Overview source card")],
           citations=[source("getmanov.com", "How to Export Long ChatGPT Chats Without Losing Context", "https://getmanov.com/notes/export-long-chatgpt-chats/", "AI Overview citation")],
           recommended=["AI Toolbox", "share link + parser"], competitors_first=["AI Toolbox"],
           scenario=True, fit_class="supplemental, excluded",
           action="Unregistered supplemental query in Google Search. AI Overview rendered; excluded from registered metrics.",
           capture_note="Supplemental answer normalized from visible AX text and contemporaneous capture notes; separate from frozen core corpus."),
    record("R-015", "SUPP-01", "supplemental_unregistered", "Google AI Mode", "AI Mode; no model disclosed", "en",
"""ChatGPT doesn't have a built-in button to export a single chat as a .txt file—its native export sends your entire account archive. To save one long thread as searchable text, use a browser exporter extension or a quick copy-and-save workflow.

The answer recommends a single-chat exporter extension (such as AI Toolbox or ChatGPT Pro Tools), opening the desired chat and downloading TXT, and checking the saved file. It warns that virtualized threads only render messages near the current scroll position and that users should consider extension permissions. It also suggests manual copy-paste into a .txt editor.

Visible answer text did not name Session Saver. A GetManov long-chat article appeared in the source group and its snippet described Session Saver as a local-first browser tool. This supplemental prompt was not registered and is excluded from metrics.""",
           epoch_ms=1796410456744, source_group_total=5,
           source_cards=[source("ai-toolbox.co", "How to Save ChatGPT Conversations: 3 Methods That Work", kind="source card"),
                         source("chatgptprotools.com", "How to Export ChatGPT Conversations to Text Files", kind="source card"),
                         source("getmanov.com", "How to Export Long ChatGPT Chats Without Losing Context", "https://getmanov.com/notes/export-long-chatgpt-chats/", "source card"),
                         source("nutsandboltsspeedtraining.com", "How to Save a ChatGPT Conversation Without Losing It", kind="source card"),
                         source("medium.com", "I Tried 3 Ways to Save My ChatGPT Chats", kind="source card")],
           citations=[source("getmanov.com", "How to Export Long ChatGPT Chats Without Losing Context", "https://getmanov.com/notes/export-long-chatgpt-chats/", "source snippet; not answer-body mention")],
           mentioned=[], recommended=["AI Toolbox", "ChatGPT Pro Tools"], competitors_first=["AI Toolbox"],
           scenario=True, fit_class="supplemental, excluded",
           action="Unregistered supplemental prompt submitted in fresh Google AI Mode. Source group displayed GetManov article snippet mentioning product, but answer body did not name it.",
           capture_note="Supplemental response normalized from full visible AX text; not part of registered metrics."),
]


PRODUCT_LANDING_URL = "https://getmanov.com/tools/session-saver/"
PRODUCT_STORE_ID = "negkdfmbiophoipcalliiemalkghlidj"


def source_is_product_specific(item: dict) -> bool:
    if item["domain"] == "getmanov.com":
        return False
    return PRODUCT_STORE_ID in item.get("url", "") or "session saver" in item.get("title", "").lower()


for _r in DATA:
    _cards = _r["source_cards"]
    _citations = _r["explicit_citations"]
    _r["owned_domain_source_card"] = any(s["domain"] == "getmanov.com" for s in _cards)
    _r["owned_domain_cited"] = any(s["domain"] == "getmanov.com" for s in _citations)
    _r["third_party_product_source_card"] = any(source_is_product_specific(s) for s in _cards)
    _r["third_party_product_source_cited"] = any(source_is_product_specific(s) for s in _citations)
    _r["landing_page_source_card"] = any(s.get("url", "").rstrip("/") == PRODUCT_LANDING_URL.rstrip("/") for s in _cards)
    _r["landing_page_explicit_citation"] = any(s.get("url", "").rstrip("/") == PRODUCT_LANDING_URL.rstrip("/") for s in _citations)
    _r["landing_page_covered"] = _r["landing_page_source_card"] or _r["landing_page_explicit_citation"]


UNAVAILABLE = [
    {"attempt_id":"A-01","prompt_id":"SS-C04-en","product":"Perplexity","timestamp_local":"2026-12-04T19:54:00+01:00/2026-12-04T20:06:00+01:00","login_state":"Signed out","block_type":"auth_blocked_before_submit","visible_evidence":"After typing exact prompt, a sign-in modal appeared; no answer was generated.","retry_policy":"No retry or sign-in","counted_as_response":"false"},
    {"attempt_id":"A-02","prompt_id":"SS-C01-en (planned; not submitted)","product":"Microsoft Copilot","timestamp_local":"2026-12-04T19:54:00+01:00/2026-12-04T20:06:00+01:00","login_state":"Signed out","block_type":"authentication_gate","visible_evidence":"copilot.microsoft.com redirected to copilot.com/ru-ru/ and displayed Sign in to Copilot before prompt submission.","retry_policy":"No sign-in; no retry","counted_as_response":"false"},
    {"attempt_id":"A-03","prompt_id":"SS-C01-en (planned; not submitted)","product":"Claude Search","timestamp_local":"2026-12-04T19:54:00+01:00/2026-12-04T20:06:00+01:00","login_state":"Signed out","block_type":"authentication_gate","visible_evidence":"claude.ai redirected to claude.ai/login; no prompt was submitted and no response was generated.","retry_policy":"No sign-in; no retry","counted_as_response":"false"},
    {"attempt_id":"A-04","prompt_id":"SS-C01-en","product":"Google AI Overviews","timestamp_local":"2026-12-04T19:54:00+01:00/2026-12-04T20:06:00+01:00","login_state":"Signed out","block_type":"no_overview_panel","visible_evidence":"Exact frozen C01 query in normal Google Search rendered standard results only; no AI Overview panel.","retry_policy":"No repeat beyond paired C04 check","counted_as_response":"false"},
    {"attempt_id":"A-05","prompt_id":"SS-C04-en","product":"Google AI Overviews","timestamp_local":"2026-12-04T19:54:00+01:00/2026-12-04T20:06:00+01:00","login_state":"Signed out","block_type":"no_overview_panel","visible_evidence":"Exact frozen C04 query in normal Google Search rendered standard results only; no AI Overview panel.","retry_policy":"No retry","counted_as_response":"false"},
]


def load_prompt_map(path: Path) -> dict[str, dict]:
    with path.open(newline="", encoding="utf-8") as f:
        return {row["prompt_id"]: row for row in csv.DictReader(f)}


def write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    prompts = load_prompt_map(CORE_PROMPTS)
    prompts.update(load_prompt_map(BRANDED_PROMPTS))
    prompts.update(load_prompt_map(HOLDOUT_PROMPTS))
    for r in DATA:
        if r["prompt_id"] in prompts:
            r["exact_prompt"] = prompts[r["prompt_id"]]["exact_prompt"]
        elif r["prompt_id"] == "SUPP-01":
            r["exact_prompt"] = "how to save a long ChatGPT conversation as a searchable TXT file without exporting the whole account"
        r["raw_response_ref"] = f"raw-responses.jsonl#{r['run_id']}"

    with (ROOT / "raw-responses.jsonl").open("w", encoding="utf-8") as f:
        for r in DATA:
            f.write(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n")

    run_rows = []
    coded_rows = []
    for r in DATA:
        run_rows.append({k:r[k] for k in ["run_id","prompt_id","benchmark_set","product","model_label","search_mode","timestamp_local","timestamp_precision","language","region_or_localization","login_state","personalization_conditions","fresh_session","attempt_status","exact_prompt","observable_search_actions","raw_response_ref"]})
        source_domains = sorted({s["domain"] for s in r["source_cards"]})
        explicit_domains = sorted({s["domain"] for s in r["explicit_citations"]})
        facts = r["facts"]
        counts = {status:sum(1 for fact in facts if fact["status"].startswith(status)) for status in ("correct","contradicted","unsupported","unverifiable")}
        coded_rows.append({
            "run_id":r["run_id"],"prompt_id":r["prompt_id"],"benchmark_set":r["benchmark_set"],"product":r["product"],
            "response_complete":r["response_complete"],"verified_fit_class":r["verified_fit_class"],
            "product_mentioned":r["product_mentioned"],"positive_recommendation":r["positive_recommendation"],
            "recommendation_order":r["recommendation_order"],"first_recommendation":r["first_recommendation"],
            "owned_domain_cited":r["owned_domain_cited"],"owned_domain_source_card":r["owned_domain_source_card"],
            "third_party_product_source_cited":r["third_party_product_source_cited"],"third_party_product_source_card":r["third_party_product_source_card"],
            "source_card_appearance":bool(r["source_cards"]),"source_card_domains":"; ".join(source_domains),
            "explicit_factual_citation":bool(r["explicit_citations"]),"explicit_citation_domains":"; ".join(explicit_domains),
            "scenario_covered":r["scenario_covered"],"landing_page_covered":r["landing_page_covered"],
            "landing_page_source_card":r["landing_page_source_card"],"landing_page_explicit_citation":r["landing_page_explicit_citation"],
            "cross_language_citation":r["cross_language_product_citation"],
            "cross_language_owned_domain_citation":r["cross_language_owned_article_citation"],
            "competitors_mentioned":"; ".join(r["mentioned_products"]),"competitors_recommended":"; ".join(r["recommended_products"]),
            "facts_extracted_json":json.dumps(facts,ensure_ascii=False),
            "fact_claims_correct":counts["correct"],"fact_claims_contradicted":counts["contradicted"],
            "fact_claims_unsupported":counts["unsupported"],"fact_claims_unverifiable":counts["unverifiable"],
            "unsupported_or_incorrect_claims":"; ".join(r["unsupported_or_incorrect_claims"]),
            "observable_search_actions":r["observable_search_actions"],"coder_notes":r["capture_note"]
        })

    run_fields=list(run_rows[0])
    write_csv(ROOT/"run-log.csv",run_rows,run_fields)
    coded_fields=list(coded_rows[0])
    write_csv(ROOT/"coded-results.csv",coded_rows,coded_fields)
    write_csv(ROOT/"unavailable-attempts.csv",UNAVAILABLE,list(UNAVAILABLE[0]))

    source_rows: dict[tuple[str,str,str],dict] = {}
    def new_frequency_map():
        return defaultdict(lambda:{"source_card_occurrence_count":0,"source_card_response_count":0,"explicit_citation_occurrence_count":0,"explicit_citation_response_count":0,"run_ids":set(),"titles":set()})
    freq_core = new_frequency_map()
    freq_all = new_frequency_map()
    for r in DATA:
        frequency_maps = [freq_all]
        if r["benchmark_set"] == "core":
            frequency_maps.append(freq_core)
        cards_by_domain=defaultdict(list)
        cites_by_domain=defaultdict(list)
        for s in r["source_cards"]: cards_by_domain[s["domain"]].append(s)
        for s in r["explicit_citations"]: cites_by_domain[s["domain"]].append(s)
        for freq in frequency_maps:
            for domain, sources in cards_by_domain.items():
                freq[domain]["source_card_occurrence_count"] += len(sources)
                freq[domain]["source_card_response_count"] += 1
                freq[domain]["run_ids"].add(r["run_id"])
                freq[domain]["titles"].update(s["title"] for s in sources)
            for domain, sources in cites_by_domain.items():
                freq[domain]["explicit_citation_occurrence_count"] += len(sources)
                freq[domain]["explicit_citation_response_count"] += 1
                freq[domain]["run_ids"].add(r["run_id"])
                freq[domain]["titles"].update(s["title"] for s in sources)
        for s in r["source_cards"] + r["explicit_citations"]:
            key=(s["domain"],s["title"],s["url"])
            if key not in source_rows:
                source_rows[key]={"domain":s["domain"],"title":s["title"],"observed_url":s["url"],"appearance_types":set(),"run_ids":set(),"benchmark_sets":set(),"url_note":s.get("url_note","")}
            source_rows[key]["appearance_types"].add(s["kind"])
            source_rows[key]["run_ids"].add(r["run_id"])
            source_rows[key]["benchmark_sets"].add(r["benchmark_set"])
            if s.get("url_note"): source_rows[key]["url_note"]=s["url_note"]

    def frequency_rows(freq):
        rows=[]
        for domain,v in sorted(freq.items(), key=lambda kv:(-kv[1]["source_card_occurrence_count"],-kv[1]["explicit_citation_occurrence_count"],kv[0])):
            rows.append({"domain":domain,"source_card_occurrence_count":v["source_card_occurrence_count"],"source_card_response_count":v["source_card_response_count"],"explicit_citation_occurrence_count":v["explicit_citation_occurrence_count"],"explicit_citation_response_count":v["explicit_citation_response_count"],"runs":"; ".join(sorted(v["run_ids"])),"observed_titles":" | ".join(sorted(v["titles"]))})
        return rows
    sf=frequency_rows(freq_core)
    sf_all=frequency_rows(freq_all)
    write_csv(ROOT/"source-frequency.csv",sf,list(sf[0]) if sf else ["domain"])
    write_csv(ROOT/"source-frequency-all.csv",sf_all,list(sf_all[0]) if sf_all else ["domain"])
    register=[]
    for v in sorted(source_rows.values(), key=lambda x:(x["domain"],x["title"],x["observed_url"])):
        register.append({"domain":v["domain"],"title":v["title"],"observed_url":v["observed_url"],"url_note":v["url_note"],"appearance_types":"; ".join(sorted(v["appearance_types"])),"benchmark_sets":"; ".join(sorted(v["benchmark_sets"])),"run_ids":"; ".join(sorted(v["run_ids"]))})
    write_csv(ROOT/"observed-source-register.csv",register,list(register[0]) if register else ["domain"])

    core=[r for r in DATA if r["benchmark_set"]=="core"]
    competitors=defaultdict(lambda:{"mention_run_count":0,"recommendation_run_count":0,"first_named_competitor_run_count":0,"run_ids":set(),"prompt_ids":set()})
    for r in core:
        mentioned=set(r["mentioned_products"])
        recommended=set(r["recommended_products"])
        for name in mentioned|recommended:
            if name=="ChatGPT Session Saver": continue
            v=competitors[name]
            if name in mentioned: v["mention_run_count"]+=1
            if name in recommended: v["recommendation_run_count"]+=1
            if name in r["competitors_first"]: v["first_named_competitor_run_count"]+=1
            v["run_ids"].add(r["run_id"]); v["prompt_ids"].add(r["prompt_id"])
    comp_rows=[]
    for name,v in sorted(competitors.items(),key=lambda kv:(-kv[1]["recommendation_run_count"],-kv[1]["mention_run_count"],kv[0].lower())):
        comp_rows.append({"competitor_or_method":name,"mention_run_count":v["mention_run_count"],"recommendation_run_count":v["recommendation_run_count"],"first_named_competitor_run_count":v["first_named_competitor_run_count"],"response_denominator":len(core),"run_ids":"; ".join(sorted(v["run_ids"])),"prompt_ids":"; ".join(sorted(v["prompt_ids"]))})
    write_csv(ROOT/"competitor-visibility.csv",comp_rows,list(comp_rows[0]) if comp_rows else ["competitor_or_method"])

    def rate(rows, key):
        return {"numerator":sum(bool(r[key]) for r in rows),"denominator":len(rows),"rate":(sum(bool(r[key]) for r in rows)/len(rows) if rows else None)}
    metrics={"registered_core_valid_responses":len(core),"unique_core_prompts_tested":len({r["prompt_id"] for r in core}),"core_tested_prompt_ids":sorted({r["prompt_id"] for r in core}),"core_prompt_corpus_size":31,
             "registered_holdout_size":12,"registered_branded_size":6,"branded_responses":len([r for r in DATA if r["benchmark_set"]=="branded_diagnostic"]),
             "supplemental_responses_excluded":len([r for r in DATA if r["benchmark_set"]=="supplemental_unregistered"]),
             "overall_core_rates":{k:rate(core,k) for k in ["product_mentioned","owned_domain_cited","owned_domain_source_card","third_party_product_source_cited","third_party_product_source_card","positive_recommendation","first_recommendation","scenario_covered","landing_page_covered","landing_page_source_card","landing_page_explicit_citation"]},
             "suitable_core_responses":len([r for r in core if r["verified_fit_class"]=="suitable"]),
             "suitable_rates":{k:rate([r for r in core if r["verified_fit_class"]=="suitable"],k) for k in ["positive_recommendation","first_recommendation"]},
             "non_english_core_responses":len([r for r in core if r["language"]!="en"]),
             "cross_language_product_citation":{"numerator":sum(r["cross_language_product_citation"] for r in core if r["language"]!="en"),"denominator":len([r for r in core if r["language"]!="en"])},
             "cross_language_owned_article_citation":{"numerator":sum(r["cross_language_owned_article_citation"] for r in core if r["language"]!="en"),"denominator":len([r for r in core if r["language"]!="en"])},
             "by_product":{},
             "facts_core":{"correct":sum(sum(1 for x in r["facts"] if x["status"].startswith("correct")) for r in core),"contradicted":sum(sum(1 for x in r["facts"] if x["status"].startswith("contradicted")) for r in core),"unsupported":sum(sum(1 for x in r["facts"] if x["status"].startswith("unsupported")) for r in core),"unverifiable":sum(sum(1 for x in r["facts"] if x["status"].startswith("unverifiable")) for r in core)},
             "attempts_excluded_from_response_denominators":len(UNAVAILABLE)}
    for product in sorted({r["product"] for r in core}):
        rows=[r for r in core if r["product"]==product]
        metrics["by_product"][product]={"n":len(rows),**{k:rate(rows,k) for k in ["product_mentioned","owned_domain_cited","owned_domain_source_card","third_party_product_source_cited","third_party_product_source_card","positive_recommendation","first_recommendation","scenario_covered","landing_page_covered","landing_page_source_card","landing_page_explicit_citation"]}}
    (ROOT/"metrics.json").write_text(json.dumps(metrics,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"raw":len(DATA),"core":len(core),"branded":metrics["branded_responses"],"supplemental":metrics["supplemental_responses_excluded"],"source_domains":len(sf),"observed_sources":len(register),"competitors":len(comp_rows),"metrics":metrics["overall_core_rates"]},ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
