#!/usr/bin/env python3
"""Validate JSON data, protocol hygiene, BibTeX, SVG, YAML, and render state."""

from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def normalize_title(value: str) -> str:
    return re.sub(r"\W+", " ", value.casefold().replace("&", " and ")).strip()


def schema_errors(instance: Any, schema_path: Path, label: str) -> list[str]:
    schema = load_json(schema_path)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    return [f"{label}: {'/'.join(map(str, error.path))}: {error.message}" for error in validator.iter_errors(instance)]


def check_urls(value: Any, path: str = "$") -> list[str]:
    errors = []
    if isinstance(value, dict):
        for key, child in value.items():
            child_path = f"{path}.{key}"
            if (key.endswith("_url") or key == "url") and child is not None:
                parsed = urlparse(child) if isinstance(child, str) else None
                if not parsed or parsed.scheme not in {"http", "https"} or not parsed.netloc:
                    errors.append(f"invalid URL at {child_path}: {child!r}")
            errors.extend(check_urls(child, child_path))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            errors.extend(check_urls(child, f"{path}[{index}]"))
    return errors


def check_bibtex(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    errors = []
    depth = 0
    in_quote = False
    escaped = False
    for char in text:
        if escaped:
            escaped = False
            continue
        if char == "\\":
            escaped = True
        elif char == '"':
            in_quote = not in_quote
        elif not in_quote and char == "{":
            depth += 1
        elif not in_quote and char == "}":
            depth -= 1
            if depth < 0:
                errors.append("BibTeX has an unmatched closing brace")
                break
    if depth != 0:
        errors.append(f"BibTeX braces are unbalanced (depth={depth})")
    keys = re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", text)
    duplicates = sorted({key for key in keys if keys.count(key) > 1})
    if duplicates:
        errors.append(f"BibTeX duplicate keys: {', '.join(duplicates)}")
    if len(keys) < 35:
        errors.append(f"Expected at least 35 merged BibTeX entries, found {len(keys)}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skip-render-check", action="store_true")
    args = parser.parse_args()
    errors: list[str] = []

    papers = load_json(ROOT / "data" / "papers.json")
    leaderboards = load_json(ROOT / "data" / "leaderboards.json")
    datasets = load_json(ROOT / "data" / "datasets.json")
    surveys = load_json(ROOT / "data" / "surveys.json")
    link_registry = load_json(ROOT / "data" / "verified_paper_links.json")
    metadata_registry = load_json(ROOT / "data" / "verified_paper_metadata.json")
    for paper in papers:
        errors.extend(schema_errors(paper, ROOT / "schemas" / "paper.schema.json", f"paper {paper.get('id', '?')}"))
    errors.extend(schema_errors(leaderboards, ROOT / "schemas" / "leaderboard.schema.json", "leaderboard"))
    for dataset in datasets:
        errors.extend(schema_errors(dataset, ROOT / "schemas" / "dataset.schema.json", f"dataset {dataset.get('id', '?')}"))

    for collection, label in ((papers, "paper id"), (datasets, "dataset id")):
        ids = [item["id"] for item in collection]
        duplicates = sorted({value for value in ids if ids.count(value) > 1})
        if duplicates:
            errors.append(f"Duplicate {label}: {', '.join(duplicates)}")

    arxiv_ids = [re.sub(r"v\d+$", "", item["arxiv_id"]) for item in papers if item.get("arxiv_id")]
    duplicate_arxiv = sorted({value for value in arxiv_ids if arxiv_ids.count(value) > 1})
    if duplicate_arxiv:
        errors.append(f"Duplicate arXiv IDs: {', '.join(duplicate_arxiv)}")

    titles = [normalize_title(item["title"]) for item in papers]
    duplicate_titles = sorted({value for value in titles if titles.count(value) > 1})
    if duplicate_titles:
        errors.append(f"Duplicate normalized paper titles: {', '.join(duplicate_titles)}")

    allowed_categories = {f"C{index}" for index in range(1, 10)}
    for paper in papers:
        if paper["category"] not in allowed_categories:
            errors.append(f"Invalid category on {paper['id']}: {paper['category']}")
        if not paper.get("paper_url") and not paper.get("arxiv_id"):
            errors.append(f"Paper {paper['id']} has no verified public paper or project link")

    for board in leaderboards["leaderboards"] + leaderboards.get("missing_modality_intramodal", []):
        claims_cmu = any(token in board["dataset"].casefold() for token in ("mosi", "mosei"))
        if claims_cmu:
            protocol = board["protocol"]
            if not protocol.get("alignment") or not protocol.get("acc2_protocol"):
                errors.append(f"CMU protocol fields missing in leaderboard {board['id']}")
    for pending in leaderboards["pending_pass2"]:
        for field in ("alignment", "acc2_protocol", "f1_protocol", "seed_count"):
            if field not in pending:
                errors.append(f"Pending CMU protocol field {field} missing")

    for dataset in datasets:
        if not isinstance(dataset.get("is_multimodal"), bool):
            errors.append(f"Dataset {dataset['id']} must have an explicit boolean is_multimodal")
    dimabsa = next((item for item in datasets if item["id"] == "semeval2026_dimabsa"), None)
    if not dimabsa or dimabsa.get("is_multimodal") is not False:
        errors.append("semeval2026_dimabsa must be explicitly marked is_multimodal=false")

    for survey in surveys:
        for field in ("title", "authors", "venue", "identifier", "url"):
            if not survey.get(field):
                errors.append(f"Survey {survey.get('id', '?')} is missing {field}")
        if not str(survey.get("identifier", "")).startswith("DOI:"):
            errors.append(f"Survey {survey.get('id', '?')} is missing a DOI identifier")

    paper_ids = {paper["id"] for paper in papers}
    for paper_id, metadata in link_registry.get("entries", {}).items():
        if paper_id not in paper_ids:
            errors.append(f"Verified paper-link target does not exist: {paper_id}")
        if not metadata.get("metadata_source"):
            errors.append(f"Verified paper-link entry lacks metadata_source: {paper_id}")
        for field in ("paper_url", "code_url"):
            url = metadata.get(field)
            if url and (
                url == "#"
                or "openreview.net/profile" in url
                or "openreview.net/search" in url
                or "researchgate.net" in url
            ):
                errors.append(f"Non-direct {field} in verified link registry: {paper_id}")

    audit_report = metadata_registry.get("audit_report")
    if audit_report and not (ROOT / audit_report).exists():
        errors.append(f"Verified paper-metadata audit report is missing: {audit_report}")
    allowed_metadata_fields = {"title", "authors", "year", "venue", "doi", "paper_url", "key_boundary_or_caveat"}
    for paper_id, entry in metadata_registry.get("entries", {}).items():
        if paper_id not in paper_ids:
            errors.append(f"Verified paper-metadata target does not exist: {paper_id}")
        if not isinstance(entry.get("audit_entry"), int):
            errors.append(f"Verified paper-metadata entry lacks audit_entry: {paper_id}")
        if entry.get("verdict") not in {"MINOR", "MISMATCH"}:
            errors.append(f"Verified paper-metadata entry has invalid verdict: {paper_id}")
        if not entry.get("metadata_source") or not entry.get("verified_date"):
            errors.append(f"Verified paper-metadata entry lacks provenance: {paper_id}")
        fields = entry.get("fields")
        if not isinstance(fields, dict) or not fields:
            errors.append(f"Verified paper-metadata entry has no correction fields: {paper_id}")
        elif unknown := sorted(set(fields) - allowed_metadata_fields):
            errors.append(f"Unsupported verified paper-metadata fields on {paper_id}: {', '.join(unknown)}")

    excluded_unverifiable = {"tie2026", "msmsasm"}
    present_excluded = sorted(paper_ids & excluded_unverifiable)
    if present_excluded:
        errors.append(f"Unverifiable papers must not be published: {', '.join(present_excluded)}")
    for paper in papers:
        title = str(paper.get("title") or "")
        authors = paper.get("authors")
        if "full title not printed" in title.casefold() or "title not printed" in title.casefold():
            errors.append(f"Paper {paper['id']} still has a placeholder title")
        if isinstance(authors, str) and re.search(r"\bet al\b|等", authors, re.IGNORECASE):
            errors.append(f"Paper {paper['id']} still has a truncated author list")
        for field in ("authors", "year", "venue"):
            if not paper.get(field):
                errors.append(f"Audited paper {paper['id']} is missing {field}")

    errors.extend(check_urls(papers, "papers"))
    errors.extend(check_urls(leaderboards, "leaderboards"))
    errors.extend(check_urls(datasets, "datasets"))
    errors.extend(check_urls(surveys, "surveys"))
    errors.extend(check_urls(link_registry, "verified_paper_links"))
    errors.extend(check_bibtex(ROOT / "bibtex" / "references.bib"))

    for svg in sorted((ROOT / "assets").glob("*.svg")):
        try:
            ET.parse(svg)
        except ET.ParseError as exc:
            errors.append(f"{svg.relative_to(ROOT)} is not well-formed XML: {exc}")

    for yaml_path in sorted((ROOT / ".github").rglob("*.yml")):
        try:
            yaml.safe_load(yaml_path.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            errors.append(f"{yaml_path.relative_to(ROOT)} YAML error: {exc}")

    if len(papers) < 100:
        errors.append(f"Expected the merged Pass 1/Pass 2 corpus, found only {len(papers)} papers")
    if len(datasets) < 20:
        errors.append(f"Expected at least 20 datasets, found {len(datasets)}")

    stats_path = ROOT / "data" / "stats.json"
    if stats_path.exists():
        stats = load_json(stats_path)
        if stats.get("schemaVersion") != 1:
            errors.append("data/stats.json must be Shields.io endpoint compatible (schemaVersion=1)")

    if not args.skip_render_check and (ROOT / "README.md").exists():
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        if "<!-- BEGIN:" in readme or "<!-- END:" in readme:
            errors.append("README.md contains unresolved template slot markers")
        if "SLOT" in readme:
            errors.append("README.md contains a raw SLOT placeholder")

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} issue(s))", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    bibtex_count = len(re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", (ROOT / "bibtex" / "references.bib").read_text(encoding="utf-8")))
    print(
        f"VALIDATION PASSED: {len(papers)} papers, "
        f"{sum(len(board['rows']) for board in leaderboards['leaderboards'])} leaderboard rows, "
        f"{len(datasets)} datasets, {bibtex_count} BibTeX entries, "
        f"{len(list((ROOT / 'assets').glob('*.svg')))} SVG assets, "
        f"{len(list((ROOT / '.github').rglob('*.yml')))} YAML files."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
