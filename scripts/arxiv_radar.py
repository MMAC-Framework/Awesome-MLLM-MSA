#!/usr/bin/env python3
"""Weekly arXiv radar with strict deduplication and human-review staging."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[1]
API_URL = "https://export.arxiv.org/api/query"
ATOM = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
QUERY = (
    '(cat:cs.CL OR cat:cs.AI OR cat:cs.LG OR cat:cs.CV OR cat:cs.MM OR cat:cs.SD OR cat:eess.AS) '
    'AND (all:"multimodal sentiment" OR all:"multimodal aspect-based sentiment" OR all:"MABSA" '
    'OR (all:"multimodal emotion" AND (all:"LLM" OR all:"MLLM" OR all:"omni"))) '
    'AND (all:"LLM" OR all:"MLLM" OR all:"large language model" OR all:"vision-language" '
    'OR all:"reasoning" OR all:"GRPO" OR all:"missing modality" OR all:"language shortcut")'
)


def normalize_arxiv_id(value: str) -> str:
    value = value.rstrip("/").rsplit("/", 1)[-1]
    return re.sub(r"v\d+$", "", value.strip())


def normalize_title(value: str) -> str:
    return re.sub(r"\W+", " ", value.casefold().replace("&", " and ")).strip()


def fetch_arxiv(max_results: int = 25, timeout: int = 30) -> list[dict[str, Any]]:
    params = urllib.parse.urlencode(
        {
            "search_query": QUERY,
            "start": 0,
            "max_results": max_results,
            "sortBy": "submittedDate",
            "sortOrder": "descending",
        }
    )
    request = urllib.request.Request(
        f"{API_URL}?{params}",
        headers={"User-Agent": "Awesome-MLLM-MSA-weekly-radar/1.0"},
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        root = ET.fromstring(response.read())
    candidates = []
    for entry in root.findall("a:entry", ATOM):
        arxiv_id = normalize_arxiv_id(entry.findtext("a:id", default="", namespaces=ATOM))
        title = " ".join(entry.findtext("a:title", default="", namespaces=ATOM).split())
        summary = " ".join(entry.findtext("a:summary", default="", namespaces=ATOM).split())
        if not arxiv_id or not title:
            continue
        comment = " ".join(entry.findtext("arxiv:comment", default="", namespaces=ATOM).split())
        journal_ref = " ".join(entry.findtext("arxiv:journal_ref", default="", namespaces=ATOM).split())
        candidates.append(
            {
                "arxiv_id": arxiv_id,
                "title": title,
                "summary": summary,
                "published": entry.findtext("a:published", default="", namespaces=ATOM)[:10],
                "updated": entry.findtext("a:updated", default="", namespaces=ATOM)[:10],
                "url": f"https://arxiv.org/abs/{arxiv_id}",
                "authors": [
                    " ".join(author.findtext("a:name", default="", namespaces=ATOM).split())
                    for author in entry.findall("a:author", ATOM)
                ],
                "comment": comment,
                "journal_ref": journal_ref,
            }
        )
    return candidates


def filter_candidates(
    candidates: Iterable[dict[str, Any]],
    papers: list[dict[str, Any]],
    seen: dict[str, Any],
) -> list[dict[str, Any]]:
    known_ids = {normalize_arxiv_id(item["arxiv_id"]) for item in papers if item.get("arxiv_id")}
    known_ids.update(normalize_arxiv_id(item) for item in seen.get("arxiv_ids", []) if item)
    known_titles = {normalize_title(item["title"]) for item in papers if item.get("title")}
    known_titles.update(item for item in seen.get("normalized_titles", []) if item)
    result = []
    for candidate in candidates:
        if normalize_arxiv_id(candidate["arxiv_id"]) in known_ids:
            continue
        if normalize_title(candidate["title"]) in known_titles:
            continue
        result.append(candidate)
    return result


def heuristic_category(text: str) -> str:
    lowered = text.casefold()
    rules = [
        ("C8", ("mabsa", "aspect-based", "image-text", "sarcasm", "multimodal aspect")),
        ("C7", ("test-time", "continual", "calibration", "efficient", "distill", "sub-1b", "on-device")),
        ("C6", ("missing modality", "robust", "noise", "shortcut", "conflict", "incomplete")),
        ("C5", ("reasoning", "chain-of-thought", "cot", "grpo", "reinforcement", "explanation")),
        ("C4", ("end-to-end", "omni-modal", "native multimodal", "mllm")),
        ("C3", ("adapter", "lora", "peft", "frozen", "pseudo-token", "plugin")),
        ("C2", ("few-shot", "zero-shot", "in-context", "prompting")),
        ("C9", ("benchmark", "hallucination", "evaluation", "bias", "survey")),
    ]
    for category, keywords in rules:
        if any(keyword in lowered for keyword in keywords):
            return category
    return "C6"


def heuristic_tags(text: str) -> list[str]:
    tags = []
    patterns = {
        "MOSI": r"cmu[- ]mosi|\bmosi\b",
        "MOSEI": r"cmu[- ]mosei|\bmosei\b",
        "CH-SIMS": r"ch[- ]sims|\bsims\b",
        "CH-SIMSv2": r"ch[- ]simsv2|\bsimsv2\b",
        "Twitter-2015/2017": r"twitter[- ]?(2015|2017|15|17)",
        "MELD": r"\bmeld\b",
        "MER": r"multimodal emotion recognition|\bmer\b",
        "Missing modality": r"missing modality|incomplete multimodal",
        "Language shortcut": r"language shortcut|shortcut learning",
        "Reasoning/RL": r"chain[- ]of[- ]thought|\bcot\b|reinforcement learning|\bgrpo\b",
    }
    for label, pattern in patterns.items():
        if re.search(pattern, text, flags=re.IGNORECASE):
            tags.append(label)
    return tags


def github_urls(text: str) -> list[str]:
    return sorted(set(re.findall(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", text)))


def build_candidate(candidate: dict[str, Any]) -> dict[str, Any]:
    combined = " ".join(
        str(candidate.get(field, "")) for field in ("title", "summary", "comment", "journal_ref")
    )
    return {
        **candidate,
        "suggested_category": heuristic_category(combined),
        "benchmark_tags": heuristic_tags(combined),
        "github_urls": github_urls(combined),
        "status": "needs-human-audit",
    }


def build_issue_body(candidates: list[dict[str, Any]], run_date: str) -> str:
    lines = [
        f"## arXiv Radar — {run_date}",
        "",
        "> Auto-discovery only. These records are **not verified** and are not added to `data/papers.json`.",
        "> A maintainer must inspect the primary source and use the Add Paper form or a manual PR.",
        "",
    ]
    for candidate in candidates:
        tags = ", ".join(candidate["benchmark_tags"]) or "no benchmark tag detected"
        repos = ", ".join(candidate["github_urls"]) or "none detected"
        lines.extend(
            [
                f"- [ ] **{candidate['title']}**",
                f"  - arXiv: [{candidate['arxiv_id']}]({candidate['url']}) · Published: {candidate['published']}",
                f"  - Suggested category: `{candidate['suggested_category']}` (heuristic only)",
                f"  - Mentioned benchmarks: {tags}",
                f"  - Candidate code links: {repos}",
                f"  - Abstract: {candidate['summary']}",
            ]
        )
    lines.extend(
        [
            "",
            "### Maintainer checklist",
            "- [ ] Primary title, authors, venue, and URL verified",
            "- [ ] Category and paradigm audited",
            "- [ ] Dataset and protocol claims checked",
            "- [ ] No duplicate by normalized title or arXiv ID",
            "- [ ] Add through the issue form or a manual PR",
        ]
    )
    return "\n".join(lines)


def api_request(method: str, path: str, token: str, payload: dict[str, Any] | None = None) -> Any:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    request = urllib.request.Request(
        f"https://api.github.com{path}",
        data=data,
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "Awesome-MLLM-MSA-radar",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8") or "null")


def run_git(args: list[str]) -> None:
    subprocess.run(["git", *args], cwd=ROOT, check=True, text=True)


def create_draft_pr(
    candidates: list[dict[str, Any]],
    issue_number: int | None,
    run_date: str,
    token: str,
    repository: str,
) -> str:
    branch = f"bot/radar-{run_date}"
    existing = subprocess.run(
        ["git", "ls-remote", "--heads", "origin", branch],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    suffix = 1
    base_branch = branch
    while existing:
        suffix += 1
        branch = f"{base_branch}-{suffix}"
        existing = subprocess.run(
            ["git", "ls-remote", "--heads", "origin", branch],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()

    seen_path = ROOT / "data" / "state" / "seen_arxiv.json"
    seen = json.loads(seen_path.read_text(encoding="utf-8"))
    seen["arxiv_ids"] = sorted(
        set(seen.get("arxiv_ids", [])) | {candidate["arxiv_id"] for candidate in candidates}
    )
    seen["normalized_titles"] = sorted(
        set(seen.get("normalized_titles", [])) | {normalize_title(candidate["title"]) for candidate in candidates}
    )
    seen["last_run"] = run_date
    seen_path.write_text(json.dumps(seen, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    staging_path = ROOT / "data" / "staging" / f"radar-{run_date}.json"
    staging_path.parent.mkdir(parents=True, exist_ok=True)
    staging_path.write_text(json.dumps(candidates, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    run_git(["config", "user.name", "github-actions[bot]"])
    run_git(["config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"])
    run_git(["checkout", "-B", branch])
    run_git(["add", str(seen_path.relative_to(ROOT)), str(staging_path.relative_to(ROOT))])
    run_git(["commit", "-m", f"chore(radar): stage arXiv candidates for {run_date} [skip ci]"])
    run_git(["push", "-u", "origin", branch])

    body = build_issue_body(candidates, run_date)
    if issue_number:
        body += f"\n\nRelated tracking issue: #{issue_number}"
    pr = api_request(
        "POST",
        f"/repos/{repository}/pulls",
        token,
        {
            "title": f"Radar staging: {run_date}",
            "head": branch,
            "base": "main",
            "draft": True,
            "body": body,
        },
    )
    try:
        api_request(
            "POST",
            f"/repos/{repository}/issues/{pr['number']}/labels",
            token,
            {"labels": ["bot-pr", "radar"]},
        )
    except Exception as exc:
        print(f"WARN: could not apply PR labels: {exc}", file=sys.stderr)
    return pr["html_url"]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--create-draft-pr", action="store_true")
    parser.add_argument("--max-results", type=int, default=25)
    parser.add_argument("--date", default=dt.date.today().isoformat())
    args = parser.parse_args()

    dry_run = args.dry_run or os.environ.get("RADAR_DRY_RUN", "false").lower() == "true"
    create_pr = args.create_draft_pr or os.environ.get("RADAR_CREATE_DRAFT_PR", "false").lower() == "true"
    papers = json.loads((ROOT / "data" / "papers.json").read_text(encoding="utf-8"))
    seen = json.loads((ROOT / "data" / "state" / "seen_arxiv.json").read_text(encoding="utf-8"))

    try:
        raw_candidates = fetch_arxiv(args.max_results)
    except Exception as exc:
        print(f"RADAR_OFFLINE_FALLBACK: no state changed: {exc}", file=sys.stderr)
        print(json.dumps({"dry_run": dry_run, "candidates": 0, "error": 1}, indent=2))
        return 0

    candidates = [build_candidate(candidate) for candidate in filter_candidates(raw_candidates, papers, seen)]
    print(json.dumps({"dry_run": dry_run, "fetched": len(raw_candidates), "new_candidates": len(candidates)}, indent=2))
    if not candidates:
        return 0
    if dry_run:
        print(build_issue_body(candidates, args.date))
        return 0

    token = os.environ.get("GH_TOKEN")
    repository = os.environ.get("GITHUB_REPOSITORY")
    if not token or not repository:
        print("GH_TOKEN and GITHUB_REPOSITORY are required outside dry-run mode.", file=sys.stderr)
        return 2
    issue = api_request(
        "POST",
        f"/repos/{repository}/issues",
        token,
        {
            "title": f"arXiv Radar {args.date}",
            "body": build_issue_body(candidates, args.date),
            "labels": ["radar", "needs-audit"],
        },
    )
    print(f"Created tracking issue: {issue['html_url']}")
    if create_pr:
        pr_url = create_draft_pr(candidates, issue["number"], args.date, token, repository)
        print(f"Created Draft PR: {pr_url}")
    else:
        print("Draft PR disabled; seen_arxiv.json was not updated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
