#!/usr/bin/env python3
"""Build a server-rendered static research site from the audited JSON data."""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
from pathlib import Path
from typing import Any
from urllib.parse import quote, urlparse
from xml.sax.saxutils import escape

import markdown
from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web"
OUT = ROOT / "_site"
SITE_ORIGIN = os.environ.get("SITE_ORIGIN", "https://mmac-framework.github.io").rstrip("/")
BASE_PATH = os.environ.get("SITE_BASE_PATH", "/Awesome-MLLM-MSA").rstrip("/")
SITE_URL = SITE_ORIGIN + BASE_PATH
REPOSITORY = "https://github.com/MMAC-Framework/Awesome-MLLM-MSA"

CATEGORY_META: dict[str, dict[str, str]] = {
    "C1": {"title": "Classic Pre-LLM Bridge Baselines", "short": "Classic bridge baselines", "slug": "classic-bridge", "description": "Tensor fusion, cross-modal attention, self-supervised unimodal auxiliaries, and Chinese video-audio-text baselines.", "long": "C1 establishes the evaluation vocabulary inherited by later LLM work: aligned and unaligned inputs, Has-0 and Non-0 binary labels, tensor versus attention fusion, and text-feature choices such as GloVe versus BERT. These records are retained as comparison baselines, not presented as current MLLM methods.", "color": "#ef6a5b"},
    "C2": {"title": "Prompting, In-Context Learning, Zero-Shot & Few-Shot", "short": "Prompting and few-shot MSA", "slug": "prompting-few-shot", "description": "LLM/MLLM prompting and few-shot methods that use language priors without a full end-to-end multimodal finetune.", "long": "C2 studies how much sentiment performance can be obtained from prompts, demonstrations, and frozen language-model priors before introducing dedicated multimodal adapters. Data efficiency and prompt sensitivity are the central comparison axes.", "color": "#d9893d"},
    "C3": {"title": "Frozen-LLM Adapters, Plugins & PEFT/LoRA", "short": "Frozen-LLM adapters and PEFT", "slug": "frozen-llm-adapters", "description": "Frozen backbones, lightweight adapters, pseudo-tokens, prototype prompts, and parameter-efficient multimodal integration.", "long": "C3 is the practical middle ground between prompting and full MLLM finetuning. The category covers modality adapters, latent summaries, prototype mechanisms, and parameter-efficient training strategies while preserving the language backbone.", "color": "#2a9d8f"},
    "C4": {"title": "End-to-End Fine-Tuned MLLMs & Omni-Modal Models", "short": "End-to-end and omni-modal MLLMs", "slug": "end-to-end-mllm", "description": "Native multimodal models finetuned for sentiment or emotion, including audio-video-text and omni-modal systems.", "long": "C4 contains models that train the multimodal stack end to end rather than attaching a frozen LLM to pre-extracted features. It includes audio-video-text systems, native omni-modal models, and emotion-specific instruction-tuned architectures.", "color": "#247ba0"},
    "C5": {"title": "Reasoning, CoT, Distillation, Explanation & RL", "short": "Reasoning and reinforcement learning", "slug": "reasoning-rl", "description": "Structured reasoning, chain-of-thought distillation, explanation evaluation, and reinforcement-learning methods.", "long": "C5 tracks the shift from direct sentiment classification to explicit reasoning, rationales, process supervision, and reinforcement learning. Evaluation must distinguish final-label accuracy from the faithfulness and usefulness of the reasoning trace.", "color": "#7c6acf"},
    "C6": {"title": "Robustness, Missing Modality, Noise & Shortcut", "short": "Robustness and missing modality", "slug": "robustness-shortcuts", "description": "Missing-modality combinations, semantic conflict, noise editing, visual shortcuts, and language-shortcut diagnosis.", "long": "C6 records work on incomplete inputs, modality conflicts, shortcut learning, and noisy evaluation. Missing-modality benchmarks are kept separate from complete-modality leaderboards because the aggregate metric and missing-rate protocol change what is being measured.", "color": "#b85c86"},
    "C7": {"title": "Efficiency, TTA, Calibration & Continual Learning", "short": "Efficiency, TTA and calibration", "slug": "efficiency-tta", "description": "Test-time adaptation, calibration, compact deployment, efficiency, and continual-learning protocols.", "long": "C7 covers adaptation to distribution shift, confidence calibration, parameter efficiency, and continual learning. Cross-paper comparisons require an explicit shift protocol and, where possible, average accuracy plus forgetting or backward-transfer measures.", "color": "#6e8b3d"},
    "C8": {"title": "MABSA, Sarcasm & Image-Text LLM-MSA", "short": "MABSA and image-text MSA", "slug": "mabsa-image-text", "description": "Image-text aspect sentiment, multimodal sarcasm, and adjacent dimensional sentiment tasks; task metrics remain separate.", "long": "C8 distinguishes multimodal aspect-based sentiment analysis from video-audio-text MSA. MABSA systems are usually evaluated with precision, recall, and F1 over aspect sentiment, while dimensional sentiment tasks use valence-arousal regression or classification.", "color": "#a4642a"},
    "C9": {"title": "Evaluation Critique, Bias, Cross-Cultural & Benchmarks", "short": "Evaluation and benchmark critique", "slug": "evaluation-benchmarks", "description": "Hallucination probes, benchmark suites, knowledge conflict, low-resource bias, and evaluation-governance work.", "long": "C9 collects the work that interrogates evaluation itself: language shortcuts, emotion hallucination, benchmark contamination, knowledge conflict, cultural coverage, and whether reported capabilities survive controlled probes.", "color": "#5e6f7d"},
}

METRIC_LABELS = {
    "dataset": "Dataset", "protocol": "Protocol", "acc2": "Acc-2", "acc2_has0": "Acc-2 Has-0",
    "acc2_non0": "Acc-2 Non-0", "acc2_raw": "Acc-2 raw", "acc3": "Acc-3", "acc5": "Acc-5",
    "acc7": "Acc-7", "f1": "F1", "f1_has0": "F1 Has-0", "f1_non0": "F1 Non-0",
    "f1_raw": "F1 raw", "f1_weighted": "Weighted-F1", "mae": "MAE", "corr": "Corr",
    "ls_acc": "LS Acc", "ns_acc": "NS Acc", "text_added_err_ls": "Text-added LS errors",
    "t15_p": "T15 P", "t15_r": "T15 R", "t15_f1": "T15 F1", "t17_p": "T17 P",
    "t17_r": "T17 R", "t17_f1": "T17 F1",
}
METRIC_ORDER = ["dataset", "protocol", "t15_p", "t15_r", "t15_f1", "t17_p", "t17_r", "t17_f1", "ls_acc", "ns_acc", "text_added_err_ls", "acc2_has0", "acc2_non0", "acc2_raw", "acc2", "f1_has0", "f1_non0", "f1_raw", "f1_weighted", "f1", "acc3", "acc5", "acc7", "mae", "corr"]

FAQS = [
    {"question": "What counts as multimodal sentiment analysis here?", "answer": "The index primarily covers video-audio-text sentiment analysis and image-text MABSA, while marking adjacent emotion-recognition work explicitly. Text-only dimensional sentiment is included only when it provides useful protocol or evaluation context."},
    {"question": "How are LLM and MLLM MSA methods different from classic MSA?", "answer": "Classic systems combine pre-extracted acoustic, visual, and text features. LLM-era work adds frozen language backbones, adapters, prompting, end-to-end multimodal training, or explicit reasoning. The evaluation protocol still determines whether results are comparable."},
    {"question": "What is the difference between Has-0 and Non-0 Acc-2?", "answer": "Has-0 usually treats zero as a class boundary and separates negative from non-negative labels. Non-0 excludes neutral zero-valued examples when evaluating negative versus positive sentiment. They are different test sets and must be labeled separately."},
    {"question": "Where are the CMU-MOSI and CMU-MOSEI leaderboards?", "answer": "They are available as separate unaligned, protocol-specified tables. Each row keeps the source table, feature stack, metric protocol, and seed information where reported. The dedicated guide explains the comparison rules."},
    {"question": "Why are missing-modality results kept in a separate section?", "answer": "Missing-modality papers use controlled missing rates, different modality subsets, and sometimes best-checkpoint selection. Their aggregate scores answer a different question from complete-modality benchmark results."},
]

LEADERBOARD_FAQS = [
    {"question": "Which CMU-MOSI or CMU-MOSEI leaderboard should I use?", "answer": "Use the table whose alignment, Acc-2 boundary, feature stack, and source table match the result you are comparing. A score from an unaligned Has-0 evaluation is not interchangeable with an aligned Non-0 score."},
    {"question": "Can I compare Has-0 and Non-0 Acc-2 values directly?", "answer": "No. Has-0 and Non-0 evaluate different label boundaries and test subsets, so their Acc-2 and F1 values should be reported in separate columns and compared only within the same protocol."},
    {"question": "Why are missing-modality results isolated from complete-modality tables?", "answer": "Missing-modality experiments change the input distribution and often aggregate several missing rates, modality subsets, seeds, or checkpoint-selection rules. Keeping them separate prevents those scores from being presented as complete-modality rankings."},
    {"question": "Does a higher leaderboard score always mean a better method?", "answer": "No. First check that the dataset split, alignment setting, label boundary, feature extractor, metric aggregation, and training budget are comparable. The source-table column records the published comparison context."},
    {"question": "What is JMASA and which benchmarks should I use?", "answer": "JMASA means Joint Multimodal Aspect-Sentiment Analysis: aspect terms and their sentiment polarities are evaluated together on an image-text pair. Twitter-2015 and Twitter-2017 are the standard comparison benchmarks; do not substitute an MASC-only score or a video MSA score."},
    {"question": "Where do the benchmark rows come from?", "answer": "Rows are transcribed from the linked source tables and retain a source link, reported seeds, and protocol notes. Corrections with a primary-source citation can be submitted through the repository issue forms."},
]

DATASET_FAQS = [
    {"question": "Which datasets are most used for multimodal sentiment analysis?", "answer": "CMU-MOSI, CMU-MOSEI, CH-SIMS, and CH-SIMSv2 are central video-audio-text benchmarks. Twitter-2015 and Twitter-2017 are common image-text MABSA benchmarks, while MELD and IEMOCAP cover adjacent emotion-recognition tasks."},
    {"question": "What is the difference between CMU-MOSI and CMU-MOSEI?", "answer": "CMU-MOSI is a smaller English video benchmark focused on opinion sentiment. CMU-MOSEI is substantially larger and covers more speakers, topics, and videos, but comparisons still require the same aligned or unaligned and Has-0 or Non-0 protocol."},
    {"question": "Are CH-SIMS and CH-SIMSv2 the same benchmark?", "answer": "No. CH-SIMS is the original Chinese video-audio-text sentiment dataset; CH-SIMSv2 is a later expanded benchmark. Their paper tables and evaluation settings must be checked rather than treated as interchangeable."},
    {"question": "Why are text-only or emotion datasets listed as adjacent evaluation?", "answer": "They provide useful baselines or related affective tasks, but they do not necessarily measure the same construct or use the same modality inputs as multimodal sentiment analysis. The directory labels them separately to avoid task drift."},
    {"question": "Do the dataset links point to official sources?", "answer": "The directory prioritizes maintained project pages and original distribution channels. If a stable official link is unavailable, the record says so instead of substituting an unverifiable mirror."},
]

PROTOCOL_FAQS = [
    {"question": "What is the difference between aligned and unaligned CMU-MOSI or CMU-MOSEI evaluation?", "answer": "Aligned evaluation uses time-synchronized multimodal sequences, while unaligned evaluation preserves modality-specific temporal structure. Feature extraction and fusion differ, so their scores belong in separate leaderboards."},
    {"question": "What are Has-0 and Non-0 Acc-2?", "answer": "Has-0 includes neutral zero-valued examples in the binary decision boundary; Non-0 excludes them when evaluating negative versus positive classification. They are different test populations and must never share one ranking without labels."},
    {"question": "What information is needed before comparing two MSA results?", "answer": "At minimum, record the dataset split, aligned or unaligned setting, Has-0 or Non-0 protocol, feature extractors, fusion or adapter design, metric aggregation, and reported seed count."},
    {"question": "Why are seed counts and source tables shown with benchmark results?", "answer": "Seed counts reveal how stable a reported score may be, while the source table identifies the exact published comparison and any preprocessing assumptions. Both are necessary to reproduce or audit a result."},
    {"question": "How should missing-modality metrics be compared?", "answer": "Compare methods only when missing rate, affected modality, remaining inputs, metric definition, seed set, and checkpoint-selection rule match. Aggregate missingness scores answer a different question from complete-modality accuracy."},
]


GUIDE_FAQS = {
    "/guides/cmu-mosi-mosei-benchmarks/": [
        {"question": "Where is the aligned CMU-MOSI or CMU-MOSEI leaderboard?", "answer": "A complete aligned table is not published here until alignment, the Has-0 or Non-0 boundary, input features, seed aggregation, and source table all pass audit. The current complete-modality rows are unaligned and remain separate from the Pass 2 aligned-table tracker."},
        {"question": "Can an aligned score and an unaligned score be ranked together?", "answer": "No. Aligned and unaligned inputs preserve different temporal structure and usually use different preprocessing and fusion assumptions. Compare only rows from the same alignment and metric protocol."},
        {"question": "Can Has-0 and Non-0 Acc-2 values be compared directly?", "answer": "No. In the MMSA regression evaluator, Has-0 keeps neutral labels and treats zero as non-negative. Non-0 removes zero reference labels and requires a score above zero for a positive prediction."},
    ],
    "/guides/missing-modality/": [
        {"question": "Why are missing-modality scores separate from complete-modality leaderboards?", "answer": "Missing-modality experiments change the available inputs and often aggregate across missing rates, modality subsets, seeds, or checkpoint-selection rules. Those scores answer a different question from complete-input benchmark accuracy."},
        {"question": "What must match before two missing-modality results are compared?", "answer": "The affected modality, missing rate, remaining inputs, missingness pattern, metric definition, seed set, and checkpoint-selection rule must match. Intra-modal corruption and whole-modality removal are also different protocols."},
        {"question": "Is best-checkpoint selection at a missing rate a fair final score?", "answer": "It is a documented experimental protocol, not automatically a deployment estimate. Report the checkpoint-selection rule and keep it consistent across methods; otherwise the comparison is not protocol-matched."},
    ],
    "/guides/ch-sims-benchmarks/": [
        {"question": "How many labeled clips are in CH-SIMSv2?", "answer": "The authors report 4,402 in the text. Table 1 lists 2,722 training, 647 validation and 1,034 test clips, which sum to 4,403. Report your release and observed split sizes."},
        {"question": "Are CH-SIMS and CH-SIMSv2 the same benchmark?", "answer": "No. CH-SIMS is the original Chinese video-audio-text dataset; CH-SIMSv2 is a larger later benchmark with additional labeled and unlabeled video material. Scores must keep the dataset and split explicit."},
        {"question": "Does MGSI Table 2 state Has-0 or Non-0 Acc-2?", "answer": "No. The audited Table 2 does not state whether Acc-2 uses a Has-0 or Non-0 boundary, nor does it fully specify F1 aggregation and seed handling. The rows are therefore labelled as not stated and isolated."},
        {"question": "Why does the CH-SIMS guide show 12 rows per table?", "answer": "The two isolated leaderboards each contain the 12 MGSI Table 2 rows for their corresponding dataset. They are transcribed from the same source table but are never merged into one cross-dataset ranking."},
    ],
    "/guides/mabsa/": [
        {"question": "What does JMASA mean?", "answer": "JMASA means Joint Multimodal Aspect-Sentiment Analysis: the model extracts image-text aspect terms and predicts each aspect's sentiment polarity in one evaluation pipeline."},
        {"question": "Which datasets are standard for JMASA?", "answer": "Twitter-2015 and Twitter-2017 are the common image-text JMASA benchmarks. Their reported precision, recall, and F1 are separate from video-audio-text CMU-MOSI or CMU-MOSEI metrics."},
        {"question": "Can a MASC-only result be compared with an end-to-end JMASA result?", "answer": "No. ACER evaluates MASC on supplied gold aspect spans using accuracy and Macro-F1. Its end-to-end JMABSA evaluation uses Micro-F1 and requires a match on both the aspect span and sentiment."},
    ],
    "/guides/llm-mllm-msa/": [
        {"question": "What changed when LLMs entered multimodal sentiment analysis?", "answer": "The main shift is from pre-extracted feature fusion to frozen language backbones, adapters, prompting, end-to-end multimodal training, and explicit reasoning. Evaluation still depends on the dataset, task, alignment, metric boundary, and input stack."},
        {"question": "Does a newer MLLM automatically beat a classic fusion baseline?", "answer": "No. A comparison is valid only when dataset splits, feature or raw-input regime, alignment, metric protocol, training budget, and aggregation are comparable. Protocol drift can dominate apparent model differences."},
        {"question": "How should reasoning papers be evaluated?", "answer": "Separate answer accuracy from explanation quality and hallucination checks. A persuasive rationale does not establish a better sentiment prediction, and generated explanations require their own evidence standard."},
    ],
}

GUIDE_DEFINITIONS = [
    {"path": "/guides/cmu-mosi-mosei-benchmarks/", "source": "cmu-mosi-mosei-benchmarks.md", "title": "CMU-MOSI and CMU-MOSEI benchmarks: Has-0 vs Non-0 Acc-2 and F1", "h1": "How to compare CMU-MOSI and CMU-MOSEI scores", "description": "Read Has-0 and Non-0 Acc-2 and F1 with a worked example from HCG-MoE. Check alignment, feature extractors and seeds before comparing results.", "eyebrow": "Benchmark guide · CMU-MOSI / CMU-MOSEI"},
    {"path": "/guides/missing-modality/", "source": "missing-modality.md", "title": "Missing-modality multimodal sentiment analysis: benchmarks and caveats", "h1": "Missing-modality multimodal sentiment analysis", "description": "Understand complete-modality versus intra-modal missingness, missing-rate protocols, best-checkpoint selection, and why these results require separate tables.", "eyebrow": "Robustness guide · missing modality"},
    {"path": "/guides/ch-sims-benchmarks/", "source": "ch-sims-benchmarks.md", "title": "CH-SIMS and CH-SIMSv2 benchmarks: MGSI Table 2", "h1": "CH-SIMS and CH-SIMSv2 benchmarks: how to read MGSI Table 2", "description": "Compare CH-SIMS and CH-SIMSv2 results while keeping dataset scale, alignment, Has-0 or Non-0 boundaries, F1 aggregation, and seed counts explicit.", "eyebrow": "Benchmark guide · CH-SIMS / CH-SIMSv2"},
    {"path": "/guides/mabsa/", "source": "mabsa.md", "title": "Twitter-2015 and Twitter-2017 MABSA benchmarks: JMASA vs MASC", "h1": "JMASA and MABSA benchmarks: Twitter-2015 and Twitter-2017", "description": "Compare end-to-end JMASA Micro-F1 and gold-aspect MASC Macro-F1 on Twitter-2015 and Twitter-2017 using ACER’s scoring rules and source tables.", "eyebrow": "Task guide · JMASA / MABSA"},
    {"path": "/guides/llm-mllm-msa/", "source": "llm-mllm-msa.md", "title": "LLM and MLLM multimodal sentiment analysis: a research map", "h1": "How LLMs changed multimodal sentiment analysis", "description": "A concise map from classic fusion baselines to frozen-LLM adapters, end-to-end MLLMs, reasoning, robustness, adaptation, and benchmark critique.", "eyebrow": "Research map · 2022–2026+"},
]


def read_json(relative: str) -> Any:
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def base_url(path: str) -> str:
    if not path.startswith("/"):
        path = "/" + path
    if path == "/":
        return BASE_PATH + "/"
    return BASE_PATH + path


def asset_url(filename: str) -> str:
    return BASE_PATH + "/assets/" + filename.lstrip("/")


def canonical(path: str) -> str:
    return SITE_ORIGIN + base_url(path)


def truncate_description(value: str, limit: int = 158) -> str:
    clean = re.sub(r"\s+", " ", value).strip().replace("`", "")
    if len(clean) <= limit:
        return clean
    shortened = clean[: limit - 1].rsplit(" ", 1)[0]
    return shortened + "…"


PLACEHOLDER_VALUES = {"N/A", "NULL", "NONE", "—"}


def display(value: Any, fallback: str = "Not reported") -> str:
    raw = "" if value is None else str(value).strip()
    if not raw or raw.upper() in PLACEHOLDER_VALUES:
        return fallback
    return re.sub(r"(?i)(?<!\w)(null|none|n/a|—)(?!\w)", fallback, raw)


def format_metric(value: Any) -> str:
    if value is None or value == "":
        return "Not reported"
    if isinstance(value, float):
        return f"{value:.4g}"
    return display(value)


def related_source_label(source: str) -> str:
    host = (urlparse(source).hostname or "").casefold()
    if host == "arxiv.org":
        return "arXiv"
    if host == "github.com":
        return "Companion repository"
    if host == "ijcai.org":
        return "Conference proceedings"
    if host == "doi.org":
        return "Publisher DOI"
    return "Additional source"


def short_source(source: str) -> str:
    host = urlparse(source).netloc.casefold()
    if "arxiv.org" in host: return "arXiv"
    if "doi.org" in host: return "DOI"
    if "aclanthology.org" in host: return "ACL Anthology"
    if "github.com" in host: return "GitHub"
    return host or "Source"


def source_link(source: str) -> str:
    source = display(source)
    match = re.fullmatch(r"arXiv:(\d{4}\.\d{4,5}(?:v\d+)?)(?: Table \d+)?", source)
    if match:
        arxiv_id = match.group(1)
        if arxiv_id == "2612.00684v1" and source.endswith((" Table 1", " Table 2")):
            return f'<a href="https://arxiv.org/pdf/{arxiv_id}#page=6">{html.escape(source)}</a>'
        return f'<a href="https://arxiv.org/abs/{html.escape(arxiv_id)}">{html.escape(source)}</a>'
    ieee = re.fullmatch(r"IEEE TAFFC \d{4} Early Access (\d+)", source)
    if ieee:
        return f'<a href="https://ieeexplore.ieee.org/document/{ieee.group(1)}/">{html.escape(source)}</a>'
    if source.startswith(("http://", "https://")):
        return f'<a href="{html.escape(source)}">{html.escape(short_source(source))}</a>'
    if re.fullmatch(r"10\.\d{4,9}/[^\s]+", source):
        return f'<a href="https://doi.org/{html.escape(source)}">DOI</a>'
    return html.escape(source)


def leaderboard_table(board: dict[str, Any]) -> str:
    metrics = {key for row in board["rows"] for key in row.get("metrics", {}) if key in METRIC_LABELS}
    metric_keys = [key for key in METRIC_ORDER if key in metrics]
    show_year = any(row.get("year") for row in board["rows"])
    numeric = {key for key in metric_keys if key not in {"dataset", "protocol"}}
    metric_heads = "".join(
        f'<th class="num">{html.escape(METRIC_LABELS[key])}</th>' if key in numeric else f"<th>{html.escape(METRIC_LABELS[key])}</th>"
        for key in metric_keys
    )
    year_head = '<th class="num">Year</th>' if show_year else ""
    rows = []
    for row in board["rows"]:
        cells = [f"<td>{html.escape(display(row.get('model')))}</td>"]
        if show_year:
            cells.append(f'<td class="num">{html.escape(format_metric(row.get("year")))}</td>')
        for key in metric_keys:
            value = row.get("metrics", {}).get(key)
            rendered = html.escape(format_metric(value))
            cells.append(f'<td class="num mono">{rendered}</td>' if key in numeric else f"<td>{rendered}</td>")
        cells.append(f'<td class="num">{html.escape(format_metric(row.get("seeds")))}</td>')
        cells.append(f'<td class="source-cell">{source_link(row.get("source", ""))}</td>')
        rows.append("<tr>" + "".join(cells) + "</tr>")
    return (
        f'<table><caption class="visually-hidden">{html.escape(board["dataset"])}: {html.escape(board["task"])}</caption>'
        f'<thead><tr><th>Model</th>{year_head}{metric_heads}<th class="num">Seeds</th><th>Source</th></tr></thead>'
        f'<tbody>{"".join(rows)}</tbody></table>'
    )


def prepare_paper(paper: dict[str, Any]) -> dict[str, Any]:
    item = dict(paper)
    item["category_label"] = f"{paper['category']} · {CATEGORY_META[paper['category']]['short']}"
    item["category_url"] = base_url(f"/categories/{CATEGORY_META[paper['category']]['slug']}/")
    item["url"] = base_url(f"/papers/{paper['id']}/")
    item["paper_url"] = paper.get("paper_url") or (f"https://arxiv.org/abs/{paper['arxiv_id']}" if paper.get("arxiv_id") else None)
    item["datasets_text"] = ", ".join(paper.get("datasets") or []) or "Not specified in audited record"
    identifier = []
    if paper.get("arxiv_id"): identifier.append(f"arXiv:{paper['arxiv_id']}")
    if paper.get("doi"): identifier.append(f"DOI:{paper['doi']}")
    item["identifier"] = " · ".join(identifier)
    item.setdefault("doi", None)
    item.setdefault("arxiv_id", None)
    if item.get("code_url"):
        parsed = urlparse(item["code_url"])
        item["resource_name"] = parsed.path.strip("/") if parsed.hostname == "github.com" else parsed.netloc + parsed.path.rstrip("/")
        item["resource_kind"] = {
            "thuiar/mmsa": "Shared frameworks",
            "zeroqiaoba/mertools": "Shared frameworks",
            "zeroqiaoba/affectgpt": "Shared frameworks",
            "donghao51/awesome-multimodal-adaptation": "Reading lists",
        }.get(item["resource_name"].lower(), "GitHub repositories" if parsed.hostname == "github.com" else "Project and evaluation sites")
        item["resource_label"] = {
            "Shared frameworks": "Shared framework",
            "Reading lists": "Reading list",
            "GitHub repositories": "GitHub repository",
            "Project and evaluation sites": "Project page",
        }[item["resource_kind"]]
    item["search_url"] = base_url("/search/") + "?q=" + quote(paper["title"])
    return item


def prepare_category(code: str, papers: list[dict[str, Any]]) -> dict[str, Any]:
    meta = CATEGORY_META[code]
    return {"code": code, **meta, "url": base_url(f"/categories/{meta['slug']}/"), "count": len(papers), "papers": papers}


def rewrite_html_links(rendered: str) -> str:
    def replace(match: re.Match[str]) -> str:
        href = html.unescape(match.group(1))
        if href.startswith(("#", "mailto:", "tel:", "http://", "https://")): return match.group(0)
        if href.startswith(BASE_PATH + "/") or href == BASE_PATH: return match.group(0)
        if href.startswith("/"): return match.group(0).replace(href, base_url(href), 1)
        filename, separator, anchor = href.partition("#")
        suffix = separator + anchor if separator else ""
        route_map = {"README.md": "/", "../README.md": "/", "../../README.md": "/", "evaluation-protocols.md": "/protocols/", "docs/evaluation-protocols.md": "/protocols/", "reading-path.md": "/reading/", "docs/reading-path.md": "/reading/", "ecosystem-audit.md": "/ecosystem/", "docs/ecosystem-audit.md": "/ecosystem/", "pass2-wanted.md": "/pass2-wanted/", "docs/pass2-wanted.md": "/pass2-wanted/", "CONTRIBUTING.md": "/contribute/"}
        if filename in route_map: return f'href="{base_url(route_map[filename])}{suffix}"'
        if filename in {"data/papers.json", "../../data/papers.json"}: return f'href="{REPOSITORY}/blob/main/data/papers.json"'
        if filename.startswith(("bibtex/", "docs/", "data/")): return f'href="{REPOSITORY}/blob/main/{filename}"'
        return match.group(0)
    return re.sub(r'href="([^"]+)"', replace, rendered)


def markdown_body(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    text = re.sub(
        r"`(?:null|N/A)`",
        "`not reported`",
        text,
        flags=re.IGNORECASE,
    )
    rendered = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "toc"]).convert(text)
    rendered = re.sub(r"<h1[^>]*>.*?</h1>", "", rendered, count=1, flags=re.DOTALL | re.IGNORECASE)
    return rewrite_html_links(rendered)


def breadcrumb_items(path: str, label: str) -> list[dict[str, str | None]]:
    if path == "/": return []
    if path == "/zh/": return [{"label": "首页", "href": base_url("/")}, {"label": "中文指南", "href": None}]
    crumbs: list[dict[str, str | None]] = [{"label": "Home", "href": base_url("/")}]
    if path.startswith("/papers/") and path != "/papers/": crumbs.append({"label": "Papers", "href": base_url("/papers/")})
    elif path.startswith("/categories/"): crumbs.append({"label": "Categories", "href": base_url("/papers/") + "#categories"})
    elif path.startswith("/guides/"): crumbs.append({"label": "Guides", "href": base_url("/papers/") + "#guides"})
    crumbs.append({"label": label, "href": None})
    return crumbs


def json_ld_graph(path: str, title: str, description: str, page_schema: dict[str, Any] | None = None, faqs: list[dict[str, str]] | None = None) -> str:
    graph: list[dict[str, Any]] = [
        {"@type": "Organization", "@id": SITE_URL + "/#organization", "name": "Awesome-MLLM-MSA", "url": REPOSITORY, "logo": {"@type": "ImageObject", "url": SITE_URL + "/assets/logo.svg"}, "parentOrganization": {"@type": "Organization", "name": "MMAC-Framework", "url": "https://github.com/MMAC-Framework"}},
        {"@type": "WebSite", "@id": SITE_URL + "/#website", "url": SITE_URL + "/", "name": "Awesome-MLLM-MSA", "description": "Multimodal sentiment analysis papers, datasets and benchmarks by evaluation protocol.", "inLanguage": ["en", "zh-Hans"], "maintainer": {"@type": "Organization", "name": "Aplus 云组会", "url": "https://github.com/Aplus-Nexus"}, "publisher": {"@id": SITE_URL + "/#organization"}, "potentialAction": {"@type": "SearchAction", "target": SITE_URL + "/search/?q={search_term_string}", "query-input": "required name=search_term_string"}},
    ]
    if page_schema:
        graph.append(page_schema)
    crumbs = breadcrumb_items(path, title)
    if crumbs:
        graph.append({"@type": "BreadcrumbList", "@id": canonical(path) + "#breadcrumb", "itemListElement": [{"@type": "ListItem", "position": index, "name": item["label"], **({"item": SITE_ORIGIN + item["href"]} if item.get("href") else {})} for index, item in enumerate(crumbs, start=1)]})
    if faqs:
        graph.append({"@type": "FAQPage", "@id": canonical(path) + "#faq", "mainEntity": [{"@type": "Question", "name": item["question"], "acceptedAnswer": {"@type": "Answer", "text": item["answer"]}} for item in faqs]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2).replace("</", "<\\/")


def build() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    (OUT / "assets").mkdir()
    root_static = WEB / "root"
    if root_static.is_dir():
        for source in root_static.iterdir():
            if source.is_file():
                shutil.copy2(source, OUT / source.name)
    for source in (WEB / "static").iterdir():
        if source.is_file():
            shutil.copy2(source, OUT / "assets" / source.name)
    for name in ("taxonomy.webp", "workflow.webp", "banner-light.webp", "banner-dark.webp", "social-preview.png", "og-card.webp"):
        shutil.copy2(ROOT / "assets" / name, OUT / "assets" / name)
    (OUT / "assets" / "site.webmanifest").write_text(json.dumps({
        "name": "Awesome-MLLM-MSA", "short_name": "MLLM-MSA",
        "description": "A protocol-audited field guide to multimodal sentiment analysis.",
        "start_url": base_url("/"), "display": "standalone", "background_color": "#f5f1e8", "theme_color": "#102a43",
        "icons": [{"src": asset_url("favicon.svg"), "sizes": "any", "type": "image/svg+xml", "purpose": "any"}],
    }, indent=2) + "\n", encoding="utf-8")

    papers = [prepare_paper(p) for p in read_json("data/papers.json")]
    papers_by_category: dict[str, list[dict[str, Any]]] = {code: [] for code in CATEGORY_META}
    for paper in papers:
        papers_by_category[paper["category"]].append(paper)
    categories = [prepare_category(code, papers_by_category[code]) for code in CATEGORY_META]
    for category in categories:
        for paper in category["papers"]:
            paper["category_info"] = category

    leaderboards_data = read_json("data/leaderboards.json")
    boards = []
    for board in leaderboards_data["leaderboards"]:
        item = dict(board)
        item["row_count"] = len(board["rows"])
        item["table_html"] = leaderboard_table(board)
        boards.append(item)
    missing_boards = []
    semmsa_note = leaderboards_data.get("leaderboard_notes", {}).get("semmsa_intramodal_protocol", {})
    semmsa_note_text = ""
    if semmsa_note:
        semmsa_note_text = (
            f"Missing rate: {semmsa_note.get('missing_rate', 'not reported')}; "
            f"seeds: {semmsa_note.get('seeds', 'not reported')}; "
            f"checkpoint selection: {semmsa_note.get('checkpoint_selection', 'not reported')}."
        )
    for board in leaderboards_data.get("missing_modality_intramodal", []):
        item = dict(board)
        item["row_count"] = len(board["rows"])
        item["table_html"] = leaderboard_table(board)
        item["protocol_note"] = semmsa_note_text
        missing_boards.append(item)

    prepared_datasets = []
    for dataset in read_json("data/datasets.json"):
        item = dict(dataset)
        item["modalities_text"] = ", ".join(dataset.get("modalities") or []) or "Not stated"
        prepared_datasets.append(item)
    dataset_groups = [
        {"label": "Core multimodal", "title": "Video, audio, and image-text sentiment datasets", "datasets": [d for d in prepared_datasets if d.get("is_multimodal")]},
        {"label": "Adjacent evaluation", "title": "Text-only and adjacent emotion datasets", "datasets": [d for d in prepared_datasets if not d.get("is_multimodal")]},
    ]
    surveys = []
    for survey in read_json("data/surveys.json"):
        item = dict(survey)
        item["related_links"] = [
            {"url": source_url, "label": related_source_label(source_url)}
            for source_url in item.get("related_urls") or []
        ]
        surveys.append(item)
    counts = read_json("data/stats.json")["counts"]

    env = Environment(undefined=StrictUndefined, loader=FileSystemLoader(WEB / "templates"), autoescape=select_autoescape(["html", "xml"]), trim_blocks=True, lstrip_blocks=True)
    env.globals.update(url=base_url, asset_url=asset_url, site_url=SITE_URL, site_repository=REPOSITORY, display=display, format_metric=format_metric, last_updated=leaderboards_data["last_updated"])
    env.filters.update(display=display, format_metric=format_metric)
    pages_for_sitemap: list[dict[str, Any]] = []

    def render_page(template_name: str, path: str, title: str, description: str, *, active_nav: str = "", breadcrumbs: list[dict[str, Any]] | None = None, schema: dict[str, Any] | None = None, faqs: list[dict[str, str]] | None = None, include_search: bool = False, og_type: str = "website", extra: dict[str, Any] | None = None, output: str | None = None) -> None:
        desc = truncate_description(description)
        full_title = title if path == "/" else f"{title} | Awesome-MLLM-MSA"
        context = {"title": full_title, "social_title": title, "description": desc, "canonical": canonical(path), "active_nav": active_nav, "breadcrumbs": breadcrumbs if breadcrumbs is not None else breadcrumb_items(path, title), "schema_json": json_ld_graph(path, title, desc, schema, faqs), "faqs": faqs, "include_search": include_search, "og_type": og_type, "body_class": ""}
        context.update(extra or {})
        rendered = env.get_template(template_name).render(**context)
        destination = OUT / (output or (path.strip("/") + "/index.html" if path.strip("/") else "index.html"))
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(rendered, encoding="utf-8")
        if path != "/404.html":
            pages_for_sitemap.append({"path": path, "priority": extra.get("priority", "0.7") if extra else "0.7"})

    def collection_schema(name: str, path: str, items: list[dict[str, Any]]) -> dict[str, Any]:
        # Item URLs already include the Pages project path, just like the rendered links.
        elements = [
            {"@type": "ListItem", "position": position, "url": SITE_ORIGIN + item["url"], "name": item["title"]}
            for position, item in enumerate(items, start=1)
        ]
        return {
            "@type": "CollectionPage", "@id": canonical(path), "name": name, "url": canonical(path),
            "isPartOf": {"@id": SITE_URL + "/#website"},
            "mainEntity": {"@type": "ItemList", "numberOfItems": len(elements), "itemListElement": elements},
        }

    paper_items = [paper for category in categories for paper in category["papers"]]
    board_items = [
        {"title": f"{board['dataset']} · {board['task']}", "url": base_url("/leaderboards/#" + board["id"])}
        for board in boards + missing_boards
    ]
    dataset_items = [
        {"title": dataset["name"], "url": base_url("/datasets/#dataset-" + dataset["id"])}
        for group in dataset_groups for dataset in group["datasets"]
    ]

    resources: dict[str, dict[str, Any]] = {}
    for paper in papers:
        if paper.get("code_url"):
            resource = resources.setdefault(paper["code_url"], {
                "url": paper["code_url"], "name": paper["resource_name"],
                "kind": paper["resource_kind"], "papers": [],
            })
            resource["papers"].append(paper)
    ordered = sorted(resources.values(), key=lambda r: (r["kind"], r["name"].casefold()))
    linked_papers = [p for resource in ordered for p in resource["papers"]]
    render_page("code.html", "/code/", "Multimodal sentiment analysis papers with code and projects",
        f"Browse {len(linked_papers)} papers linked to {len(ordered)} resources including MMSA, Self-MM, HCG-MoE and SemMSA. Find GitHub repositories, shared frameworks and evaluation sites.",
        active_nav="papers", schema=collection_schema("Papers with code and project links", "/code/", linked_papers),
        extra={"papers": linked_papers, "resources": ordered, "priority": "0.9"})

    downloads = [
        ("papers", "Papers", "data/papers.json", f"{len(papers)} records with authors, publication details, source URLs and evaluation caveats."),
        ("leaderboards", "Benchmark results", "data/leaderboards.json", f"{counts['benchmark_rows']} main rows and {counts['missing_modality_rows']} separate intra-modal missingness rows, with protocols and sources."),
        ("datasets", "Dataset catalog", "data/datasets.json", f"{len(prepared_datasets)} descriptions with modalities, scale, label definitions and access information."),
        ("references", "Selected references", "bibtex/references.bib", "BibTeX entries for a subset of the indexed papers. Check the paper record for the publication version."),
    ]
    files = []
    distributions = []
    (OUT / "data").mkdir()
    for key, name, source, summary in downloads:
        filename = Path(source).name
        path = "/data/" + filename
        shutil.copyfile(ROOT / source, OUT / "data" / filename)
        files.append({"id": key, "name": name, "description": summary, "filename": filename, "path": path})
        distributions.append({"@type": "DataDownload", "name": name, "contentUrl": canonical(path),
                              "encodingFormat": "application/json" if filename.endswith(".json") else "application/x-bibtex"})
    download_title = "Multimodal sentiment analysis research data"
    summary = "Download multimodal sentiment analysis paper metadata, benchmark results, dataset descriptions and BibTeX. Missing-modality results are stored separately."
    render_page("downloads.html", "/downloads/", download_title, summary, schema={
        "@type": "Dataset", "@id": canonical("/downloads/") + "#data", "url": canonical("/downloads/"),
        "name": download_title, "description": summary, "creator": {"@id": SITE_URL + "/#organization"},
        "license": "https://creativecommons.org/licenses/by/4.0/", "distribution": distributions,
        "isBasedOn": REPOSITORY + "/tree/main/data", "publisher": {"@id": SITE_URL + "/#organization"},
    }, extra={"files": files})

    zh_title = "多模态情感分析论文、代码与数据集"
    zh_desc = "从 CMU-MOSI、CMU-MOSEI、CH-SIMS 和图文情感分析榜单出发，查找多模态大模型论文、代码与原始评测表，理解 Has-0、Non-0 和缺失模态评测。"
    zh_body = markdown_body(WEB / "content" / "zh.md")
    render_page("markdown.html", "/zh/", zh_title, zh_desc, schema={
        "@type": "Article", "@id": canonical("/zh/"), "headline": zh_title, "url": canonical("/zh/"),
        "description": zh_desc, "inLanguage": "zh-Hans", "author": {"@id": SITE_URL + "/#organization"},
        "citation": re.findall(r'href="(https://(?:arxiv.org|aclanthology.org|doi.org)/[^"]+)"', zh_body),
    }, extra={"eyebrow": "Awesome-MLLM-MSA · 中文指南", "h1": zh_title, "lang": "zh-Hans",
              "body_html": zh_body, "description": zh_desc, "priority": "0.9"})

    recent_papers = sorted(papers, key=lambda p: (p.get("year") or 0, p.get("verified_date") or ""), reverse=True)[:6]
    featured_ids = {"cmu_mosi_unaligned", "cmu_mosei_unaligned", "twitter_mabsa_jmasa_f1", "mr_bench_h_shortcut"}
    featured_boards = [b for b in boards if b["id"] in featured_ids]
    home_schema = {"@type": "CollectionPage", "@id": canonical("/"), "name": "Awesome-MLLM-MSA", "url": canonical("/"), "isPartOf": {"@id": SITE_URL + "/#website"}, "about": ["Multimodal sentiment analysis", "Multimodal large language models", "Evaluation protocols", "Benchmark provenance"]}
    render_page("home.html", "/", "Multimodal Sentiment Analysis Papers & Benchmarks | Awesome-MLLM-MSA",
        "Find multimodal sentiment analysis papers, code and datasets for LLMs and MLLMs. Compare CMU-MOSI, CMU-MOSEI, CH-SIMS and MABSA scores by protocol.",
        schema=home_schema, faqs=FAQS, extra={"counts": counts, "categories": categories, "featured_boards": featured_boards, "recent_papers": recent_papers, "faqs": FAQS, "priority": "1.0"})

    render_page("papers.html", "/papers/", "Multimodal sentiment analysis papers",
        f"Browse {len(papers)} verified LLM and MLLM multimodal sentiment analysis papers with exact titles, complete author lists, venues, datasets, primary links, and caveats.",
        active_nav="papers", schema=collection_schema("Multimodal sentiment analysis papers", "/papers/", paper_items),
        extra={"papers": papers, "categories": categories, "priority": "0.95"})

    for category in categories:
        path = f"/categories/{category['slug']}/"
        render_page("category.html", path, f"{category['title']} papers",
            f"{category['description']} Browse {category['count']} verified multimodal sentiment analysis papers in {category['code']}.",
            active_nav="papers", schema=collection_schema(category["title"], path, category["papers"]),
            extra={"category": category, "priority": "0.8"})

    for paper in papers:
        path = f"/papers/{paper['id']}/"
        paper["related"] = [p for p in papers_by_category[paper["category"]] if p["id"] != paper["id"]][:3]
        description = f"{paper['venue']} ({paper['year']}). {paper['one_line_contribution']}"
        paper_schema = {
            "@type": "ScholarlyArticle", "@id": canonical(path) + "#paper", "headline": paper["title"],
            "name": paper["title"], "author": [{"@type": "Person", "name": name.strip()}
                for name in paper["authors"].split(",") if name.strip()],
            "url": paper["paper_url"], "mainEntityOfPage": canonical(path),
            "description": paper["one_line_contribution"],
        }
        if paper.get("doi"):
            paper_schema["sameAs"] = "https://doi.org/" + paper["doi"]
        if paper["identifier"]:
            paper_schema["identifier"] = paper["identifier"].split(" · ")
        if paper["status"].lower() in {"published", "findings"}:
            paper_schema["datePublished"] = str(paper["year"])
        render_page("paper.html", path, paper["title"], description, active_nav="papers", schema=paper_schema, og_type="article", extra={"paper": paper, "priority": "0.72"})

    render_page("leaderboards.html", "/leaderboards/", "Multimodal sentiment analysis leaderboards for CMU-MOSI, MOSEI, CH-SIMS and JMASA",
        "Protocol-separated CMU-MOSI, CMU-MOSEI, CH-SIMS, Twitter-2015/2017 JMASA, and missing-modality results with explicit alignment, metrics, seeds, and source tables.",
        active_nav="leaderboards", schema=collection_schema("Multimodal sentiment analysis leaderboards", "/leaderboards/", board_items), faqs=LEADERBOARD_FAQS,
        extra={"boards": boards, "missing_boards": missing_boards, "priority": "0.9"})

    render_page("datasets.html", "/datasets/", "Multimodal sentiment analysis datasets",
        f"Browse {len(prepared_datasets)} multimodal sentiment analysis and adjacent emotion datasets with modality coverage, scale, licensing caveats, and official access links.",
        active_nav="datasets", schema=collection_schema("Multimodal sentiment analysis datasets", "/datasets/", dataset_items), faqs=DATASET_FAQS,
        extra={"datasets": prepared_datasets, "dataset_groups": dataset_groups, "priority": "0.86"})

    survey_schema = {"@type": "CollectionPage", "@id": canonical("/surveys/"), "name": "Multimodal sentiment analysis surveys", "url": canonical("/surveys/"), "about": ["Multimodal sentiment analysis surveys", "LLM surveys", "Multimodal emotion recognition surveys"]}
    render_page("surveys.html", "/surveys/", "Multimodal sentiment analysis surveys and anchor papers",
        "Ten verified surveys and anchor papers covering multimodal sentiment analysis, LLM-era adaptation, emotion recognition and reasoning, and evaluation critique.",
        active_nav="papers", schema=survey_schema, extra={"surveys": surveys, "priority": "0.8"})


    md_pages = [
        ("/protocols/", "Evaluation Protocols & Failure Modes", "protocols", ROOT / "docs/evaluation-protocols.md", "Benchmark guide", "Evaluation protocols and common failure modes for multimodal sentiment analysis", "Use this checklist to avoid mixing aligned and unaligned settings, Has-0 and Non-0 Acc-2, feature stacks, aggregation rules, and task metrics."),
        ("/reading/", "Aplus 云组会 Reading Path", "reading", ROOT / "docs/reading-path.md", "Reading group", "A 16-paper reading path through MSA foundations and current MLLMs", "A 16-paper progression from classic multimodal fusion to LLM adapters, MLLM reasoning, robustness, adaptation, and benchmark critique."),
        ("/ecosystem/", "Multimodal sentiment analysis ecosystem audit", "papers", ROOT / "docs/ecosystem-audit.md", "Ecosystem audit", "Paper lists, training frameworks, and multimodal sentiment toolkits", "An audit of paper collections, training frameworks, feature extractors, challenge toolkits, and data pipelines with naming collisions resolved."),
        ("/contribute/", "Contributing to Awesome-MLLM-MSA", "about", ROOT / "CONTRIBUTING.md", "Contribute", "Submit a paper, benchmark row, or evidence-backed correction", "The provenance-first contribution guide for paper metadata, benchmark rows, corrections, and the automated issue-to-pull-request workflow."),
        ("/pass2-wanted/", "Open evidence gaps and wanted benchmark rows", "about", ROOT / "docs/pass2-wanted.md", "Open gaps", "The exact benchmark and dataset evidence gaps open for contribution", "A focused list of missing multimodal sentiment analysis benchmark rows, aligned CMU tables, dataset metadata, and TTA or continual-learning results."),
    ]
    for path, h1, nav, source, eyebrow, title, description in md_pages:
        body_html = markdown_body(source)
        schema_page = {"@type": "TechArticle", "@id": canonical(path), "headline": h1, "name": title, "url": canonical(path), "articleSection": eyebrow, "author": {"@id": SITE_URL + "/#organization"}}
        render_page("markdown.html", path, title, description, active_nav=nav, schema=schema_page, faqs=PROTOCOL_FAQS if path == "/protocols/" else None,
            extra={"eyebrow": eyebrow, "h1": h1, "description": description, "body_html": body_html, "priority": "0.82"})

    for guide in GUIDE_DEFINITIONS:
        body_html = markdown_body(WEB / "content" / guide["source"])
        schema_page = {"@type": "Article", "@id": canonical(guide["path"]), "headline": guide["h1"], "name": guide["title"], "url": canonical(guide["path"]), "description": guide["description"], "author": {"@id": SITE_URL + "/#organization"}}
        citations = list(dict.fromkeys(re.findall(r'href="(https://[^"]+)"', body_html)))
        if citations:
            schema_page["citation"] = [html.unescape(link) for link in citations]
        guide_faqs = GUIDE_FAQS.get(guide["path"])
        render_page("markdown.html", guide["path"], guide["title"], guide["description"], active_nav="papers", schema=schema_page, faqs=guide_faqs,
            extra={"eyebrow": guide["eyebrow"], "h1": guide["h1"], "description": guide["description"], "body_html": body_html, "faqs": guide_faqs, "priority": "0.85"})

    search_schema = {"@type": "WebPage", "@id": canonical("/search/"), "name": "Search multimodal sentiment analysis papers", "url": canonical("/search/"), "description": "Search verified multimodal sentiment analysis papers by title, author, venue, dataset, category, or research topic."}
    render_page("search.html", "/search/", "Search multimodal sentiment analysis papers",
        f"Search {len(papers)} verified multimodal sentiment analysis papers by title, author, venue, dataset, category, and research topic.",
        active_nav="papers", schema=search_schema, include_search=True,
        extra={"count": len(papers), "categories": categories, "years": sorted({p["year"] for p in papers}, reverse=True), "priority": "0.55"})

    author_schema = {"@type": "AboutPage", "@id": canonical("/about/"), "name": "About Awesome-MLLM-MSA", "url": canonical("/about/"), "mainEntity": {"@type": "Organization", "name": "Aplus 云组会", "url": "https://github.com/Aplus-Nexus", "description": "Project initiator, Contributor #1, primary submitter, and maintainer of the Aplus 云组会 reading group and MMAC-Framework community.", "memberOf": {"@type": "Organization", "name": "MMAC-Framework", "url": "https://github.com/MMAC-Framework"}}}
    render_page("about.html", "/about/", "About Awesome-MLLM-MSA and Aplus 云组会",
        "Learn who maintains Awesome-MLLM-MSA, the editorial provenance rules, how to use the directory, and how to submit evidence-backed corrections.",
        active_nav="about", schema=author_schema, extra={"priority": "0.72"})

    render_page("404.html", "/404.html", "Page not found",
        "The requested page is not in the Awesome-MLLM-MSA index. Use the paper search or return to the main directory.",
        breadcrumbs=[{"label": "Home", "href": base_url("/")}, {"label": "Page not found", "href": None}],
        schema={"@type": "WebPage", "@id": canonical("/404.html"), "name": "Page not found"},
        extra={"priority": "0.1"}, output="404.html")

    search_index = [{"id": p["id"], "title": p["title"], "authors": p["authors"], "year": p["year"], "venue": p["venue"], "category": p["category"], "url": p["url"], "summary": truncate_description(p["one_line_contribution"], 150), "keywords": " ".join(filter(None, [p["category_label"], p["paradigm"], p["backbone_llm"], ", ".join(p.get("datasets") or []), p["key_boundary_or_caveat"]]))} for p in papers]
    (OUT / "assets" / "search-index.json").write_text(json.dumps(search_index, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")

    sitemap_urls = []
    seen_paths = set()
    for item in pages_for_sitemap:
        if item["path"] in seen_paths:
            continue
        seen_paths.add(item["path"])
        sitemap_urls.append(f"<url><loc>{escape(canonical(item['path']))}</loc><priority>{item['priority']}</priority></url>")
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(sitemap_urls) + "</urlset>\n"
    sitemap_url = f"{SITE_URL}/sitemap.xml"
    (OUT / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    sitemap_index = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f"<sitemap><loc>{escape(sitemap_url)}</loc></sitemap>"
        "</sitemapindex>\n"
    )
    (OUT / "sitemap-index.xml").write_text(sitemap_index, encoding="utf-8")
    (OUT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nUser-agent: Googlebot\nAllow: /\n\nSitemap: {sitemap_url}\nSitemap: {SITE_URL}/sitemap-index.xml\n",
        encoding="utf-8",
    )
    guide_links = "\n".join(f"- [{guide['title']}]({canonical(guide['path'])})" for guide in GUIDE_DEFINITIONS)
    (OUT / "llms.txt").write_text(
        "# Awesome-MLLM-MSA\n\n> A protocol-audited, machine-readable research directory for LLM and MLLM multimodal sentiment analysis.\n\n"
        f"Canonical site: {SITE_URL}/\nPapers: {SITE_URL}/papers/\nLeaderboards: {SITE_URL}/leaderboards/\nDatasets: {SITE_URL}/datasets/\nProtocols: {SITE_URL}/protocols/\nSource data: {REPOSITORY}/tree/main/data\n\n"
        f"- [Code and projects]({SITE_URL}/code/)\n- [中文指南]({SITE_URL}/zh/)\n"
        f"- [Data and attribution]({SITE_URL}/downloads/)\n"
        + "".join(f"- [{file['name']}]({canonical(file['path'])})\n" for file in files)
        + f"\n## Evaluation and research guides\n\n{guide_links}\n",
        encoding="utf-8")

    feed_entries = []
    for paper in sorted(papers, key=lambda p: p["verified_date"], reverse=True)[:20]:
        feed_entries.append(
            f"<entry><title>{escape(paper['title'])}</title><id>{escape(canonical('/papers/' + paper['id'] + '/'))}</id>"
            f"<link href=\"{escape(canonical('/papers/' + paper['id'] + '/'))}\"/><updated>{paper['verified_date']}T00:00:00Z</updated>"
            f"<summary>{escape(paper['one_line_contribution'])}</summary><author><name>{escape(paper['authors'])}</name></author></entry>"
        )
    feed = ('<?xml version="1.0" encoding="UTF-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom"><title>Awesome-MLLM-MSA paper updates</title>'
            f'<link href="{escape(SITE_URL + "/feed.xml")}" rel="self"/><link href="{escape(SITE_URL + "/")}"/>'
            f'<id>{escape(SITE_URL + "/")}</id><updated>{max(p["verified_date"] for p in papers)}T00:00:00Z</updated><author><name>Aplus 云组会 and MMAC-Framework</name></author>'
            + "".join(feed_entries) + "</feed>\n")
    (OUT / "feed.xml").write_text(feed, encoding="utf-8")


def main() -> int:
    global OUT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    OUT = args.out if args.out.is_absolute() else ROOT / args.out
    build()
    html_files = list(OUT.rglob("*.html"))
    print(f"BUILT {len(html_files)} HTML pages in {OUT.relative_to(ROOT)}")
    print(f"Canonical base: {SITE_URL}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
