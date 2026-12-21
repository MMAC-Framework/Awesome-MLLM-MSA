#!/usr/bin/env python3
"""Backfill only missing paper metadata from the official arXiv API."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

import requests

ROOT = Path(__file__).resolve().parents[1]
API_URL = "https://export.arxiv.org/api/query"
ATOM = {"a": "http://www.w3.org/2005/Atom"}


def normalize_id(value: str) -> str:
    return re.sub(r"v\d+$", "", value.strip())


def is_placeholder(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    lowered = value.casefold()
    return any(token in lowered for token in ("full title not printed", "title not printed", "unknown title", "n/a"))


def query_arxiv(arxiv_ids: list[str], timeout: int = 30) -> dict[str, dict[str, Any]]:
    records: dict[str, dict[str, Any]] = {}
    for offset in range(0, len(arxiv_ids), 20):
        batch = arxiv_ids[offset : offset + 20]
        response = requests.get(
            API_URL,
            params={"id_list": ",".join(batch), "max_results": len(batch)},
            headers={"User-Agent": "Awesome-MLLM-MSA-metadata-hydrator/1.0"},
            timeout=timeout,
        )
        response.raise_for_status()
        root = ET.fromstring(response.content)
        for entry in root.findall("a:entry", ATOM):
            entry_id = normalize_id(entry.findtext("a:id", default="", namespaces=ATOM).rsplit("/", 1)[-1])
            if not entry_id:
                continue
            records[entry_id] = {
                "title": " ".join(entry.findtext("a:title", default="", namespaces=ATOM).split()),
                "authors": ", ".join(
                    " ".join(author.findtext("a:name", default="", namespaces=ATOM).split())
                    for author in entry.findall("a:author", ATOM)
                ),
                "published": entry.findtext("a:published", default="", namespaces=ATOM),
                "url": entry.findtext("a:id", default="", namespaces=ATOM),
            }
        if offset + 20 < len(arxiv_ids):
            time.sleep(3)
    return records


def tier(paper: dict[str, Any]) -> str:
    if paper.get("title") and paper.get("authors") and paper.get("year") and paper.get("venue"):
        return "full"
    if paper.get("title") and (paper.get("arxiv_id") or paper.get("paper_url")):
        return "partial"
    return "stub"


def hydrate(records: dict[str, dict[str, Any]], papers: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], dict[str, int], list[dict[str, str]]]:
    counts = {field: 0 for field in ("title", "authors", "year", "paper_url")}
    unmatched = []
    matched = 0
    for paper in papers:
        if not paper.get("arxiv_id"):
            continue
        key = normalize_id(paper["arxiv_id"])
        remote = records.get(key)
        if not remote:
            unmatched.append({"id": paper["id"], "arxiv_id": paper["arxiv_id"]})
            continue
        matched += 1
        changed = False
        if not paper.get("title") or is_placeholder(paper.get("title")):
            paper["title"] = remote["title"]
            counts["title"] += 1
            changed = True
        if not paper.get("authors"):
            paper["authors"] = remote["authors"] or None
            counts["authors"] += int(bool(remote["authors"]))
            changed = True
        if not paper.get("year") and remote.get("published"):
            paper["year"] = int(remote["published"][:4])
            counts["year"] += 1
            changed = True
        if not paper.get("paper_url") and remote.get("url"):
            paper["paper_url"] = remote["url"].replace("http://", "https://", 1)
            counts["paper_url"] += 1
            changed = True
        if changed:
            paper["metadata_source"] = "arxiv_api"
            paper["verified_date"] = dt.date.today().isoformat()
        paper["verification_tier"] = tier(paper)
    return papers, {**counts, "matched_records": matched, "unmatched_records": len(unmatched)}, unmatched


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=ROOT / "data" / "papers.json")
    parser.add_argument("--dry-run", action="store_true", help="query and report, but do not write papers.json")
    parser.add_argument("--timeout", type=int, default=30)
    args = parser.parse_args()

    papers = json.loads(args.data.read_text(encoding="utf-8"))
    arxiv_ids = sorted({normalize_id(paper["arxiv_id"]) for paper in papers if paper.get("arxiv_id")})
    batches = (len(arxiv_ids) + 19) // 20
    print(f"Querying official arXiv API for {len(arxiv_ids)} unique IDs in {batches} batch(es).")
    try:
        remote_records = query_arxiv(arxiv_ids, timeout=args.timeout)
    except (requests.RequestException, ET.ParseError, ValueError) as exc:
        print(f"OFFLINE_FALLBACK: arXiv hydration skipped cleanly: {exc}", file=sys.stderr)
        print(json.dumps({"dry_run": args.dry_run, "query_errors": 1, "updated_records": 0}, indent=2))
        return 0

    papers, counts, unmatched = hydrate(remote_records, papers)
    payload = {"dry_run": args.dry_run, "arxiv_ids": len(arxiv_ids), "field_fills": counts, "unmatched": unmatched}
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    if not args.dry_run and remote_records:
        args.data.write_text(json.dumps(papers, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
