#!/usr/bin/env python3
"""Render README, category pages, reading path, and Shields stats from JSON."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import quote, urlparse

ROOT = Path(__file__).resolve().parents[1]
REPO = "MMAC-Framework/Awesome-MLLM-MSA"

CATEGORY_META = {
    "C1": (
        "Classic Pre-LLM Bridge Baselines",
        "classic-bridge",
        "Tensor fusion, cross-modal attention, self-supervised unimodal auxiliaries, and Chinese video-audio-text baselines.",
    ),
    "C2": (
        "Prompting, In-Context Learning, Zero-Shot & Few-Shot",
        "prompting-few-shot",
        "LLM/MLLM prompting and few-shot work that uses language priors without a full end-to-end multimodal finetune.",
    ),
    "C3": (
        "Frozen-LLM Adapters, Plugins & PEFT/LoRA",
        "frozen-llm-adapters",
        "Frozen backbones, lightweight adapters, pseudo-tokens, prototype prompts, and parameter-efficient multimodal integration.",
    ),
    "C4": (
        "End-to-End Fine-Tuned MLLMs & Omni-Modal Models",
        "end-to-end-mllm",
        "Native multimodal models finetuned for sentiment/emotion, including audio-video-text and omni-modal systems.",
    ),
    "C5": (
        "Reasoning, CoT, Distillation, Explanation & RL",
        "reasoning-rl",
        "Structured reasoning, chain-of-thought distillation, explanation evaluation, and reinforcement-learning methods.",
    ),
    "C6": (
        "Robustness, Missing Modality, Noise & Shortcut",
        "robustness-shortcuts",
        "Missing-modality combinations, semantic conflict, noise editing, visual shortcuts, and language-shortcut diagnosis.",
    ),
    "C7": (
        "Efficiency, TTA, Calibration & Continual Learning",
        "efficiency-tta",
        "Test-time adaptation, calibration, compact deployment, efficiency, and continual-learning protocols.",
    ),
    "C8": (
        "MABSA, Sarcasm & Image-Text LLM-MSA",
        "mabsa-image-text",
        "Image-text aspect sentiment, multimodal sarcasm, and adjacent dimensional sentiment tasks; task metrics remain separate.",
    ),
    "C9": (
        "Evaluation Critique, Bias, Cross-Cultural & Benchmarks",
        "evaluation-benchmarks",
        "Hallucination probes, benchmark suites, knowledge conflict, low-resource bias, and evaluation-governance work.",
    ),
}


def read_json(relative: str) -> Any:
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def slug_category(category: str) -> str:
    return f"{category}-{CATEGORY_META[category][1]}.md"


def linkify_text(value: str) -> str:
    """Make raw URLs, arXiv IDs, and DOI labels directly clickable in tables."""
    protected: dict[str, str] = {}

    def stash(markup: str) -> str:
        key = f"\x00LINK{len(protected)}\x00"
        protected[key] = markup
        return key

    text = re.sub(
        r"\[[^\]]+\]\([^)]+\)",
        lambda match: stash(match.group(0)),
        value,
    )
    text = re.sub(
        r"`(https?://[^`\s]+)`",
        lambda match: stash(f"[{match.group(1)}]({match.group(1)})"),
        text,
    )
    text = re.sub(
        r"`arXiv:([0-9]{4}\.[0-9]{4,5}(?:v\d+)?)`",
        lambda match: stash(
            f"[arXiv:{match.group(1)}](https://arxiv.org/abs/{match.group(1)})"
        ),
        text,
    )
    text = re.sub(
        r"`DOI:\s*(10\.\d{4,9}/[^\s<·`]+)`",
        lambda match: stash(
            f"[DOI: {match.group(1)}](https://doi.org/{match.group(1)})"
        ),
        text,
    )

    def link_url(match: re.Match[str]) -> str:
        url = match.group(1)
        suffix = ""
        while url and url[-1] in ".,;:":
            suffix = url[-1] + suffix
            url = url[:-1]
        return stash(f"[{url}]({url})") + suffix

    text = re.sub(r"(?<![\w/])(https?://[^\s<]+)", link_url, text)
    text = re.sub(
        r"(?<![\w/])arXiv:([0-9]{4}\.[0-9]{4,5}(?:v\d+)?)",
        lambda match: f"[arXiv:{match.group(1)}](https://arxiv.org/abs/{match.group(1)})",
        text,
    )
    text = re.sub(
        r"(?<![\w/])DOI:\s*(10\.\d{4,9}/[^\s<·]+)",
        lambda match: f"[DOI: {match.group(1)}](https://doi.org/{match.group(1)})",
        text,
    )
    for key, original in protected.items():
        text = text.replace(key, original)
    return text


def cell(value: Any, fallback: str = "Not reported") -> str:
    raw = "" if value is None else str(value).strip()
    if not raw or raw.upper() in {"N/A", "NULL", "NONE", "—"}:
        raw = fallback
    raw = re.sub(r"(?i)(?<!\w)(null|none|n/a|—)(?!\w)", fallback, raw)
    return linkify_text(raw.replace("|", "\\|").replace("\n", " ").strip())


def safe_link_text(value: str) -> str:
    return value.replace("[", "\\[").replace("]", "\\]")


def related_link_label(url: str) -> str:
    """Return a compact, provenance-oriented label for a secondary link."""
    host = urlparse(url).netloc.casefold()
    if "arxiv.org" in host:
        return "arXiv"
    if "github.com" in host:
        return "Code"
    if "researchgate.net" in host:
        return "ResearchGate"
    if "ijcai.org" in host:
        return "Proceedings"
    if "doi.org" in host:
        return "DOI"
    return "Resource"


def paper_links(paper: dict[str, Any]) -> str:
    links = []
    if paper.get("arxiv_id"):
        links.append(f"[arXiv](https://arxiv.org/abs/{paper['arxiv_id']})")
    elif paper.get("paper_url"):
        label = "Project / Code" if paper.get("paper_url") == paper.get("code_url") else "Paper"
        links.append(f"[{label}]({paper['paper_url']})")
    if paper.get("code_url") and paper.get("code_url") != paper.get("paper_url"):
        links.append(f"[Code]({paper['code_url']})")
    tier = paper.get("verification_tier", "partial")
    if tier == "partial":
        links.append("[Partial]")
    elif tier == "stub":
        links.append("[Stub]")
    if any(token in paper.get("status", "").casefold() for token in ("review", "submission")):
        links.append("[Under Review]")
    return " · ".join(links) if links else "No direct public link verified"


def paper_table(papers: Iterable[dict[str, Any]]) -> str:
    lines = [
        "| Year | Paper & Links | Venue | Paradigm | Backbone | Key Takeaway / Caveat |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for paper in papers:
        contribution = cell(paper.get("one_line_contribution"))
        caveat = cell(paper.get("key_boundary_or_caveat"), "No caveat recorded.")
        takeaway = f"{contribution}<br><sub><strong>Caveat:</strong> {caveat}</sub>"
        title = safe_link_text(cell(paper.get("title")))
        paper_url = paper.get("paper_url") or (
            f"https://arxiv.org/abs/{paper['arxiv_id']}" if paper.get("arxiv_id") else None
        )
        title_cell = f"[{title}]({paper_url})" if paper_url else title
        lines.append(
            "| {year} | {paper_cell}<br>{links} | {venue} | {paradigm} | {backbone} | {takeaway} |".format(
                year=cell(paper.get("year")),
                paper_cell=title_cell,
                links=paper_links(paper),
                venue=cell(paper.get("venue")),
                paradigm=cell(paper.get("paradigm")),
                backbone=cell(paper.get("backbone_llm")),
                takeaway=takeaway,
            )
        )
    return "\n".join(lines)


def category_nav(papers: list[dict[str, Any]]) -> str:
    chunks = []
    for index in range(1, 10):
        category = f"C{index}"
        count = sum(1 for paper in papers if paper["category"] == category)
        title = CATEGORY_META[category][0].split(",")[0]
        chunks.append(f"[{category} · {title} ({count})](docs/by-category/{slug_category(category)})")
    return "\n\n".join([" · ".join(chunks[:5]), " · ".join(chunks[5:])])


def paper_lists(papers: list[dict[str, Any]]) -> str:
    sections = []
    for index in range(1, 10):
        category = f"C{index}"
        title, _, description = CATEGORY_META[category]
        category_papers = [paper for paper in papers if paper["category"] == category]
        opened = " open" if category in {f"C{i}" for i in range(2, 8)} else ""
        sections.append(
            f"<details{opened}>\n<summary><strong>{category} · {title} ({len(category_papers)})</strong></summary>\n\n"
            f"{description} [Open the full category page](docs/by-category/{slug_category(category)}).\n\n"
            f"{paper_table(category_papers)}\n\n</details>"
        )
    return "\n\n".join(sections)


def leaderboard_snapshot(leaderboards: dict[str, Any]) -> str:
    boards = {board["id"]: board for board in leaderboards["leaderboards"]}
    sections = []

    def metric_table(board: dict[str, Any], columns: list[tuple[str, str]]) -> str:
        lines = [
            "| Model | Year | " + " | ".join(label for _, label in columns) + " | Seeds | Source |",
            "| --- | ---: | " + " | ".join("---:" for _ in columns) + " | ---: | --- |",
        ]
        for row in board["rows"]:
            metrics = row["metrics"]
            values = " | ".join(cell(metrics.get(key)) for key, _ in columns)
            lines.append(
                f"| {cell(row['model'])} | {cell(row.get('year'))} | {values} | "
                f"{cell(row.get('seeds'))} | {cell(row.get('source'))} |"
            )
        return "\n".join(lines)

    cmu_columns = [
        ("acc2_has0", "Acc-2 Has-0"),
        ("acc2_non0", "Acc-2 Non-0"),
        ("f1_has0", "F1 Has-0"),
        ("f1_non0", "F1 Non-0"),
        ("acc5", "Acc-5"),
        ("acc7", "Acc-7"),
        ("mae", "MAE"),
        ("corr", "Corr"),
    ]
    for board_id, title in [
        ("cmu_mosi_unaligned", "CMU-MOSI Unaligned"),
        ("cmu_mosei_unaligned", "CMU-MOSEI Unaligned"),
    ]:
        board = boards[board_id]
        sections.append(
            f"### {title}\n\n"
            "**Protocol:** complete modality · unaligned · BERT-base-uncased / librosa / OpenFace · "
            "Has-0 and Non-0 displayed separately · seeds not stated in source table.\n\n"
            + metric_table(board, cmu_columns)
        )

    ds_columns = [
        ("acc2", "Acc-2"),
        ("f1", "F1"),
        ("acc5", "Acc-5"),
        ("mae", "MAE"),
        ("corr", "Corr"),
    ]
    ch_rows = [
        "| Dataset | Model | Acc-2 | F1 | Acc-5 | MAE | Corr | Seeds | Source |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |",
    ]
    for board_id, dataset in [
        ("ch_sims_protocol_unspecified", "CH-SIMS"),
        ("ch_simsv2_protocol_unspecified", "CH-SIMSv2"),
    ]:
        board = boards[board_id]
        for row in board["rows"]:
            m = row["metrics"]
            ch_rows.append(
                f"| {dataset} | {cell(row['model'])} | {cell(m.get('acc2'))} | {cell(m.get('f1'))} | "
                f"{cell(m.get('acc5'))} | {cell(m.get('mae'))} | {cell(m.get('corr'))} | "
                f"{cell(row.get('seeds'))} | {cell(row.get('source'))} |"
            )
    sections.append(
        "### CH-SIMS & CH-SIMSv2 — MGSI Table 2\n\n"
        "**Protocol warning:** `Aligned/Unaligned`, `Has-0/Non-0`, and seed count are **Not Stated** in the source excerpt. "
        "These rows remain isolated from fully specified CMU leaderboards.\n\n"
        + "\n".join(ch_rows)
    )

    jmasa = boards["twitter_mabsa_jmasa_f1"]
    rows = [
        "| Model | Year | T15 P | T15 R | T15 F1 | T17 P | T17 R | T17 F1 | Seeds | Source |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |",
    ]
    for row in jmasa["rows"]:
        m = row["metrics"]
        rows.append(
            f"| {cell(row['model'])} | {cell(row['year'])} | {cell(m.get('t15_p'))} | {cell(m.get('t15_r'))} | "
            f"{cell(m.get('t15_f1'))} | {cell(m.get('t17_p'))} | {cell(m.get('t17_r'))} | "
            f"{cell(m.get('t17_f1'))} | {cell(row.get('seeds'))} | {cell(row.get('source'))} |"
        )
    sections.append(
        "### Twitter-2015 / 2017 End-to-End MABSA\n\n"
        f"**{jmasa['protocol']['f1_protocol']}** for exact aspect span and sentiment matches. "
        "[ACER Tables 1 and 2](https://arxiv.org/pdf/2612.00684v1#page=6) cover 10 main results and 3 additional zero-shot models. "
        "[Appendix A.4](https://arxiv.org/pdf/2612.00684v1#page=11) defines the separate MASC evaluation with gold aspects.\n\n"
        + "\n".join(rows)
    )

    mr = boards["mr_bench_h_shortcut"]
    mr_rows = ["| Model | LS Accuracy | NS Accuracy | Text-added LS errors | Source |", "| --- | ---: | ---: | ---: | --- |"]
    for row in mr["rows"]:
        m = row["metrics"]
        mr_rows.append(
            f"| {cell(row['model'])} | {cell(m.get('ls_acc'))} | {cell(m.get('ns_acc'))} | "
            f"{cell(m.get('text_added_err_ls'))} | {cell(row['source'])} |"
        )
    sections.append("### MR-Bench-H Language-Shortcut Diagnosis\n\n" + "\n".join(mr_rows))

    missing_blocks = []
    for board in leaderboards.get("missing_modality_intramodal", []):
        missing_blocks.append(f"#### {board['dataset']} · Intra-modal missingness\n\n" + metric_table(board, cmu_columns))
    sections.append(
        "<details>\n"
        "<summary><strong>Missing-Modality / Intra-Modal Missingness Benchmarks (Isolated Protocol)</strong></summary>\n\n"
        "These rows come from SemMSA and test missingness **inside each modality**. They are intentionally stored separately "
        "from complete-modality leaderboards in `data/leaderboards.json`.\n\n"
        + "\n\n".join(missing_blocks)
        + "\n\n</details>"
    )

    extra_blocks = []
    for board_id in ["umc_complete_non0_weighted_f1", "ebmc_complete_reference_rows", "protocol_incomplete_single_metrics"]:
        board = boards[board_id]
        keys = list(board["rows"][0]["metrics"].keys())
        columns = [(key, key.replace("_", " ").title()) for key in keys]
        extra_blocks.append(
            f"#### {board['task']} · {board['dataset']}\n\n"
            f"Protocol: alignment **{board['protocol']['alignment']}**, Acc-2 **{board['protocol']['acc2_protocol']}**, "
            f"F1 **{board['protocol']['f1_protocol']}**.\n\n"
            + metric_table(board, columns)
        )
    sections.append(
        "<details>\n<summary><strong>Additional verified protocol-isolated rows</strong></summary>\n\n"
        + "\n\n".join(extra_blocks)
        + "\n\n</details>"
    )

    pending = leaderboards["pending_pass2"]
    pending_table = ["| Dataset | Split | Status |", "| --- | --- | --- |"]
    for item in pending:
        pending_table.append(f"| {cell(item['dataset'])} | {cell(item['split'])} | Pass 2 PDF-table audit pending |")
    sections.append(
        "> **Transparent Pass 2 queue — complete aligned CMU-MOSI / CMU-MOSEI tables.** "
        "No mixed Has-0/Non-0 row is admitted until alignment, metric protocol, feature stack, seeds, and source table are verified.\n\n"
        + "\n".join(pending_table)
        + "\n\n[Submit a fully tagged benchmark row](https://github.com/MMAC-Framework/Awesome-MLLM-MSA/issues/new?template=add-leaderboard.yml)."
    )
    return "\n\n".join(sections)


def venues_table(roadmap: dict[str, Any]) -> str:
    lines = [
        "| Venue | Status | Abstract | Full Paper | Notification / Venue | Source |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for venue in roadmap.get("venues_2027", []):
        lines.append(
            f"| {cell(venue.get('conference'))} | {cell(venue.get('status'))} | "
            f"{cell(venue.get('abstract_deadline'))} | {cell(venue.get('full_paper_deadline'))} | "
            f"{cell(venue.get('notification_venue'))} | {cell(venue.get('source_reliability'))} |"
        )
    return "\n".join(lines)


def surveys_table(surveys: list[dict[str, Any]]) -> str:
    lines = ["| Year / Venue | Survey or Anchor | Authors | Identifier / Link | Scope |", "| --- | --- | --- | --- | --- |"]
    for survey in surveys:
        title = safe_link_text(cell(survey.get("title")))
        url = survey.get("url") or ""
        link = f"[{title}]({url})" if url.startswith("http") else title
        related = survey.get("related_urls") or []
        if related:
            link += " · " + " · ".join(f"[{related_link_label(item)}]({item})" for item in related)
        lines.append(
            f"| {cell(survey.get('venue'))} | {link} | {cell(survey.get('authors'))} | "
            f"{cell(survey.get('identifier'))} | {cell(survey.get('scope'))} |"
        )
    return "\n".join(lines)


def reading_path_table(roadmap: dict[str, Any]) -> str:
    lines = ["| Step | Paper | Why it is in the path |", "| ---: | --- | --- |"]
    for item in roadmap["reading_path"]:
        title = safe_link_text(cell(item.get("title")))
        lines.append(f"| {item['step']} | {title}<br><sub>{cell(item.get('citation'))}</sub> | {cell(item.get('description'))} |")
    return "\n".join(lines)


def open_gaps(roadmap: dict[str, Any]) -> str:
    return "\n\n".join(
        f"{item['number']}. **{cell(item['title'])}** — {cell(item['description'])}"
        for item in roadmap["open_gaps"]
    )


def datasets_table(datasets: list[dict[str, Any]]) -> str:
    lines = [
        "| Dataset | Year / Venue | Language | Modalities | Verified Scale | Labels | Access | Caveat |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for dataset in datasets:
        name = safe_link_text(cell(dataset["name"]))
        if dataset["id"] == "semeval2026_dimabsa":
            name += " <sub>`TEXT-ONLY`</sub>"
        access = f"[Official]({dataset['download_url']})" if dataset.get("download_url") else "Official release not located"
        linfo = cell(dataset.get("language") or "Not stated")
        modalities = cell(", ".join(dataset.get("modalities", [])) or "Not stated")
        scale = cell(dataset.get("scale") or "Not stated")
        label_schema = cell(dataset.get("label_schema") or "Not stated")
        caveat = cell(dataset.get("caveats") or "No additional caveat recorded")
        lines.append(
            f"| {name} | {cell(dataset.get('conference') or 'Not stated')} | {linfo} | "
            f"{modalities} | {scale} | {label_schema} | {access} | {caveat} |"
        )
    return "\n".join(lines)


def ecosystem_table(ecosystem: list[dict[str, Any]]) -> str:
    lines = ["| Repository | Snapshot | Coverage | Type | Boundary / Gap |", "| --- | --- | --- | --- | --- |"]
    for item in ecosystem:
        lines.append(
            f"| [{safe_link_text(item['repository'])}]({item['url']})<br><sub>Snapshot: {cell(item.get('stars_snapshot'))}"
            f" · {cell(item.get('last_update'))}</sub> | {cell(item.get('classification'))} | "
            f"{cell(item.get('coverage'))} | {cell(item.get('gap'))} |"
        )
    return "\n".join(lines)


def render_slots(template: str, slots: dict[str, str]) -> str:
    for name, content in slots.items():
        pattern = re.compile(
            rf"<!-- BEGIN:{re.escape(name)} -->.*?<!-- END:{re.escape(name)} -->",
            flags=re.DOTALL,
        )
        if not pattern.search(template):
            raise ValueError(f"Template slot not found: {name}")
        template = pattern.sub(lambda _: content.rstrip(), template, count=1)
    return template


def generated_files() -> dict[Path, str]:
    papers = read_json("data/papers.json")
    leaderboards = read_json("data/leaderboards.json")
    surveys = read_json("data/surveys.json")
    datasets = read_json("data/datasets.json")
    ecosystem = read_json("data/ecosystem.json")
    roadmap = read_json("data/roadmap.json")
    template = (ROOT / "templates" / "README.tpl.md").read_text(encoding="utf-8")

    benchmark_rows = sum(len(board["rows"]) for board in leaderboards["leaderboards"])
    missingness_rows = sum(len(board["rows"]) for board in leaderboards.get("missing_modality_intramodal", []))
    with_code = sum(bool(paper.get("code_url")) for paper in papers)
    with_arxiv = sum(bool(paper.get("arxiv_id")) for paper in papers)
    full = sum(paper.get("verification_tier") == "full" for paper in papers)
    partial = sum(paper.get("verification_tier") == "partial" for paper in papers)
    stats = {
        "schemaVersion": 1,
        "label": "verified papers",
        "message": str(len(papers)),
        "color": "3730a3",
        "counts": {
            "papers": len(papers),
            "papers_with_code": with_code,
            "papers_with_arxiv": with_arxiv,
            "papers_full_verification": full,
            "papers_partial_verification": partial,
            "leaderboard_sections": len(leaderboards["leaderboards"]),
            "benchmark_rows": benchmark_rows,
            "missing_modality_sections": len(leaderboards.get("missing_modality_intramodal", [])),
            "missing_modality_rows": missingness_rows,
            "pending_pass2_slots": len(leaderboards["pending_pass2"]),
            "datasets": len(datasets),
            "surveys": len(surveys),
            "ecosystem_projects": len(ecosystem),
            "reading_path_papers": len(roadmap["reading_path"]),
            "open_gaps": len(roadmap["open_gaps"]),
            "venues_2027": len(roadmap.get("venues_2027", [])),
        },
        "last_updated": leaderboards["last_updated"],
    }
    stats_text = json.dumps(stats, ensure_ascii=False, indent=2) + "\n"

    endpoint = quote(f"https://raw.githubusercontent.com/{REPO}/main/data/stats.json", safe="")
    badges = "\n".join(
        [
            f"![Verified papers](https://img.shields.io/endpoint?url={endpoint})",
            f"![Code and project links](https://img.shields.io/badge/Code_or_project_links-{with_code}-0D9488)",
            f"![Benchmark rows](https://img.shields.io/badge/Benchmark_rows-{benchmark_rows}-D97706)",
            f"![Missing-modality rows](https://img.shields.io/badge/Missing--modality_rows-{missingness_rows}-0E7490)",
            f"![Datasets](https://img.shields.io/badge/Datasets-{len(datasets)}-3730A3)",
            f"![Last audited](https://img.shields.io/badge/Audited-{leaderboards['last_updated']}-475569)",
            "[![PRs welcome](https://img.shields.io/badge/PRs-welcome-0D9488)](CONTRIBUTING.md)",
            "[![License: CC BY 4.0 + MIT](https://img.shields.io/badge/License-CC_BY_4.0_%2B_MIT-3730A3)](LICENSE)",
        ]
    )
    slots = {
        "BADGES": badges,
        "PAPER_COUNT": str(len(papers)),
        "CATEGORY_NAV": category_nav(papers),
        "LEADERBOARD_SNAPSHOT": leaderboard_snapshot(leaderboards),
        "SURVEYS": surveys_table(surveys),
        "PAPER_LISTS": paper_lists(papers),
        "READING_PATH": reading_path_table(roadmap),
        "OPEN_GAPS": open_gaps(roadmap),
        "VENUES_2027": venues_table(roadmap),
        "DATASETS": datasets_table(datasets),
        "ECOSYSTEM": ecosystem_table(ecosystem),
    }
    readme = render_slots(template, slots)
    files: dict[Path, str] = {
        ROOT / "README.md": readme,
        ROOT / "data" / "stats.json": stats_text,
    }

    for index in range(1, 10):
        category = f"C{index}"
        title, _, description = CATEGORY_META[category]
        category_papers = [paper for paper in papers if paper["category"] == category]
        page = (
            "[← Back to the main directory](../../README.md)\n\n"
            f"# {category} · {title}\n\n"
            f"{description}\n\n"
            f"**Verified records:** {len(category_papers)}. Missing source details remain **not reported**; "
            "secondary-category cross-links are visible in [`data/papers.json`](../../data/papers.json).\n\n"
            + paper_table(category_papers)
            + "\n"
        )
        files[ROOT / "docs" / "by-category" / slug_category(category)] = page

    files[ROOT / "docs" / "reading-path.md"] = (
        "[← Back to the main directory](../README.md)\n\n"
        "# Aplus 云组会 Reading Path\n\n"
        "A 16-paper progression from MSA foundations through LLM/MLLM adaptation, reasoning, and robustness. "
        "Session facilitators should pair each paper with its primary PDF and the protocol checklist in "
        "[evaluation-protocols.md](evaluation-protocols.md).\n\n"
        + reading_path_table(roadmap)
        + "\n\n## Open Problems for 2027\n\n"
        + open_gaps(roadmap)
        + "\n"
    )
    return files


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="exit non-zero if generated files are stale")
    args = parser.parse_args()
    files = generated_files()
    stale = []
    for path, content in files.items():
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            stale.append(path)
    if args.check:
        if stale:
            print("RENDER CHECK FAILED. Stale files:", file=sys.stderr)
            for path in stale:
                print(f"- {path.relative_to(ROOT)}", file=sys.stderr)
            return 1
        print(f"RENDER CHECK PASSED: {len(files)} generated files are current.")
        return 0
    for path in stale:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(files[path], encoding="utf-8")
        print(f"WROTE {path.relative_to(ROOT)}")
    print(f"Rendered {len(files)} files; {len(stale)} changed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
