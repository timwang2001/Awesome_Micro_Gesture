#!/usr/bin/env python3
"""Collect recent micro-gesture and micro-action arXiv papers for review."""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
README_PATH = ROOT / "README.md"
SEEN_IDS_PATH = ROOT / "data" / "seen_arxiv_ids.txt"

DATACITE_API_URL = "https://api.datacite.org/dois"
ARXIV_DATACITE_CLIENT = "arxiv.content"
QUERY_TERMS = (
    "micro gesture",
    "microgesture",
    "micro action",
    "microaction",
    "iMiGUE",
    "MA-52",
    "MMA-52",
    "MMA-82",
)
MICRO_MOVEMENT = re.compile(
    r"\bmicro[-\s\u2010-\u2015]?(?:gestures?|actions?)\b"
    r"|\b(?:imigue|ma[- ]?52|mma[- ]?(?:52|82))\b",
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


def fetch_recent_entries() -> list[dict]:
    today = dt.datetime.now(dt.timezone.utc).date()
    oldest_allowed = today - dt.timedelta(days=RECENT_DAYS)
    phrases = " OR ".join(f'"{term}"' for term in QUERY_TERMS)
    scope = f"titles.title:({phrases}) OR descriptions.description:({phrases})"
    params = {
        "client-id": ARXIV_DATACITE_CLIENT,
        "query": f"created:[{oldest_allowed.isoformat()} TO *] AND ({scope})",
        "sort": "-created",
        "page[size]": MAX_SEARCH_RESULTS,
        "fields[dois]": "url,titles,descriptions,creators,dates",
    }
    url = DATACITE_API_URL + "?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.api+json",
            "User-Agent": "Awesome-Micro-Gesture-ArXiv-Updater/2.0",
        },
    )
    for attempt in range(1, MAX_FETCH_RETRIES + 1):
        try:
            with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
                payload = json.load(response)
            break
        except (OSError, ValueError) as exc:
            if attempt == MAX_FETCH_RETRIES:
                raise RuntimeError(f"DataCite request failed after {MAX_FETCH_RETRIES} attempts: {exc}") from exc
            time.sleep(attempt * 3)

    entries: list[dict] = []
    for record in payload["data"]:
        attributes = record["attributes"]
        arxiv_id = normalize_arxiv_id(attributes["url"])
        titles = attributes.get("titles", [])
        first_submission = min(
            (item["date"] for item in attributes.get("dates", []) if item["dateType"] == "Submitted"),
            default="",
        )
        if not arxiv_id or not titles or not first_submission:
            continue
        published = dt.date.fromisoformat(first_submission[:10])
        if not oldest_allowed <= published <= today:
            continue

        title = " ".join(titles[0]["title"].split())
        abstract = " ".join(
            item["description"] for item in attributes.get("descriptions", [])
            if item["descriptionType"] == "Abstract"
        )
        authors = []
        for creator in attributes.get("creators", []):
            name = " ".join((creator.get("givenName") or "", creator.get("familyName") or "")).strip()
            authors.append(name or creator["name"])

        entries.append(
            {
                "id": arxiv_id,
                "title": title,
                "url": f"https://arxiv.org/abs/{arxiv_id}",
                "authors": authors,
                "published": published,
                "text_blob": f"{title} {abstract}",
            }
        )

    return sorted(entries, key=lambda paper: paper["published"], reverse=True)


def is_relevant(text_blob: str) -> bool:
    return MICRO_MOVEMENT.search(text_blob) is not None


def escape_table_text(text: str) -> str:
    return re.sub(r"([\\\[\]|`*_~])", r"\\\1", html.escape(text, quote=False))


def format_table_row(entry: dict) -> str:
    title = escape_table_text(entry["title"])
    authors = escape_table_text(", ".join(entry["authors"])) or "Unknown"
    paper = f"[{title}]({entry['url']})<br>Authors: {authors}"
    return f"| {entry['published']:%Y/%m} | - | {paper} | arXiv | - |"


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
        print(f"{level}: failed to fetch arXiv metadata from DataCite: {exc}", file=sys.stderr)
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
