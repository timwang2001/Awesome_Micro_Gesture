#!/usr/bin/env python3
"""Collect recent micro-gesture and micro-action arXiv papers for review."""

from __future__ import annotations

import datetime as dt
import html
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
README_PATH = ROOT / "README.md"
SEEN_IDS_PATH = ROOT / "data" / "seen_arxiv_ids.txt"

ARXIV_API_URL = "https://export.arxiv.org/api/query"
QUERY_TERMS = (
    "micro gesture",
    "micro-gesture",
    "microgesture",
    "micro action",
    "micro-action",
    "microaction",
    "iMiGUE",
    "MA-52",
    "MMA-52",
    "MMA-82",
    "MA-Bench",
)
MICRO_MOVEMENT = re.compile(
    r"\bmicro[-\s\u2010-\u2015]?(?:gestures?|actions?)\b"
    r"|\b(?:imigue|ma[- ]?(?:52|bench)|mma[- ]?(?:52|82))\b",
    re.IGNORECASE,
)
ARXIV_LINK = re.compile(
    r"https?://(?:(?:www|export)\.)?arxiv\.org/(?:abs|pdf)/"
    r"(?P<id>\d{4}\.\d{4,5}|[a-z][a-z.-]*/\d{7})(?:v\d+)?(?:\.pdf)?"
    r"(?=$|[\s#?)/>,\]])",
    re.IGNORECASE,
)
METHODS_HEADING = "## 🔨Methods"
TABLE_HEADER = "| Date | Institute | Paper | Publication | Resources |"
TABLE_SEPARATOR = "| --- | --- | --- | --- | --- |"

MAX_PER_RUN = 8
MAX_SEARCH_RESULTS = 80
RECENT_DAYS = 45
REQUEST_TIMEOUT_SECONDS = 25
MAX_FETCH_RETRIES = 3

NS = {
    "atom": "http://www.w3.org/2005/Atom",
}


def read_seen_ids(path: Path) -> set[str]:
    if not path.exists():
        return set()
    return {line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()}


def write_seen_ids(path: Path, ids: Iterable[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = sorted(set(ids))
    path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")


def normalize_arxiv_id(raw_id: str) -> str:
    match = ARXIV_LINK.fullmatch(raw_id)
    return match["id"].lower() if match else ""


def build_query() -> str:
    return " OR ".join(f'{field}:"{term}"' for term in QUERY_TERMS for field in ("ti", "abs"))


def get_text(node: ET.Element | None, default: str = "") -> str:
    if node is None or node.text is None:
        return default
    return re.sub(r"\s+", " ", node.text).strip()


def fetch_recent_entries() -> list[dict]:
    params = {
        "search_query": build_query(),
        "sortBy": "submittedDate",
        "sortOrder": "descending",
        "start": 0,
        "max_results": MAX_SEARCH_RESULTS,
    }
    url = ARXIV_API_URL + "?" + urllib.parse.urlencode(params)

    request = urllib.request.Request(url, headers={"User-Agent": "Awesome-Micro-Gesture-ArXiv-Updater/1.0"})
    payload: bytes | None = None
    last_error: Exception | None = None
    for attempt in range(1, MAX_FETCH_RETRIES + 1):
        try:
            with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
                payload = response.read()
            break
        except Exception as exc:  # noqa: BLE001 - keep error handling broad for network robustness.
            last_error = exc
            if attempt < MAX_FETCH_RETRIES:
                time.sleep(attempt * 3)
            else:
                raise RuntimeError(f"arXiv request failed after {MAX_FETCH_RETRIES} attempts: {last_error}") from exc

    if payload is None:
        raise RuntimeError("arXiv response payload is empty.")

    root = ET.fromstring(payload)
    if root.tag != f"{{{NS['atom']}}}feed":
        raise RuntimeError("arXiv did not return an Atom feed.")

    entries: list[dict] = []
    now = dt.datetime.now(dt.timezone.utc)
    oldest_allowed = now - dt.timedelta(days=RECENT_DAYS)

    for entry in root.findall("atom:entry", NS):
        raw_id = get_text(entry.find("atom:id", NS))
        summary = get_text(entry.find("atom:summary", NS))
        if "/api/errors" in raw_id:
            raise RuntimeError(f"arXiv API error: {summary}")
        arxiv_id = normalize_arxiv_id(raw_id)
        title = get_text(entry.find("atom:title", NS))
        published_text = get_text(entry.find("atom:published", NS))
        if not arxiv_id or not title or not published_text:
            continue
        published = dt.datetime.fromisoformat(published_text.replace("Z", "+00:00"))
        if not oldest_allowed <= published <= now:
            continue

        authors = [get_text(author.find("atom:name", NS)) for author in entry.findall("atom:author", NS)]
        authors = [name for name in authors if name]

        entries.append(
            {
                "id": arxiv_id,
                "title": title,
                "url": f"https://arxiv.org/abs/{arxiv_id}",
                "authors": authors,
                "published": published.strftime("%Y/%m"),
                "text_blob": f"{title} {summary}",
            }
        )

    return entries


def is_relevant(text_blob: str) -> bool:
    return MICRO_MOVEMENT.search(text_blob) is not None


def escape_table_text(text: str) -> str:
    return re.sub(r"([\\\[\]|`*_~])", r"\\\1", html.escape(text, quote=False))


def format_table_row(entry: dict) -> str:
    title = escape_table_text(entry["title"])
    authors = escape_table_text(", ".join(entry["authors"])) or "Unknown"
    paper = f"[{title}]({entry['url']})<br>Authors: {authors}"
    return f"| {entry['published']} | - | {paper} | arXiv | - |"


def update_methods_table(readme_text: str, new_rows: list[str]) -> str:
    lines = readme_text.splitlines()
    section_start = lines.index(METHODS_HEADING) + 1
    table_start = next(
        (i for i in range(section_start, len(lines)) if lines[i].startswith((TABLE_HEADER, "## "))),
        len(lines),
    )
    if lines[table_start : table_start + 2] != [TABLE_HEADER, TABLE_SEPARATOR]:
        raise ValueError("The README Methods section is missing its expected table.")

    data_start = table_start + 2
    data_end = data_start
    while data_end < len(lines) and lines[data_end].startswith("|"):
        data_end += 1

    existing_rows = lines[data_start:data_end]
    # Keep existing rows first within each YYYY/MM.
    merged_rows = sorted(existing_rows + new_rows, key=lambda row: row.split("|", 2)[1].strip(), reverse=True)
    updated = "\n".join(lines[:data_start] + merged_rows + lines[data_end:])
    return updated + ("\n" if readme_text.endswith("\n") else "")


def report_candidates(rows: list[str]) -> None:
    summary_path = os.getenv("GITHUB_STEP_SUMMARY")
    if not summary_path:
        return

    lines = ["### arXiv review candidates", ""]
    if rows:
        lines.extend([TABLE_HEADER, TABLE_SEPARATOR, *rows, ""])
        lines.append("Download the `arxiv-candidates` artifact for the proposed patch.")
    else:
        lines.append(f"No new matching papers were found in the last {RECENT_DAYS} days.")

    with Path(summary_path).open("a", encoding="utf-8") as summary:
        summary.write("\n".join(lines) + "\n")


def main() -> int:
    if not README_PATH.exists():
        print(f"ERROR: README not found at {README_PATH}", file=sys.stderr)
        return 1

    readme_text = README_PATH.read_text(encoding="utf-8")
    seen_ids = read_seen_ids(SEEN_IDS_PATH)
    listed_ids = {match["id"].lower() for match in ARXIV_LINK.finditer(readme_text)}
    known_ids = seen_ids | listed_ids

    try:
        entries = fetch_recent_entries()
    except Exception as exc:
        strict_mode = os.getenv("ARXIV_STRICT_FETCH", "0") == "1"
        level = "ERROR" if strict_mode else "WARNING"
        print(f"{level}: failed to fetch arXiv feed: {exc}", file=sys.stderr)
        if strict_mode:
            return 1
        print("Continuing without README/data changes because strict fetch mode is disabled.")
        return 0

    deduped: dict[str, dict] = {}
    for item in entries:
        if item["id"] not in deduped:
            deduped[item["id"]] = item

    candidate_entries = [item for item in deduped.values() if is_relevant(item["text_blob"])]
    new_entries = [item for item in candidate_entries if item["id"] not in known_ids][:MAX_PER_RUN]

    if not new_entries:
        report_candidates([])
        print("No new relevant papers found; README and seen IDs are unchanged.")
        return 0

    rows = [format_table_row(entry) for entry in new_entries]
    updated_readme = update_methods_table(readme_text, rows)
    README_PATH.write_text(updated_readme, encoding="utf-8")

    updated_seen = set(seen_ids)
    updated_seen.update(entry["id"] for entry in new_entries)
    write_seen_ids(SEEN_IDS_PATH, updated_seen)
    report_candidates(rows)

    print(
        f"Fetched {len(entries)} recent entries, {len(candidate_entries)} passed filters, "
        f"added {len(new_entries)} new paper(s)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
