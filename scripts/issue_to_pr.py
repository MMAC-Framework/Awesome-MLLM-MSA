#!/usr/bin/env python3
"""Convert an approved GitHub Issue Form into a validated bot pull request."""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

from hydrate_arxiv import query_arxiv

ROOT = Path(__file__).resolve().parents[1]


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
            "User-Agent": "Awesome-MLLM-MSA-issue-bot",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8") or "null")


def parse_issue_form(body: str) -> dict[str, str | None]:
    """Parse GitHub Issue Form headings without evaluating untrusted Markdown."""
    result: dict[str, str | None] = {}
    matches = list(re.finditer(r"^###\s+([^\n]+)\s*$", body, flags=re.MULTILINE))
    for index, match in enumerate(matches):
        heading = match.group(1).strip()
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(body)
        value = body[start:end].strip()
        value = re.sub(r"<!--[\s\S]*?-->", "", value).strip()
        if value in {"_No response_", "No response", ""}:
            result[heading] = None
        else:
            result[heading] = value
    return result


def optional(value: str | None) -> str | None:
    if value is None:
        return None
    value = value.strip()
    return None if value in {"", "N/A", "_No response_"} else value


def category_from(value: str | None) -> str:
    match = re.search(r"\bC[1-9]\b", value or "")
    if not match:
        raise ValueError("Category must be C1 through C9")
    return match.group(0)


def split_datasets(value: str | None) -> list[str]:
    return [part.strip() for part in re.split(r"[,，;\n]+", value or "") if part.strip()]


def verification_tier(paper: dict[str, Any]) -> str:
    if paper.get("title") and paper.get("authors") and paper.get("year") and paper.get("venue"):
        return "full"
    if paper.get("title") and (paper.get("arxiv_id") or paper.get("paper_url")):
        return "partial"
    return "stub"


def make_paper_id(title: str, year: str | None, arxiv_id: str | None) -> str:
    if arxiv_id:
        return "arxiv-" + re.sub(r"[^a-z0-9]+", "-", arxiv_id.casefold()).strip("-")
    words = re.findall(r"[a-z0-9]+", title.casefold())[:6]
    stem = "-".join(words) or "paper"
    return f"{stem}-{year or 'undated'}"[:100].strip("-")


def paper_from_issue(body: str, issue_number: int = 0, hydrate: bool = True) -> dict[str, Any]:
    fields = parse_issue_form(body)
    title = optional(fields.get("Paper Title"))
    if not title:
        raise ValueError("Paper Title is required")
    category = category_from(optional(fields.get("Category")))
    year_raw = optional(fields.get("Year"))
    year = int(year_raw) if year_raw and year_raw.isdigit() else None
    arxiv_id = optional(fields.get("arXiv ID"))
    if arxiv_id:
        arxiv_id = re.sub(r"v\d+$", "", arxiv_id)
    paper = {
        "id": make_paper_id(title, str(year) if year else None, arxiv_id),
        "category": category,
        "secondary_categories": [],
        "title": title,
        "authors": optional(fields.get("Authors")),
        "year": year,
        "venue": optional(fields.get("Venue")),
        "status": optional(fields.get("Status")) or "N/A",
        "paper_url": optional(fields.get("Paper URL")),
        "arxiv_id": arxiv_id,
        "code_url": optional(fields.get("GitHub Code URL")),
        "paradigm": optional(fields.get("Paradigm")) or "N/A",
        "backbone_llm": optional(fields.get("Backbone LLM / MLLM")),
        "non_text_encoders": optional(fields.get("Non-text Encoders")),
        "datasets": split_datasets(fields.get("Datasets")),
        "alignment": optional(fields.get("Alignment")) or "N/A",
        "one_line_contribution": optional(fields.get("One-line Contribution")) or "N/A",
        "key_boundary_or_caveat": optional(fields.get("Known Limitation or Caveat")) or "N/A",
        "metadata_source": "issue_form",
        "verified_date": dt.date.today().isoformat(),
        "verification_tier": "partial",
        "aplus_session": optional(fields.get("Aplus 云组会 Reading Session")),
        "protocol_notes": None,
    }
    if hydrate and arxiv_id:
        try:
            remote = query_arxiv([arxiv_id]).get(arxiv_id)
        except Exception as exc:
            print(f"WARN: arXiv hydration unavailable: {exc}", file=sys.stderr)
            remote = None
        if remote:
            paper["title"] = paper["title"] or remote.get("title")
            paper["authors"] = paper["authors"] or remote.get("authors")
            paper["year"] = paper["year"] or (int(remote["published"][:4]) if remote.get("published") else None)
            paper["paper_url"] = paper["paper_url"] or remote.get("url", "").replace("http://", "https://", 1)
            paper["metadata_source"] = "issue_form+arxiv_api"
    paper["verification_tier"] = verification_tier(paper)
    return paper


def metric_key(value: str) -> str:
    normalized = re.sub(r"[^a-z0-9]+", "_", value.casefold()).strip("_")
    replacements = {
        "acc_2": "acc2",
        "accuracy": "acc",
        "macro_f1": "macro_f1",
        "weighted_f1": "weighted_f1",
    }
    return replacements.get(normalized, normalized)


def parse_metrics(value: str | None) -> dict[str, int | float | str | None]:
    metrics: dict[str, int | float | str | None] = {}
    for part in re.split(r"[;\n；]+", value or ""):
        if not part.strip():
            continue
        if "=" in part:
            key, raw = part.split("=", 1)
        elif ":" in part:
            key, raw = part.split(":", 1)
        else:
            key, raw = f"metric_{len(metrics) + 1}", part
        raw = raw.strip()
        try:
            parsed: int | float | str = float(raw) if "." in raw else int(raw)
        except ValueError:
            parsed = raw or None
        metrics[metric_key(key)] = parsed
    if not metrics:
        raise ValueError("At least one metric is required")
    return metrics


def leaderboard_from_issue(body: str, issue_number: int = 0) -> dict[str, Any]:
    fields = parse_issue_form(body)
    dataset = optional(fields.get("Dataset"))
    subtrack = optional(fields.get("Task / Sub-track"))
    model = optional(fields.get("Model"))
    source = optional(fields.get("Primary Source URL"))
    table_reference = optional(fields.get("Primary Table Reference"))
    if not dataset or not subtrack or not model or not source:
        raise ValueError("Dataset, Task / Sub-track, Model, and Primary Source URL are required")
    if not source.startswith(("https://", "http://")):
        raise ValueError("Primary Source URL must use http:// or https://")
    acc2 = optional(fields.get("Acc-2 Protocol")) or "N/A"
    f1 = optional(fields.get("F1 Protocol")) or "N/A"
    if acc2 not in {"Has-0", "Non-0", "Both", "N/A"}:
        raise ValueError("Invalid Acc-2 protocol")
    if f1 not in {"Has-0", "Non-0", "Both", "Weighted-F1", "Macro-F1", "Micro-F1", "N/A"}:
        raise ValueError("Invalid F1 protocol")
    if "mosi" in dataset.casefold() and acc2 == "N/A":
        raise ValueError("CMU-MOSI/MOSEI rows require an explicit Has-0 or Non-0 Acc-2 protocol")
    if "mosei" in dataset.casefold() and acc2 == "N/A":
        raise ValueError("CMU-MOSI/MOSEI rows require an explicit Has-0 or Non-0 Acc-2 protocol")
    alignment = "Image-Text" if any(task in subtrack for task in ("JMASA", "JMABSA", "MABSA", "MASC")) else (
        "Aligned" if "Aligned" in subtrack and "Unaligned" not in subtrack
        else "Unaligned" if "Unaligned" in subtrack
        else "Video-Audio-Text" if "MR-Bench" in subtrack
        else "Not Stated"
    )
    seeds_raw = optional(fields.get("Seed Count"))
    seeds = int(seeds_raw) if seeds_raw and seeds_raw.isdigit() else None
    metrics = parse_metrics(optional(fields.get("Metrics")))
    return {
        "id": f"issue-{issue_number}",
        "dataset": dataset,
        "task": subtrack,
        "metric": ", ".join(metrics.keys()),
        "protocol": {
            "alignment": alignment,
            "acc2_protocol": acc2,
            "f1_protocol": f1,
            "seed_count": seeds,
            "table_reference": table_reference,
        },
        "rows": [
            {
                "model": model,
                "year": int(optional(fields.get("Year"))) if optional(fields.get("Year")) else None,
                "metrics": metrics,
                "seeds": seeds,
                "source": source,
                "table_reference": table_reference,
                "notes": optional(fields.get("Protocol Notes")),
            }
        ],
    }


def append_bibtex(paper: dict[str, Any]) -> None:
    path = ROOT / "bibtex" / "references.bib"
    text = path.read_text(encoding="utf-8")
    key = "arxiv" + re.sub(r"[^a-z0-9]", "", paper["arxiv_id"].casefold())
    if re.search(rf"@\w+\s*\{{\s*{re.escape(key)}\s*,", text):
        return
    fields = [
        f"  title={{{paper['title']}}}",
        f"  journal={{arXiv preprint arXiv:{paper['arxiv_id']}}}",
        f"  year={{{paper['year']}}}" if paper.get("year") else None,
        f"  url={{https://arxiv.org/abs/{paper['arxiv_id']}}}",
    ]
    if paper.get("authors"):
        fields.insert(1, f"  author={{{paper['authors']}}}")
    entry = "@article{" + key + ",\n" + ",\n".join(field for field in fields if field) + "\n}\n"
    path.write_text(text.rstrip() + "\n\n" + entry, encoding="utf-8")


def comment(token: str, repository: str, issue_number: int, body: str) -> None:
    api_request("POST", f"/repos/{repository}/issues/{issue_number}/comments", token, {"body": body})


def remove_label(token: str, repository: str, issue_number: int, label: str) -> None:
    try:
        api_request(
            "DELETE",
            f"/repos/{repository}/issues/{issue_number}/labels/{urllib.parse.quote(label, safe='')}",
            token,
        )
    except urllib.error.HTTPError as exc:
        if exc.code != 404:
            raise


def run(command: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, cwd=ROOT, check=False, capture_output=True, text=True)


def fail_submission(token: str, repository: str, issue_number: int, message: str) -> int:
    comment(token, repository, issue_number, f"## Bot validation failed\n\n{message}\n\n`approved-for-pr` was removed. Correct the form and ask a maintainer to re-approve.")
    remove_label(token, repository, issue_number, "approved-for-pr")
    print(message, file=sys.stderr)
    return 1


def main() -> int:
    token = os.environ.get("GH_TOKEN", "")
    repository = os.environ.get("GITHUB_REPOSITORY", "")
    actor = os.environ.get("ACTOR_LOGIN", "")
    issue_number = int(os.environ.get("ISSUE_NUMBER", "0"))
    if not token or not repository or not issue_number or not actor:
        print("Missing GH_TOKEN, GITHUB_REPOSITORY, ISSUE_NUMBER, or ACTOR_LOGIN", file=sys.stderr)
        return 2

    permission = api_request("GET", f"/repos/{repository}/collaborators/{actor}/permission", token)
    if permission.get("permission") not in {"admin", "maintain", "write"}:
        return fail_submission(token, repository, issue_number, "The account that applied `approved-for-pr` does not have write, maintain, or admin permission.")

    issue = api_request("GET", f"/repos/{repository}/issues/{issue_number}", token)
    labels = {label["name"] for label in issue.get("labels", [])}
    body = issue.get("body") or ""
    issue_author = issue.get("user", {}).get("login", "contributor")
    branch = f"bot/issue-{issue_number}"
    run(["git", "checkout", "-B", branch])
    changed: list[str] = []
    try:
        if "paper-submission" in labels:
            paper = paper_from_issue(body, issue_number)
            path = ROOT / "data" / "papers.json"
            papers = json.loads(path.read_text(encoding="utf-8"))
            if any(existing["id"] == paper["id"] for existing in papers):
                raise ValueError(f"Paper id already exists: {paper['id']}")
            papers.append(paper)
            papers.sort(key=lambda item: (item["category"], item.get("year") or 9999, item["title"].casefold()))
            path.write_text(json.dumps(papers, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            changed.extend([str(path.relative_to(ROOT))])
            if paper.get("arxiv_id"):
                append_bibtex(paper)
                changed.append("bibtex/references.bib")
            record_label = f"paper `{paper['id']}`"
        elif "leaderboard-submission" in labels:
            board = leaderboard_from_issue(body, issue_number)
            path = ROOT / "data" / "leaderboards.json"
            boards = json.loads(path.read_text(encoding="utf-8"))
            boards["leaderboards"].append(board)
            boards["last_updated"] = dt.date.today().isoformat()
            path.write_text(json.dumps(boards, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            changed.append(str(path.relative_to(ROOT)))
            record_label = f"benchmark row `{board['id']}`"
        else:
            raise ValueError("Issue must have paper-submission or leaderboard-submission")

        run_result = run([sys.executable, "scripts/render_readme.py"])
        if run_result.returncode:
            raise ValueError(f"Render failed:\n{run_result.stderr or run_result.stdout}")
        changed.extend(["README.md", "data/stats.json", "docs/by-category", "docs/reading-path.md"])
        valid_result = run([sys.executable, "scripts/validate.py"])
        if valid_result.returncode:
            raise ValueError(f"Repository validation failed:\n{valid_result.stderr or valid_result.stdout}")
    except Exception as exc:
        run(["git", "reset", "--hard", "HEAD"])
        return fail_submission(token, repository, issue_number, str(exc))

    run(["git", "config", "user.name", "github-actions[bot]"])
    run(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"])
    run(["git", "add", *changed])
    commit = run(["git", "commit", "-m", f"feat(bot): ingest issue #{issue_number} [skip ci]"])
    if commit.returncode:
        return fail_submission(token, repository, issue_number, f"Commit failed:\n{commit.stderr}")
    push = run(["git", "push", "--force", "-u", "origin", branch])
    if push.returncode:
        return fail_submission(token, repository, issue_number, f"Push failed:\n{push.stderr}")

    pr = api_request(
        "POST",
        f"/repos/{repository}/pulls",
        token,
        {
            "title": f"Bot ingest: issue #{issue_number}",
            "head": branch,
            "base": "main",
            "body": (
                f"Closes #{issue_number}\n\n"
                f"Automated ingestion of {record_label} after maintainer approval.\n\n"
                "- [x] Structured Issue Form parsed\n"
                "- [x] Schema and duplicate checks passed\n"
                "- [x] README/docs/stats rendered\n"
                "- [x] Repository tests and protocol validation passed\n"
                f"\nContribution credit: @{issue_author}. Repository contribution does not imply academic co-authorship."
            ),
        },
    )
    try:
        api_request(
            "POST",
            f"/repos/{repository}/issues/{pr['number']}/labels",
            token,
            {"labels": ["bot-pr", "verified"]},
        )
    except Exception as exc:
        print(f"WARN: could not apply PR labels: {exc}", file=sys.stderr)
    comment(token, repository, issue_number, f"@{issue_author}, the audited bot PR is ready: {pr['html_url']}")
    print(pr["html_url"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
