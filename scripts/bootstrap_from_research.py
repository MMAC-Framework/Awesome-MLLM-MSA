#!/usr/bin/env python3
"""Materialize the verified research packet into repository data files.

The script intentionally copies values from ``research.md`` and leaves missing
values as JSON null. It does not infer authors, venues, URLs, or metrics.
Existing outputs are preserved unless ``--force`` is supplied.
"""

from __future__ import annotations

import argparse
import json
import re
import unicodedata
from pathlib import Path
from typing import Any, Iterable

import render_readme

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "research.md"
VERIFIED_DATE = "2026-12-20"
# ACER v1, Table 6, split order is train/dev/test.
TWITTER_SCALES = {
    "twitter_2015": "3,502 posts (2,101 / 727 / 674) · 5,338 aspects (3,179 / 1,122 / 1,037)",
    "twitter_2017": "2,910 posts (1,746 / 577 / 587) · 5,972 aspects (3,562 / 1,176 / 1,234)",
}
TWITTER_PROTOCOL_NOTE = "ACER 附录 A.4 中，端到端 JMABSA 按方面跨度和情感极性计算 Micro-F1。MASC 使用给定的方面跨度，报告准确率和 Macro-F1。"
EXCLUDED_PAPER_IDS = {"tie2026", "msmsasm"}
EXCLUDED_DATASET_IDS = {"msmsa_sm_dataset"}
EXCLUDED_ECOSYSTEM_IDS = {"ttrikn-msmsa-sm"}


def clean_cell(value: str) -> str:
    value = value.strip().replace("\\|", "|")
    if value.startswith("`") and value.endswith("`"):
        value = value[1:-1]
    return value.strip()


def nullable(value: str) -> str | None:
    value = clean_cell(value)
    return None if value in {"", "null", "`null`", "N/A", "—"} else value


def markdown_table(section: str) -> list[dict[str, str]]:
    lines = [line.strip() for line in section.splitlines() if line.strip().startswith("|")]
    if len(lines) < 3:
        return []
    headers = [clean_cell(cell) for cell in lines[0].strip("|").split("|")]
    data: list[dict[str, str]] = []
    for line in lines[1:]:
        cells = [clean_cell(cell) for cell in line.strip("|").split("|")]
        if all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
            continue
        cells.extend([""] * (len(headers) - len(cells)))
        data.append(dict(zip(headers, cells, strict=False)))
    return data


def section(text: str, start: str, end: str) -> str:
    start_at = text.index(start)
    end_at = text.index(end, start_at + len(start))
    return text[start_at:end_at]


def slug(value: str) -> str:
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    value = re.sub(r"[^a-zA-Z0-9._-]+", "-", value).strip(".-_").lower()
    return value or "record"


def normalize_title(value: str) -> str:
    return re.sub(r"\W+", " ", value.casefold().replace("&", " and ")).strip()


def write_json(path: Path, value: Any, force: bool) -> None:
    if path.exists() and not force:
        print(f"SKIP {path.relative_to(ROOT)} (already exists)")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"WROTE {path.relative_to(ROOT)}")


def write_text(path: Path, value: str, force: bool) -> None:
    if path.exists() and not force:
        print(f"SKIP {path.relative_to(ROOT)} (already exists)")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value.rstrip() + "\n", encoding="utf-8")
    print(f"WROTE {path.relative_to(ROOT)}")


def fenced_blocks(text: str) -> list[tuple[str, str]]:
    return re.findall(r"```(\w+)?\n(.*?)```", text, flags=re.DOTALL)


def verification_tier(paper: dict[str, Any]) -> str:
    if paper.get("title") and paper.get("authors") and paper.get("year") and paper.get("venue"):
        return "full"
    if paper.get("title") and (paper.get("arxiv_id") or paper.get("paper_url")):
        return "partial"
    return "stub"


def load_json_blocks(text: str) -> tuple[list[dict[str, Any]], dict[str, Any], list[dict[str, Any]]]:
    paper_blocks: list[dict[str, Any]] = []
    leaderboard_source: dict[str, Any] = {}
    dataset_blocks: list[dict[str, Any]] = []
    for language, body in fenced_blocks(text):
        if language != "json":
            continue
        value = json.loads(body)
        if isinstance(value, list) and value and all("category" in item for item in value):
            paper_blocks.extend(value)
        elif isinstance(value, dict) and "twitter_mabsa_jmasa_f1" in value:
            leaderboard_source = value
        elif isinstance(value, list) and value and all("is_multimodal" in item for item in value):
            dataset_blocks.extend(value)
    if len(paper_blocks) != 74:
        raise ValueError(f"Expected 74 paper records, found {len(paper_blocks)}")
    if not leaderboard_source:
        raise ValueError("Leaderboard JSON block not found")
    return paper_blocks, leaderboard_source, dataset_blocks


def enrich_papers(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    enriched = []
    for record in records:
        record = dict(record)
        record.setdefault("metadata_source", "research_packet")
        record.setdefault("verified_date", VERIFIED_DATE)
        record["verification_tier"] = verification_tier(record)
        record.setdefault("aplus_session", None)
        enriched.append(record)
    return sorted(enriched, key=lambda item: (item["category"], item.get("year") or 9999, item["title"].casefold()))


def load_pass2_blocks(text: str) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], str, str, str]:
    json_blocks: list[Any] = []
    bibtex = ""
    for language, body in fenced_blocks(text):
        if language == "json":
            json_blocks.append(json.loads(body))
        elif language == "bibtex":
            bibtex = body.strip()
    leaderboard_patch = next(block for block in json_blocks if isinstance(block, dict) and "cmu_mosi_unaligned" in block)
    paper_patch = next(
        block
        for block in json_blocks
        if isinstance(block, list) and block and all("patch_type" in item for item in block) and any("category" in item for item in block)
    )
    dataset_patch = next(
        block
        for block in json_blocks
        if isinstance(block, list) and block and all("patch_type" in item and "category" not in item for item in block)
    )
    start = text.index("### 4.1")
    end = text.index("### 4.2", start)
    protocol_notes = text[start:end]
    venue_section = text[end:text.index("## BibTeX Patch", end)]
    return leaderboard_patch, paper_patch, dataset_patch, bibtex, protocol_notes, venue_section


LIVE_PAPER_OVERRIDES: dict[str, dict[str, Any]] = {
    "acer2026": {
        "title": "Alignment Is Not Usefulness: Aspect-Centered Evidence Reasoning for Multimodal Aspect-Based Sentiment Analysis",
        "authors": "Yitong Zhu, Hao Zheng, Yiwen Chen, Man Luo, David Whitney",
        "paper_url": "https://arxiv.org/abs/2612.00684",
        "backbone_llm": "RoBERTa-base text encoder with GPT-5.5 as an offline evidence teacher",
        "non_text_encoders": "Frozen CLIP ViT-B/32 image encoder",
        "one_line_contribution": "ACER learns to select evidence for each aspect. It reports 74.6 micro-F1 on Twitter-2015 and 75.4 on Twitter-2017 for end-to-end aspect and sentiment prediction.",
        "key_boundary_or_caveat": "Table 1 reports ACER over three seeds. Table 2 uses direct zero-shot prompting for the general-purpose models. MASC supplies gold aspects and uses a separate scoring protocol.",
        "metadata_source": "arXiv:2612.00684v1, Tables 1 and 2, Appendices A.4 and D.1",
        "verified_date": "2026-12-27",
    },
    "hcgmoe2026": {
        "title": "HCG-MoE: A Harsanyi Coalition Game Framework for Multimodal Sentiment Analysis",
        "authors": "Zhe Li, Wei Liu, Yongyi Wan, Hao Yan, Yanpeng Sun, Wei Tang",
        "venue": "AAAI 2027",
        "status": "Accepted",
        "code_url": "https://github.com/lz0513/HCG-MoE",
    },
    "semmsa2026": {
        "authors": "Wenhao Li, Zhibin Wu, Chong Xiao, Qiangchang Wang",
        "venue": "NeurIPS 2026",
        "status": "Accepted",
        "code_url": "https://github.com/peacelwh/SemMSA",
        "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS"],
        "protocol_notes": "Intra-modal missing rate 0.0 to 0.9 (step 0.1); seeds 1111, 1112, 1113; best checkpoint per metric selected at missing rate 0.5.",
    },
    "nanoemox2026": {
        "title": "Nano-EmoX: Unifying Multimodal Emotional Intelligence from Perception to Empathy",
        "authors": "Jiahao Huang, Fengyan Lin, Xuechao Yang, Chen Feng, Kexin Zhu, Xu Yang, Zhide Chen",
        "venue": "CVPR 2026",
        "status": "Accepted",
    },
    "oneemo2026": {
        "authors": "Jiahao Huang, Zheng Lian, Jingyi Zhang, Zhide Chen, Xiaojiang Peng, Shaonan Wang",
    },
    "affectagent2026": {
        "authors": "Zeheng Wang, Zitong Yu, Yijie Zhu, Bo Zhao, Haochen Liang, Taorui Wang, Wei Xia, Jiayu Zhang, Zhishu Liu, Hui Ma, Fei Ma, Qi Tian",
        "venue": "ACM MM 2026",
        "status": "Published",
        "code_url": "https://github.com/Wz1h1NG1/AffectAgent",
    },
    "mvfa2026": {
        "code_url": None,
        "key_boundary_or_caveat": "Authors list and exact backbone LLM name omitted in the retrieved HTML excerpt. The previously listed GitHub URL returned 404 during the Dec 21, 2026 link audit, so no code link is asserted.",
    },
    "unimse2022": {
        "venue": "EMNLP 2022",
        "status": "Published",
        "paper_url": "https://doi.org/10.18653/v1/2022.emnlp-main.534",
        "doi": "10.18653/v1/2022.emnlp-main.534",
        "key_boundary_or_caveat": "Crossref and ACL Anthology confirm the exact title, full author list, and EMNLP 2022 publication. Dataset and backbone fields still require direct paper reading.",
        "metadata_source": "ACL Anthology + Crossref DOI metadata",
        "verified_date": "2026-12-24",
    },
    "wang2023tetfn": {
        "title": "TETFN: A text enhanced transformer fusion network for multimodal sentiment analysis",
        "key_boundary_or_caveat": "Code URL points to the shared thuiar/MMSA integration rather than a dedicated project repository.",
        "metadata_source": "Crossref DOI metadata; exact-title match",
        "verified_date": "2026-12-24",
    },
}

PAPER_LINK_REGISTRY = json.loads(
    (ROOT / "data" / "verified_paper_links.json").read_text(encoding="utf-8")
)
PAPER_METADATA_REGISTRY = json.loads(
    (ROOT / "data" / "verified_paper_metadata.json").read_text(encoding="utf-8")
)


def apply_paper_patches(base: list[dict[str, Any]], patch: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], dict[str, int]]:
    by_id = {paper["id"]: paper for paper in base}
    updated = 0
    added = 0
    skipped = 0
    for entry in patch:
        entry = dict(entry)
        patch_type = entry.pop("patch_type")
        patch_id = entry.pop("id")
        if patch_id == "mabsa_legacy_bridges":
            skipped += 1
            continue
        if patch_type == "update_existing":
            if patch_id not in by_id:
                raise ValueError(f"Pass 2 update ID not found: {patch_id}")
            by_id[patch_id].update(entry)
            updated += 1
        elif patch_type == "new":
            if patch_id in by_id:
                by_id[patch_id].update(entry)
                updated += 1
            else:
                entry = {"id": patch_id, **entry}
                required_defaults = {
                    "secondary_categories": [],
                    "authors": None,
                    "year": None,
                    "venue": None,
                    "status": "N/A",
                    "paper_url": None,
                    "arxiv_id": None,
                    "code_url": None,
                    "backbone_llm": None,
                    "non_text_encoders": None,
                    "datasets": [],
                    "alignment": "N/A",
                }
                for key, value in required_defaults.items():
                    entry.setdefault(key, value)
                entry.update({"metadata_source": "research_pass2", "verified_date": VERIFIED_DATE, "aplus_session": None})
                by_id[patch_id] = entry
                added += 1
        else:
            raise ValueError(f"Unknown patch type: {patch_type}")
    for patch_id, fields in LIVE_PAPER_OVERRIDES.items():
        if patch_id in by_id:
            by_id[patch_id].update(fields)
        else:
            raise ValueError(f"Live override target not found: {patch_id}")
    for patch_id, fields in PAPER_LINK_REGISTRY["entries"].items():
        if patch_id not in by_id:
            raise ValueError(f"Verified paper-link target not found: {patch_id}")
        by_id[patch_id].update(fields)
    for patch_id, entry in PAPER_METADATA_REGISTRY["entries"].items():
        if patch_id not in by_id:
            raise ValueError(f"Verified paper-metadata target not found: {patch_id}")
        by_id[patch_id].update(entry["fields"])
        by_id[patch_id].update(
            {
                "metadata_source": entry["metadata_source"],
                "verified_date": entry["verified_date"],
            }
        )
    enriched = enrich_papers(
        [paper for paper_id, paper in by_id.items() if paper_id not in EXCLUDED_PAPER_IDS]
    )
    return enriched, {
        "updated": updated,
        "added": added,
        "skipped_nonpaper_groups": skipped,
        "excluded_unverifiable": len(EXCLUDED_PAPER_IDS),
    }


def parse_seed_count(value: Any) -> int | None:
    if isinstance(value, int):
        return value
    if isinstance(value, str) and value.strip().isdigit():
        return int(value.strip())
    return None


def protocol(alignment: str, acc2: str, f1: str, seeds: Any, table_reference: str | None) -> dict[str, Any]:
    return {
        "alignment": alignment,
        "acc2_protocol": acc2,
        "f1_protocol": f1,
        "seed_count": parse_seed_count(seeds),
        "table_reference": table_reference,
    }


def normalized_rows(raw_rows: list[dict[str, Any]], table_reference: str | None) -> list[dict[str, Any]]:
    result = []
    for raw in raw_rows:
        notes = []
        if raw.get("origin_tag"):
            notes.append(f"origin tag: {raw['origin_tag']}")
        if raw.get("features"):
            notes.append(f"features: {raw['features']}")
        if raw.get("backbone"):
            notes.append(f"backbone: {raw['backbone']}")
        if raw.get("std_reported"):
            notes.append("standard deviation reported")
        metrics = {
            key: value
            for key, value in raw.items()
            if key
            not in {
                "model",
                "year",
                "seeds",
                "source",
                "origin_tag",
                "features",
                "backbone",
                "alignment",
                "std_reported",
            }
            and isinstance(value, (int, float, str, type(None)))
        }
        result.append(
            {
                "model": raw["model"],
                "year": raw.get("year"),
                "metrics": metrics,
                "seeds": parse_seed_count(raw.get("seeds")),
                "source": raw["source"],
                "table_reference": table_reference,
                "notes": "; ".join(notes) if notes else None,
            }
        )
    return result


def make_board(
    board_id: str,
    dataset: str,
    task: str,
    metric: str,
    alignment: str,
    acc2: str,
    f1: str,
    rows: list[dict[str, Any]],
    table_reference: str | None,
) -> dict[str, Any]:
    return {
        "id": board_id,
        "dataset": dataset,
        "task": task,
        "metric": metric,
        "protocol": protocol(alignment, acc2, f1, None, table_reference),
        "rows": normalized_rows(rows, table_reference),
    }


def acer_board(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """ACER v1, Tables 1–2 and Appendix A.4. Keep the shared ACER row once."""
    board = make_board(
        "twitter_mabsa_jmasa_f1", "Twitter-2015 / Twitter-2017", "End-to-End MABSA",
        "Micro-averaged precision, recall and F1", "Image-Text", "N/A", "Micro-F1",
        rows, "ACER Tables 1 and 2, Appendix A.4",
    )
    main = {"UMT", "JML", "VLP", "CMMT", "AoM", "DEQA", "CLAMP", "MABSA-RL", "AETS", "ACER"}
    prompted = {"Qwen3.7-Plus", "Claude Opus 4.8", "GPT-5.5"}
    for row in board["rows"]:
        if row["model"] in main:
            table = 1
        elif row["model"] in prompted:
            table = 2
            row["notes"] = "Direct zero-shot prompting (Appendix D.1)"
        else:
            raise ValueError(f"Unverified ACER source table for {row['model']}")
        row["source"] = f"arXiv:2612.00684v1 Table {table}"
        row["table_reference"] = f"ACER Table {table}, PDF p. 6"
    return board


def normalize_leaderboard(source: dict[str, Any], patch: dict[str, Any] | None = None) -> dict[str, Any]:
    patch = patch or {}
    leaderboards = [
        acer_board(source["twitter_mabsa_jmasa_f1"]),
        make_board(
            "mr_bench_h_shortcut",
            "MR-Bench-H",
            "Language Shortcut Diagnosis",
            "LS/NS Accuracy",
            "Video-Audio-Text",
            "N/A",
            "N/A",
            source["mr_bench_h_shortcut"],
            "CoVeR verified slice",
        ),
        make_board(
            "ch_simsv2_unflagged_protocol",
            "CH-SIMSv2",
            "Frozen-LLM MSA Snapshot",
            "Acc-2 / F1",
            "Not Stated",
            "Not Stated",
            "Not Stated",
            source["ch_simsv2_unflagged_protocol"],
            "MVFA arXiv excerpt",
        ),
    ]

    board_specs = [
        (
            "cmu_mosi_unaligned",
            "CMU-MOSI",
            "Complete-modality regression (unaligned)",
            "Acc-2 Has-0/Non-0 · F1 Has-0/Non-0 · Acc-5 · Acc-7 · MAE · Corr",
            "Unaligned",
            "Both",
            "Both",
            "Both",
            "arXiv:2612.29280v1 Table 1",
        ),
        (
            "cmu_mosei_unaligned",
            "CMU-MOSEI",
            "Complete-modality regression (unaligned)",
            "Acc-2 Has-0/Non-0 · F1 Has-0/Non-0 · Acc-5 · Acc-7 · MAE · Corr",
            "Unaligned",
            "Both",
            "Both",
            "Both",
            "arXiv:2612.29280v1 Table 1",
        ),
        (
            "ch_sims_protocol_unspecified",
            "CH-SIMS",
            "Complete-modality regression (protocol unspecified)",
            "Acc-2 · F1 · Acc-5 · MAE · Corr",
            "Not Stated",
            "Not Stated",
            "Not Stated",
            "Not Stated",
            "arXiv:2608.16201 Table 2",
        ),
        (
            "ch_simsv2_protocol_unspecified",
            "CH-SIMSv2",
            "Complete-modality regression (protocol unspecified)",
            "Acc-2 · F1 · Acc-5 · MAE · Corr",
            "Not Stated",
            "Not Stated",
            "Not Stated",
            "Not Stated",
            "arXiv:2608.16201 Table 2",
        ),
        (
            "umc_complete_non0_weighted_f1",
            "CMU-MOSI / CMU-MOSEI / CH-SIMS / CH-SIMSv2",
            "Complete-modality regression",
            "Acc-2 (Non-0) · Weighted-F1 · Acc-5 · Acc-7 · MAE · Corr",
            "Not Stated",
            "Non-0",
            "Weighted-F1",
            "Not Stated",
            "arXiv:2510.20256 Table 1",
        ),
        (
            "ebmc_complete_reference_rows",
            "CMU-MOSI / CMU-MOSEI",
            "Complete-modality reference rows",
            "Acc-2 raw · F1 raw · Acc-7 · MAE · Corr",
            "Not Stated",
            "Not Stated",
            "Not Stated",
            "Not Stated",
            "arXiv:2604.12518v2 Table 1",
        ),
        (
            "protocol_incomplete_single_metrics",
            "CMU-MOSI / CH-SIMS",
            "Single-metric protocol-incomplete rows",
            "Acc-2 only",
            "Not Stated",
            "Not Stated",
            "Not Stated",
            "Not Stated",
            "IEEE TAFFC 2026 Early Access 11662382",
        ),
    ]
    for board_id, dataset, task, metric, alignment, acc2, f1, seed_policy, table_reference in board_specs:
        rows = patch.get(board_id) or []
        if rows:
            leaderboards.append(make_board(board_id, dataset, task, metric, alignment, acc2, f1, rows, table_reference))

    missingness = []
    for dataset_key, rows in patch.get("missing_modality_intramodal", {}).items():
        dataset_label = {"cmu_mosi": "CMU-MOSI", "cmu_mosei": "CMU-MOSEI", "ch_sims": "CH-SIMS"}[dataset_key]
        missingness.append(
            make_board(
                f"missing_modality_{dataset_key}",
                dataset_label,
                "Intra-modal missingness (isolated protocol)",
                "Acc-2 Has-0/Non-0 · F1 Has-0/Non-0 · Acc-5 · Acc-7 · MAE · Corr",
                "Not Stated",
                "Both",
                "Both",
                rows,
                "arXiv:2609.30238v2 Table 1",
            )
        )

    pending = [
        {
            "dataset": dataset,
            "split": "Aligned",
            "alignment": "Aligned",
            "acc2_protocol": "Not Stated",
            "f1_protocol": "Not Stated",
            "seed_count": None,
            "status": "pending_pass2",
            "reason": "Aligned source table still requires direct PDF verification; no inferred or mixed-protocol row is admitted.",
        }
        for dataset in ("CMU-MOSI", "CMU-MOSEI")
    ]
    return {
        "schema_version": "1.1",
        "last_updated": "2026-12-27",
        "leaderboards": leaderboards,
        "missing_modality_intramodal": missingness,
        "pending_pass2": pending,
        "leaderboard_notes": {
            "twitter_masc_mulcot_remaining_rows": patch.get(
                "twitter_masc_mulcot_remaining_rows",
                {"emotion_llama": None, "mulcot_rd": None, "status": "N/A"},
            ),
            "isolation_rule": "missing_modality_intramodal is never merged into complete-modality leaderboards.",
        },
    }


DATASET_IDS = {
    "CMU-MOSI": "cmu_mosi",
    "CMU-MOSEI": "cmu_mosei",
    "CH-SIMS": "ch_sims",
    "CH-SIMSv2（v2.0）": "ch_simsv2",
    "MVSA-Single": "mvsa_single",
    "MVSA-Multiple": "mvsa_multiple",
    "Twitter-2015": "twitter_2015",
    "Twitter-2017": "twitter_2017",
    "MASAD": "masad",
    "MELD": "meld",
    "IEMOCAP": "iemocap",
    "CHERMA": "cherma",
    "MERR": "merr",
    "MER2023": "mer_2023",
    "MER2024": "mer_2024",
    "MER2025": "mer_2025",
    "MER2026": "mer_2026",
    "MR-Bench-A / MR-Bench-H": "mr_bench_h",
    "SemEval-2026 Task 3（DimABSA）": "semeval2026_dimabsa",
    "MSMSA-SM-Dataset": "msmsa_sm_dataset",
}

KNOWN_DOWNLOADS = {
    "cmu_mosi": "https://github.com/thuiar/MMSA",
    "cmu_mosei": "https://github.com/thuiar/MMSA",
    "ch_sims": "https://github.com/thuiar/MMSA",
}


def modalities(value: str | None) -> list[str]:
    if not value:
        return []
    mapping = {
        "T": "text",
        "A": "audio",
        "V": "video",
        "image": "image",
        "text": "text",
        "仅文本": "text",
        "非多模态": "text",
    }
    cleaned = value.replace("**", "")
    parts = [part.strip() for part in re.split(r"[/+]", cleaned) if part.strip()]
    result = []
    for part in parts:
        key = part if part in mapping else part.lower()
        mapped = mapping.get(key, key)
        if mapped and mapped not in result:
            result.append(mapped)
    return result


def dataset_year(value: str | None) -> int | None:
    if not value:
        return None
    match = re.search(r"(?:^|[（(])((?:19|20)\d{2})", value)
    return int(match.group(1)) if match else None


def normalize_datasets(rows: list[dict[str, str]], structured: list[dict[str, Any]]) -> list[dict[str, Any]]:
    structured_by_id = {item["id"]: item for item in structured}
    result = []
    for row in rows:
        name = clean_cell(row["名称"])
        dataset_id = DATASET_IDS.get(name)
        if not dataset_id:
            raise ValueError(f"Unmapped dataset row: {name}")
        curated = structured_by_id.get(dataset_id, {})
        language = nullable(row.get("语言", ""))
        scale = nullable(row.get("规模（已核验口径）", ""))
        download_raw = nullable(row.get("官方 / 镜像链接", ""))
        url_match = re.search(r"https?://[^\s`)）]+", download_raw or "")
        download_url = url_match.group(0) if url_match else KNOWN_DOWNLOADS.get(dataset_id)
        if not download_url and curated.get("download_url"):
            download_url = curated["download_url"]
        row_modalities = modalities(nullable(row.get("模态", "")))
        is_multimodal = dataset_id != "semeval2026_dimabsa"
        verification_status = "structured" if curated else ("table-only" if scale else "needs-pass2")
        result.append(
            {
                "id": dataset_id,
                "name": name,
                "year": dataset_year(nullable(row.get("年份 / 会议", ""))),
                "conference": nullable(row.get("年份 / 会议", "")),
                "language": language,
                "modalities": row_modalities or curated.get("modalities", []),
                "scale": scale or curated.get("scale"),
                "label_schema": clean_cell(row.get("标签体系", "")) or curated.get("label_schema", "N/A"),
                "download_url": download_url,
                "is_multimodal": curated.get("is_multimodal", is_multimodal),
                "caveats": clean_cell(row.get("已知坑点与许可警示", "")) or "No additional caveat recorded.",
                "verification_status": verification_status,
            }
        )
    return sorted(result, key=lambda item: item["name"].casefold())


DATASET_NAMES = {
    "cmu_mosei_ood": "CMU-MOSEI-OOD",
    "mr_bench_a": "MR-Bench-A",
    "mmeverse": "MMEVerse",
    "emoworld_130k": "EmoWorld-130K",
    "mc_eiu": "MC-EIU",
}


def apply_dataset_patches(base: list[dict[str, Any]], patch: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], dict[str, int]]:
    by_id = {dataset["id"]: dataset for dataset in base}
    updated = 0
    added = 0
    skipped = 0
    for entry in patch:
        entry = dict(entry)
        patch_type = entry.pop("patch_type")
        patch_id = entry.pop("id")
        if patch_type == "placeholder_null":
            skipped += 1
            continue
        target_id = patch_id.removesuffix("_splits_patch")
        fields: dict[str, Any] = {}
        if entry.get("train_dev_test") is not None:
            fields["scale"] = entry["train_dev_test"]
        if entry.get("scale") is not None:
            fields["scale"] = entry["scale"]
        if entry.get("venue") is not None:
            fields["conference"] = entry["venue"]
        if entry.get("language") is not None:
            fields["language"] = entry["language"]
        if entry.get("modalities") is not None:
            fields["modalities"] = entry["modalities"]
        if entry.get("label_schema") is not None:
            fields["label_schema"] = entry["label_schema"]
        if entry.get("download_url") is not None:
            fields["download_url"] = entry["download_url"]
        if entry.get("year") is not None:
            fields["year"] = entry["year"]
        if entry.get("caveat") is not None:
            existing = by_id.get(target_id, {}).get("caveats")
            fields["caveats"] = f"{existing} {entry['caveat']}".strip() if existing else entry["caveat"]
        if entry.get("source"):
            existing = fields.get("caveats") or by_id.get(target_id, {}).get("caveats", "")
            fields["caveats"] = f"{existing} Source: {entry['source']}.".strip()

        if target_id in by_id:
            by_id[target_id].update(fields)
            if patch_type == "update_existing":
                updated += 1
            elif patch_type == "new":
                updated += 1
            else:
                raise ValueError(f"Unknown dataset patch type: {patch_type}")
        elif patch_type == "new":
            record = {
                "id": target_id,
                "name": DATASET_NAMES.get(target_id, target_id.replace("_", " ").title()),
                "year": entry.get("year"),
                "conference": entry.get("venue"),
                "language": entry.get("language"),
                "modalities": entry.get("modalities", []),
                "scale": entry.get("train_dev_test") or entry.get("scale"),
                "label_schema": entry.get("label_schema") or "N/A",
                "download_url": entry.get("download_url"),
                "is_multimodal": target_id != "semeval2026_dimabsa",
                "caveats": entry.get("caveat") or "Verified patch record; no additional caveat recorded.",
                "verification_status": "structured" if entry.get("train_dev_test") or entry.get("scale") else "needs-pass2",
            }
            by_id[target_id] = record
            added += 1
        else:
            raise ValueError(f"Unknown dataset patch target: {target_id}")

    # The CH-SIMS v2.0 authors give two different totals in the same paper.
    by_id["ch_simsv2"].update({
        "scale": "4,402 labeled in the paper text, 4,403 by Table 1 (2,722 / 647 / 1,034), plus 10,161 unlabeled",
        "caveats": "CH-SIMS v2.0 (arXiv:2209.02604), pp. 5 and 9. Report the split counts and release used.",
    })
    # ACER v1, Appendix A.4 distinguishes the joint task from gold-aspect MASC.
    for dataset_id, scale in TWITTER_SCALES.items():
        by_id[dataset_id]["scale"] = scale
        by_id[dataset_id]["caveats"] = TWITTER_PROTOCOL_NOTE
    # Live-verified spot-check correction for the MMEVerse scale.
    by_id["mmeverse"]["scale"] = "130k training clips / 36k testing clips across 18 evaluation benchmarks (12 aggregated datasets)"
    by_id["mmeverse"]["caveats"] = (
        "Original train splits -> MMEVerse-Train; val/test -> MMEVerse-Bench. "
        "Scale corrected by the Dec 20, 2026 manual spot-check."
    )
    by_id["mmeverse"]["verification_status"] = "structured"
    return sorted(by_id.values(), key=lambda item: item["name"].casefold()), {"updated": updated, "added": added, "skipped_placeholders": skipped}


def normalize_surveys(rows: list[dict[str, str]]) -> list[dict[str, Any]]:
    surveys = []
    for index, row in enumerate(rows, start=1):
        title = clean_cell(row["标题"])
        identifier = nullable(row.get("DOI / arXiv ID", ""))
        link_value = nullable(row.get("链接 / 配套仓库", "")) or ""
        urls = re.findall(r"https?://[^\s`；;]+", link_value)
        surveys.append(
            {
                "id": f"survey-{index:02d}",
                "title": title,
                "authors": nullable(row.get("作者", "")),
                "venue": nullable(row.get("会议/期刊（年份）", "")),
                "identifier": identifier,
                "url": urls[0] if urls else None,
                "related_urls": urls[1:],
                "scope": clean_cell(row.get("一句话范围摘要", "")),
                "verified_date": VERIFIED_DATE,
            }
        )

    # Survey metadata was rechecked against publisher/Crossref records and the
    # arXiv/DataCite APIs on 2026-12-21. Keep these authoritative overrides in
    # the generator so a forced rebuild cannot reintroduce the raw `null` cells.
    verified_overrides: dict[str, dict[str, Any]] = {
        "survey-01": {
            "title": "Beneath the Tip of the Iceberg: Current Challenges and New Directions in Sentiment Analysis Research",
            "authors": "Soujanya Poria, Devamanyu Hazarika, Navonil Majumder, Rada Mihalcea",
            "venue": "IEEE Transactions on Affective Computing 14(1), pp. 108–132 · online 2020, issue 2023",
            "identifier": "DOI: 10.1109/TAFFC.2020.3038167",
            "url": "https://doi.org/10.1109/TAFFC.2020.3038167",
            "related_urls": [],
            "metadata_source": "Crossref DOI metadata",
        },
        "survey-02": {
            "title": "Large Language Models Meet Text-Centric Multimodal Sentiment Analysis: A Survey",
            "authors": "Hao Yang, Yanyan Zhao, Yang Wu, Shilong Wang, Tian Zheng, Hongbo Zhang, Zongyang Ma, Wanxiang Che, Shijin Wang, Si Wei, Bing Qin",
            "venue": "Science China Information Sciences 68(10) · 2025",
            "identifier": "DOI: 10.1007/s11432-024-4593-8 · arXiv: 2406.08068",
            "url": "https://doi.org/10.1007/s11432-024-4593-8",
            "related_urls": ["https://arxiv.org/abs/2406.08068"],
            "metadata_source": "Crossref DOI metadata + arXiv API",
        },
        "survey-03": {
            "title": "Multimodal Large Language Models Meet Multimodal Emotion Recognition and Reasoning: A Survey",
            "authors": "Yuntao Shou, Tao Meng, Wei Ai, Keqin Li",
            "venue": "arXiv preprint · 2025-09-29",
            "identifier": "DOI: 10.48550/arXiv.2509.24322 · arXiv: 2509.24322",
            "url": "https://doi.org/10.48550/arXiv.2509.24322",
            "related_urls": [
                "https://arxiv.org/abs/2509.24322",
                "https://github.com/yuntaoshou/Awesome-Emotion-Reasoning",
            ],
            "metadata_source": "arXiv API + DataCite DOI metadata",
        },
        "survey-04": {
            "title": "Multimodal Emotion Recognition with Large Language Models",
            "authors": "Hongrui Zhang, Daiqing Wu, Yangyang Li, Kuien Liu, Yuhui Wang, Yu Zhou, Sicheng Zhao",
            "venue": "IJCAI 2026 Survey Track, pp. 8088–8096",
            "identifier": "DOI: 10.24963/ijcai.2026/897",
            "url": "https://doi.org/10.24963/ijcai.2026/897",
            "related_urls": ["https://ijcai.org/proceedings/2026/897"],
            "metadata_source": "IJCAI proceedings + Crossref DOI metadata",
        },
        "survey-05": {
            "title": "Advances in Multimodal Adaptation and Generalization: From Traditional Approaches to Foundation Models",
            "authors": "Hao Dong, Moru Liu, Kaiyang Zhou, Eleni Chatzi, Juho Kannala, Cyrill Stachniss, Olga Fink",
            "venue": "IEEE Transactions on Pattern Analysis and Machine Intelligence 48(5), pp. 5672–5691 · 2026-05",
            "identifier": "DOI: 10.1109/TPAMI.2026.3651319",
            "url": "https://doi.org/10.1109/TPAMI.2026.3651319",
            "related_urls": ["https://github.com/donghao51/awesome-multimodal-adaptation"],
            "metadata_source": "Crossref DOI metadata + official companion repository",
        },
        "survey-06": {
            "title": "Toward Multimodal Emotion Recognition and Generation with Large Language Models",
            "authors": "Daiqing Wu, Hongrui Zhang, Yuman Wang, Siyuan Liu, Hangshek Lau, Shuo Lu, Guiguang Ding, Björn Schuller, Sicheng Zhao",
            "venue": "arXiv preprint · 2026-11-30",
            "identifier": "DOI: 10.48550/arXiv.2611.40573 · arXiv: 2611.40573",
            "url": "https://doi.org/10.48550/arXiv.2611.40573",
            "related_urls": [],
            "metadata_source": "arXiv API + DataCite DOI metadata",
        },
        "survey-07": {
            "title": "Multimodal Sentiment Analysis: A Survey of Methods, Trends, and Challenges",
            "authors": "Ringki Das, Thoudam Doren Singh",
            "venue": "ACM Computing Surveys 55(13s), pp. 1–38 · 2023",
            "identifier": "DOI: 10.1145/3586075",
            "url": "https://doi.org/10.1145/3586075",
            "related_urls": [],
            "metadata_source": "Crossref DOI metadata",
        },
        "survey-08": {
            "title": "A Survey on Multimodal Aspect-Based Sentiment Analysis",
            "authors": "Hua Zhao, Manyu Yang, Xueyang Bai, Han Liu",
            "venue": "IEEE Access 12, pp. 12039–12052 · 2024",
            "identifier": "DOI: 10.1109/ACCESS.2024.3354844",
            "url": "https://doi.org/10.1109/ACCESS.2024.3354844",
            "related_urls": [],
            "metadata_source": "Crossref DOI metadata",
        },
        "survey-09": {
            "title": "State-of-the-art Multimodal Emotion Recognition: A comprehensive survey and taxonomy",
            "authors": "Adnan Yazıcı, Tayfun Küçükyılmaz, Tansel Dökeroğlu, Aidana Sharipbay, Min-Ho Lee, Benjamin Tyler",
            "venue": "Intelligent Systems with Applications 30, article 200642 · 2026-05",
            "identifier": "DOI: 10.1016/j.iswa.2026.200642",
            "url": "https://doi.org/10.1016/j.iswa.2026.200642",
            "related_urls": [],
            "metadata_source": "Crossref DOI metadata + ResearchGate record",
        },
        "survey-10": {
            "title": "A review of multimodal emotion recognition from datasets, preprocessing, features and fusion methods",
            "authors": "Bei Pan, Kaoru Hirota, Zhiyang Jia, Yaping Dai",
            "venue": "Neurocomputing 561, article 126866 · 2023-12",
            "identifier": "DOI: 10.1016/j.neucom.2023.126866",
            "url": "https://doi.org/10.1016/j.neucom.2023.126866",
            "related_urls": [],
            "metadata_source": "Crossref DOI metadata",
        },
    }
    for survey in surveys:
        override = verified_overrides.get(survey["id"])
        if override:
            survey.update(override)
            survey["verified_date"] = "2026-12-21"
    return surveys


def normalize_ecosystem(rows: list[dict[str, str]]) -> list[dict[str, Any]]:
    result = []
    for row in rows:
        repo_name = clean_cell(row["仓库名称"])
        result.append(
            {
                "id": slug(repo_name.replace("/", "-")),
                "repository": repo_name,
                "url": clean_cell(row["URL"]).strip("`"),
                "stars_snapshot": clean_cell(row["Stars（快照状态）"]),
                "last_update": clean_cell(row["最近更新"]),
                "coverage": clean_cell(row["核心覆盖范围"]),
                "classification": clean_cell(row["Legacy vs LLM/MLLM"]),
                "gap": clean_cell(row["核心缺失空白"]),
            }
        )
    return result


def clean_numbered_item(value: str) -> str:
    return re.sub(r"^\d+\.\s*", "", value.strip())


def normalize_roadmap(path_items: list[str], gap_items: list[str]) -> dict[str, Any]:
    path = []
    for index, item in enumerate(path_items, start=1):
        text = clean_numbered_item(item)
        title_match = re.search(r"\*([^*]+)\*", text)
        path.append(
            {
                "step": index,
                "citation": re.sub(r"[*_`]", "", text.split("—")[0]).strip(),
                "title": title_match.group(1).strip() if title_match else None,
                "description": text,
            }
        )
    gaps = []
    for index, item in enumerate(gap_items, start=1):
        text = clean_numbered_item(item)
        title_match = re.search(r"^\*\*([^*]+)\*\*", text)
        gaps.append(
            {
                "number": index,
                "title": title_match.group(1).strip() if title_match else f"Open problem {index}",
                "description": re.sub(r"^\*\*[^*]+\*\*", "", text).lstrip("：: ").strip(),
            }
        )
    return {"verified_date": VERIFIED_DATE, "reading_path": path, "open_gaps": gaps}


def normalize_venues(section_text: str) -> list[dict[str, str | None]]:
    rows = markdown_table(section_text)
    return [
        {
            "conference": clean_cell(row.get("会议", "")),
            "status": clean_cell(row.get("状态", "")),
            "abstract_deadline": nullable(row.get("摘要截稿", "")),
            "full_paper_deadline": nullable(row.get("全文截稿", "")),
            "notification_venue": nullable(row.get("通知 / 会期与地点", "")),
            "source_reliability": clean_cell(row.get("来源可靠性与官方 URL", "")),
        }
        for row in rows
    ]


def split_bibtex_entries(text: str) -> list[str]:
    starts = [match.start() for match in re.finditer(r"(?m)^@\w+\s*\{", text)]
    return [text[start:(starts[index + 1] if index + 1 < len(starts) else len(text))].strip() for start, index in zip(starts, range(len(starts)))]


def merge_bibtex(base: str, patch: str) -> tuple[str, dict[str, int]]:
    patch_keys = set(re.findall(r"@\w+\s*\{\s*([^,\s]+)", patch))
    removed = 1 if "yang2025mseadapter_v2" in patch_keys else 0
    base_entries = split_bibtex_entries(base)
    if removed:
        base_entries = [entry for entry in base_entries if not entry.startswith("@inproceedings{yang2025mseadapter,")]
    keys = set(re.findall(r"@\w+\s*\{\s*([^,\s]+)", "\n".join(base_entries)))
    added = 0
    for entry in split_bibtex_entries(patch):
        key_match = re.match(r"@\w+\s*\{\s*([^,\s]+)", entry)
        if not key_match or key_match.group(1) in keys:
            continue
        base_entries.append(entry)
        keys.add(key_match.group(1))
        added += 1
    return "\n\n".join(base_entries).strip(), {"added": added, "deduplicated_replaced": removed}


def numbered_items(section_text: str) -> list[str]:
    return [line for line in section_text.splitlines() if re.match(r"^(?:\d+)\.\s+", line.strip())]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--research", type=Path, default=RESEARCH)
    parser.add_argument("--research-pass2", type=Path, default=ROOT / "research_pass2.md")
    parser.add_argument("--force", action="store_true", help="replace existing generated data files")
    args = parser.parse_args()

    text = args.research.read_text(encoding="utf-8")
    papers, leaderboards, core_datasets = load_json_blocks(text)

    module1 = section(text, "### 1.1", "### 1.2")
    module2 = section(text, "## Module 2", "## Module 3")
    module5 = section(text, "## Module 5", "### 5.1")
    module6 = section(text, "## Module 6", "## Module 7")
    module7 = section(text, "### 7.1", "### 7.3")

    survey_rows = markdown_table(module2)
    dataset_rows = markdown_table(module5)
    ecosystem_rows = markdown_table(module1)
    if len(survey_rows) != 10:
        raise ValueError(f"Expected 10 surveys, found {len(survey_rows)}")
    if len(dataset_rows) != 20:
        raise ValueError(f"Expected 20 datasets, found {len(dataset_rows)}")
    if len(ecosystem_rows) != 18:
        raise ValueError(f"Expected 18 ecosystem records, found {len(ecosystem_rows)}")

    pass2_text = args.research_pass2.read_text(encoding="utf-8") if args.research_pass2.exists() else ""
    if pass2_text:
        leaderboard_patch, paper_patch, dataset_patch, bibtex_patch, pass2_protocol_text, venue_text = load_pass2_blocks(pass2_text)
        final_papers, paper_patch_summary = apply_paper_patches(papers, paper_patch)
        final_leaderboards = normalize_leaderboard(leaderboards, leaderboard_patch)
    else:
        leaderboard_patch = {}
        dataset_patch = []
        bibtex_patch = ""
        pass2_protocol_text = ""
        venue_text = ""
        paper_patch_summary = {"updated": 0, "added": 0, "skipped_nonpaper_groups": 0}
        final_papers = enrich_papers(papers)
        final_leaderboards = normalize_leaderboard(leaderboards)
    final_datasets, dataset_patch_summary = apply_dataset_patches(
        normalize_datasets(dataset_rows, core_datasets), dataset_patch
    )
    final_datasets = [item for item in final_datasets if item["id"] not in EXCLUDED_DATASET_IDS]
    final_surveys = normalize_surveys(survey_rows)
    final_ecosystem = [item for item in normalize_ecosystem(ecosystem_rows) if item["id"] not in EXCLUDED_ECOSYSTEM_IDS]
    roadmap_gaps_section = module7[module7.index("### 7.2"):]
    final_roadmap = normalize_roadmap(
        numbered_items(section(module7, "### 7.1", "### 7.2")),
        numbered_items(roadmap_gaps_section),
    )
    final_roadmap["venues_2027"] = normalize_venues(venue_text)
    final_roadmap["pass2_protocol_notes"] = pass2_protocol_text
    final_roadmap["pass2_wanted"] = [
        "CMU-MOSI complete aligned table",
        "CMU-MOSEI complete aligned table",
        "OV-MERD / MER-Caption metadata",
        "MMSD / MMSD2.0 metadata",
        "HFM metadata",
        "Memotion / Memotion 2 metadata",
        "UR-FUNNY metadata",
        "MUStARD metadata",
        "Missing TTA/continual-learning AIA/BWT rows",
    ]

    bibtex_body = next((body for language, body in fenced_blocks(text) if language == "bibtex"), "")
    if not bibtex_body or bibtex_body.count("@") != 25:
        raise ValueError("Expected the verified 25-entry BibTeX block")
    final_bibtex, bibtex_patch_summary = merge_bibtex(bibtex_body, bibtex_patch) if bibtex_patch else (bibtex_body, {"added": 0, "deduplicated_replaced": 0})
    final_bibtex = re.sub(
        r"@\w+\{tie2026openreview,[\s\S]*?\n\}\n*",
        "",
        final_bibtex,
    ).strip()

    write_json(ROOT / "data" / "papers.json", final_papers, args.force)
    write_json(ROOT / "data" / "leaderboards.json", final_leaderboards, args.force)
    write_json(ROOT / "data" / "datasets.json", final_datasets, args.force)
    write_json(ROOT / "data" / "surveys.json", final_surveys, args.force)
    write_json(ROOT / "data" / "ecosystem.json", final_ecosystem, args.force)
    write_json(ROOT / "data" / "roadmap.json", final_roadmap, args.force)
    write_text(ROOT / "bibtex" / "references.bib", final_bibtex.strip(), args.force)

    seen = {
        "arxiv_ids": sorted({paper["arxiv_id"].split("v")[0] for paper in final_papers if paper.get("arxiv_id")}),
        "normalized_titles": sorted({normalize_title(paper["title"]) for paper in final_papers}),
        "last_run": None,
    }
    write_json(ROOT / "data" / "state" / "seen_arxiv.json", seen, args.force)

    # Keep the original research packet intact while excluding the unverified TIE reference.
    module6 = module6.replace("`TIE` 同样围绕文本先验强化（text-prior reinforcement）展开分析 ，", "")
    module6 = module6.replace(
        "务必区分 `End-to-End MABSA (P/R/F1)` 与 `MASC (Acc/Macro-F1)`",
        "[ACER 附录 A.4](https://arxiv.org/pdf/2612.00684v1#page=11) 明确区分 `JMABSA (Micro-P/R/F1)` 与给定方面的 `MASC (Acc/Macro-F1)`",
    )
    protocol_doc = (
        "# Evaluation Protocols and Failure Modes\n\n"
        f"> Generated from the verified Pass 1 and Pass 2 research packets ({VERIFIED_DATE}). "
        "Missing source details remain explicitly marked; do not infer them.\n\n"
        + module6.replace("## Module 6：评估协议陷阱、鲁棒性与持续/TTA 基准规范", "## Protocol Audit Guide", 1)
        + "\n\n## Legacy MABSA Reference Set\n\n"
        "The Pass 2 packet groups `TomBERT`, `ESAFN`, `CapTrBERT`, `JML`, `VLP-MABSA`, `CMMT`, `AoM`, `AETS`, `MABSA-RL`, `CLAMP`, and `DEQA` as a reference baseline set. "
        "They are intentionally not emitted as one synthetic paper record; use the concrete rows and primary sources during protocol comparison.\n\n"
        "## Pass 2 Protocol Additions\n\n"
        + pass2_protocol_text
    )
    ecosystem_doc = (
        "# Ecosystem and Survey Audit\n\n"
        f"> Generated from the verified research packet ({VERIFIED_DATE}). "
        "This page preserves the source audit and uses verified publisher metadata for the survey table.\n\n"
        + render_readme.linkify_text(
            module1.replace("### 1.1 现有论文清单与工具框架审计表", "## Repository Audit", 1)
        )
        + "\n\n## Surveys and Anchor Papers\n\n"
        + render_readme.surveys_table(final_surveys)
        + "\n\n## Naming Disambiguation\n\n"
        "- This project is not affiliated with `CMU-MMAC` (the activity dataset).\n"
        "- This project is not affiliated with `jknowles/merTools` (an R mixed-effects package).\n"
        "- `SemEval-2026 Task 3 (DimABSA)` is text-only and is included solely as an adjacent benchmark.\n"
    )
    write_text(ROOT / "docs" / "evaluation-protocols.md", protocol_doc, args.force)
    write_text(ROOT / "docs" / "ecosystem-audit.md", ecosystem_doc, args.force)
    pass2_doc = (
        "# Pass 2 Wanted\n\n"
        "Use the `pass2-wanted` label and the Add Benchmark or Errata forms. Do not infer missing protocols or metrics.\n\n"
        "## Open Gaps\n\n"
        + "\n".join(f"- [ ] {item}" for item in final_roadmap["pass2_wanted"])
        + "\n\n## Isolation Rule\n\n"
        "The SemMSA intra-modal missingness tables live under `data/leaderboards.json` → `missing_modality_intramodal` and must never be merged into complete-modality tables.\n"
    )
    write_text(ROOT / "docs" / "pass2-wanted.md", pass2_doc, args.force)

    summary = {
        "papers": len(final_papers),
        "leaderboard_sections": len(final_leaderboards["leaderboards"]),
        "leaderboard_rows": sum(len(board["rows"]) for board in final_leaderboards["leaderboards"]),
        "pending_pass2_slots": len(final_leaderboards["pending_pass2"]),
        "datasets": len(final_datasets),
        "surveys": len(final_surveys),
        "ecosystem": len(final_ecosystem),
        "reading_path": len(final_roadmap["reading_path"]),
        "open_gaps": len(final_roadmap["open_gaps"]),
        "missing_modality_tables": len(final_leaderboards["missing_modality_intramodal"]),
        "venues_2027": len(final_roadmap["venues_2027"]),
        "paper_patch": paper_patch_summary,
        "dataset_patch": dataset_patch_summary,
        "bibtex_patch": bibtex_patch_summary,
        "bibtex_entries": final_bibtex.count("@"),
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
