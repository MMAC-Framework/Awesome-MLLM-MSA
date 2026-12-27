#!/usr/bin/env python3
"""Offline-safe tests for schemas, issue parsing, radar dedup, and repository syntax."""

from __future__ import annotations

import copy
import json
import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import arxiv_radar
import bootstrap_from_research as bootstrap
import issue_to_pr
import render_readme
import validate


def load(relative: str):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


PAPER_ISSUE = """### Paper Title
C2F-Thinker: Coarse-to-Fine Reasoning with Hint-Guided Reinforcement Learning for Multimodal Sentiment Analysis

### Authors
Luo, Miaosen; Yang, Zhenhao; Long, Jieshen; Sun, Jinghu; Liu, Yichu; Mai, Sijie

### Category
C5 — Reasoning, CoT, Distillation, Explanation & RL

### Year
2026

### Venue
arXiv preprint

### Status
Preprint

### Paper URL
https://arxiv.org/abs/2604.00013

### arXiv ID
2604.00013

### GitHub Code URL
_No response_

### Paradigm
Reasoning/CoT/RL

### Backbone LLM / MLLM
Qwen2.5

### Non-text Encoders
_No response_

### Datasets
CMU-MOSI, CMU-MOSEI

### Alignment
Not Stated

### One-line Contribution
Adds hint-guided RL for continuous multimodal sentiment reasoning.

### Known Limitation or Caveat
Reasoning-chain gold labels remain unavailable.

### Aplus 云组会 Reading Session
Session 12

### Verification
- [x] I checked the primary source and did not infer missing metadata, metrics, or protocols.
- [x] I understand that repository contribution credit does not imply co-authorship of a paper.
"""

LEADERBOARD_ISSUE = """### Dataset
CMU-MOSI

### Task / Sub-track
MOSI Aligned

### Model
Example-MSA

### Year
2026

### Acc-2 Protocol
Non-0

### F1 Protocol
Non-0

### Metrics
Acc-2=83.2; F1=82.9

### Seed Count
3

### Primary Table Reference
Table 2, PDF p.6

### Primary Source URL
https://example.org/paper

### Protocol Notes
BERT features; mean over seeds.

### Verification
- [x] I checked the metric directly against the cited primary table and page.
"""


class PipelineTests(unittest.TestCase):
    def test_invalid_paper_is_rejected_by_schema(self):
        paper = load("data/papers.json")[0]
        invalid = copy.deepcopy(paper)
        invalid.pop("title")
        validator = Draft202012Validator(
            load("schemas/paper.schema.json"),
            format_checker=FormatChecker(),
        )
        self.assertTrue(list(validator.iter_errors(invalid)))

    def test_protocol_missing_leaderboard_is_rejected(self):
        boards = {
            "schema_version": "1.0",
            "last_updated": "2026-12-20",
            "leaderboards": [
                {
                    "id": "bad-cmu",
                    "dataset": "CMU-MOSI",
                    "task": "Aligned",
                    "metric": "Acc-2",
                    "protocol": {
                        "alignment": "Aligned",
                        "f1_protocol": "Non-0",
                        "seed_count": 1,
                        "table_reference": "Table 1",
                    },
                    "rows": [
                        {
                            "model": "bad",
                            "year": 2026,
                            "metrics": {"acc2": 80.0},
                            "seeds": 1,
                            "source": "https://example.org/source",
                        }
                    ],
                }
            ],
            "missing_modality_intramodal": [],
            "pending_pass2": [],
            "leaderboard_notes": {},
        }
        validator = Draft202012Validator(
            load("schemas/leaderboard.schema.json"),
            format_checker=FormatChecker(),
        )
        self.assertTrue(list(validator.iter_errors(boards)))

    def test_add_paper_issue_form_parses_and_validates(self):
        paper = issue_to_pr.paper_from_issue(PAPER_ISSUE, issue_number=42, hydrate=False)
        self.assertEqual(paper["category"], "C5")
        self.assertEqual(paper["arxiv_id"], "2604.00013")
        self.assertEqual(paper["datasets"], ["CMU-MOSI", "CMU-MOSEI"])
        validator = Draft202012Validator(load("schemas/paper.schema.json"))
        self.assertFalse(list(validator.iter_errors(paper)))

    def test_add_leaderboard_issue_form_parses_and_validates(self):
        board = issue_to_pr.leaderboard_from_issue(LEADERBOARD_ISSUE, issue_number=43)
        self.assertEqual(board["protocol"]["acc2_protocol"], "Non-0")
        self.assertEqual(board["protocol"]["alignment"], "Aligned")
        self.assertEqual(board["rows"][0]["seeds"], 3)
        document = {
            "schema_version": "1.0",
            "last_updated": "2026-12-20",
            "leaderboards": [board],
            "missing_modality_intramodal": [],
            "pending_pass2": [],
            "leaderboard_notes": {},
        }
        validator = Draft202012Validator(load("schemas/leaderboard.schema.json"))
        self.assertFalse(list(validator.iter_errors(document)))

    def test_cmu_issue_without_acc2_protocol_is_rejected(self):
        body = LEADERBOARD_ISSUE.replace("### Acc-2 Protocol\nNon-0", "### Acc-2 Protocol\nN/A")
        with self.assertRaisesRegex(ValueError, "explicit Has-0 or Non-0"):
            issue_to_pr.leaderboard_from_issue(body, issue_number=44)

    def test_radar_deduplicates_ids_and_normalized_titles(self):
        papers = [
            {"arxiv_id": "2601.00001", "title": "Existing Paper: A Study"},
        ]
        seen = {
            "arxiv_ids": ["2601.00002"],
            "normalized_titles": ["ledger paper a survey"],
        }
        candidates = [
            {"arxiv_id": "2601.00001", "title": "Different Display Title"},
            {"arxiv_id": "2601.00002", "title": "Another Display Title"},
            {"arxiv_id": "2601.00003", "title": "Ledger Paper: A Survey"},
            {"arxiv_id": "2601.00004", "title": "Genuinely New MLLM-MSA Work"},
        ]
        filtered = arxiv_radar.filter_candidates(candidates, papers, seen)
        self.assertEqual([item["arxiv_id"] for item in filtered], ["2601.00004"])

    def test_pass2_merge_and_verified_overrides(self):
        papers = load("data/papers.json")
        by_id = {paper["id"]: paper for paper in papers}
        self.assertEqual(len(papers), 107)
        self.assertNotIn("mabsa_legacy_bridges", by_id)
        self.assertNotIn("tie2026", by_id)
        self.assertNotIn("msmsasm", by_id)
        self.assertEqual(
            by_id["yang2025mseadapter"]["datasets"],
            ["CMU-MOSEI", "MELD", "CH-SIMSv2", "CHERMA"],
        )
        self.assertEqual(by_id["hcgmoe2026"]["title"], "HCG-MoE: A Harsanyi Coalition Game Framework for Multimodal Sentiment Analysis")
        self.assertEqual(by_id["semmsa2026"]["authors"], "Wenhao Li, Zhibin Wu, Chong Xiao, Qiangchang Wang")
        self.assertEqual(by_id["nanoemox2026"]["title"], "Nano-EmoX: Unifying Multimodal Emotional Intelligence from Perception to Empathy")
        self.assertEqual(by_id["oneemo2026"]["authors"], "Jiahao Huang, Zheng Lian, Jingyi Zhang, Zhide Chen, Xiaojiang Peng, Shaonan Wang")
        self.assertEqual(by_id["affectagent2026"]["code_url"], "https://github.com/Wz1h1NG1/AffectAgent")
        self.assertEqual(by_id["scef2026"]["authors"], "Minghui Zhu, Yushan Pan, Zuhe Li, Yihong Wang, Di Wu, Kaiwei Wang, Zhijie Xu")
        self.assertEqual(by_id["eanet2026"]["authors"], "Aoqiang Zhu, Min Hu, Xiaohua Wang, Yan Xing, Yiming Tang, Jiaoyun Yang, Ning An, Fuji Ren")
        self.assertEqual(by_id["unimse2022"]["venue"], "EMNLP 2022")
        self.assertEqual(by_id["unimse2022"]["status"], "Published")
        self.assertEqual(by_id["unimse2022"]["doi"], "10.18653/v1/2022.emnlp-main.534")
        self.assertEqual(by_id["wang2023tetfn"]["title"], "TETFN: A text enhanced transformer fusion network for multimodal sentiment analysis")
        self.assertIn("seeds 1111, 1112, 1113", by_id["semmsa2026"]["protocol_notes"])

    def test_acer_micro_f1_and_source_tables(self):
        board = next(b for b in load("data/leaderboards.json")["leaderboards"] if b["id"] == "twitter_mabsa_jmasa_f1")
        papers, packet, _ = bootstrap.load_json_blocks(bootstrap.RESEARCH.read_text(encoding="utf-8"))
        _, patches, *_ = bootstrap.load_pass2_blocks((ROOT / "research_pass2.md").read_text(encoding="utf-8"))
        rebuilt = bootstrap.apply_paper_patches(papers, patches)[0]
        self.assertEqual(
            next(p for p in rebuilt if p["id"] == "acer2026"),
            next(p for p in load("data/papers.json") if p["id"] == "acer2026"),
        )
        self.assertEqual(bootstrap.acer_board(packet[board["id"]]), board)
        self.assertEqual(board["protocol"]["f1_protocol"], "Micro-F1")
        table_two = {r["model"] for r in board["rows"] if r["source"].endswith(" Table 2")}
        self.assertEqual(table_two, {"Qwen3.7-Plus", "Claude Opus 4.8", "GPT-5.5"})
        self.assertEqual(sum(r["source"].endswith(" Table 1") for r in board["rows"]), 10)
        self.assertEqual(sum(r["model"] == "ACER" for r in board["rows"]), 1)
        self.assertNotIn("`TIE`", (ROOT / "docs/evaluation-protocols.md").read_text(encoding="utf-8"))

    def test_twitter_submission_protocols(self):
        for task, f1 in [("JMASA", "Micro-F1"), ("MASC", "Macro-F1")]:
            body = LEADERBOARD_ISSUE.replace("CMU-MOSI", "Twitter-2015").replace(
                "MOSI Aligned", f"Twitter-2015 / 2017 {task}"
            ).replace("Non-0", "N/A", 1).replace("Non-0", f1).replace("Acc-2=83.2; F1=82.9", "F1=74.6")
            board = issue_to_pr.leaderboard_from_issue(body, issue_number=45)
            self.assertEqual(board["protocol"]["f1_protocol"], f1)
            self.assertEqual(board["protocol"]["alignment"], "Image-Text")

    def test_leaderboard_isolation_and_full_cmu_tables(self):
        boards = load("data/leaderboards.json")
        complete = {board["id"]: board for board in boards["leaderboards"]}
        missing = {board["id"]: board for board in boards["missing_modality_intramodal"]}
        self.assertEqual(len(complete["cmu_mosi_unaligned"]["rows"]), 13)
        self.assertEqual(len(complete["cmu_mosei_unaligned"]["rows"]), 13)
        self.assertEqual(len(complete["twitter_mabsa_jmasa_f1"]["rows"]), 13)
        self.assertEqual(sum(len(board["rows"]) for board in missing.values()), 30)
        self.assertNotIn("missing_modality_cmu_mosi", complete)
        self.assertEqual(set(missing), {"missing_modality_cmu_mosi", "missing_modality_cmu_mosei", "missing_modality_ch_sims"})
        self.assertTrue(all(board["protocol"]["seed_count"] == 3 for board in missing.values()))
        semmsa_note = boards["leaderboard_notes"]["semmsa_intramodal_protocol"]
        self.assertEqual(semmsa_note["seeds"], "1111, 1112, 1113")
        self.assertIn("never merged", semmsa_note["isolation"])

    def test_pass2_dataset_corrections_and_calendar(self):
        dataset_rows = load("data/datasets.json")
        datasets = {dataset["id"]: dataset for dataset in dataset_rows}
        self.assertEqual(len(dataset_rows), 24)
        self.assertNotIn("msmsa_sm_dataset", datasets)
        self.assertEqual(datasets["mmeverse"]["scale"], "130k training clips / 36k testing clips across 18 evaluation benchmarks (12 aggregated datasets)")
        self.assertEqual(datasets["meld"]["download_url"], "https://github.com/declare-lab/MELD")
        self.assertEqual(datasets["iemocap"]["download_url"], "https://sail.usc.edu/iemocap/")
        self.assertEqual(datasets["mc_eiu"]["download_url"], "https://github.com/AI-S2-Lab/MC-EIU")
        self.assertEqual(datasets["emoworld_130k"]["scale"], "130K total; official split breakdown not reported")
        self.assertEqual(datasets["semeval2026_dimabsa"]["scale"], "Four domains: laptop, restaurant, finance, hotel")
        ecosystem = load("data/ecosystem.json")
        self.assertEqual(len(ecosystem), 17)
        self.assertNotIn("ttrikn-msmsa-sm", {item["id"] for item in ecosystem})
        venues = load("data/roadmap.json")["venues_2027"]
        self.assertEqual(len(venues), 3)
        venue_text = " ".join(item["conference"] for item in venues)
        self.assertIn("ICML 2027", venue_text)
        self.assertIn("ACL 2027 ARR", venue_text)
        self.assertIn("IJCAI 2027", venue_text)
        self.assertIn("2027-01-28", venues[0]["notification_venue"])
        for venue in venues:
            for value in venue.values():
                self.assertNotRegex(value or "", r"(?i)(?<!\w)(?:null|none|n/a)(?!\w)")

    def test_arxiv_links_are_canonical_and_unversioned(self):
        papers = load("data/papers.json")
        for paper in papers:
            with self.subTest(paper=paper["id"]):
                self.assertNotRegex(paper.get("arxiv_id") or "", r"v\d+$")
                self.assertNotRegex(paper.get("paper_url") or "", r"arxiv\.org/(?:abs|html|pdf)/[^/]+v\d+")

    def test_public_sources_hide_excluded_records(self):
        public_sources = [ROOT / "README.md"]
        for directory in ("docs", "data", "web", "templates"):
            public_sources.extend(path for path in (ROOT / directory).rglob("*") if path.is_file() and path.suffix in {".md", ".json", ".html", ".tpl.md", ".txt"})
        excluded = {"tie2026", "msmsasm", "msmsa-sm", "ttrikn"}
        for path in public_sources:
            text = path.read_text(encoding="utf-8").casefold()
            for token in excluded:
                self.assertNotIn(token, text, f"{token} remains public in {path.relative_to(ROOT)}")

    def test_public_contributor_identity_is_canonical(self):
        shortlog = subprocess.run(
            ["git", "-C", str(ROOT), "shortlog", "-sne", "--all"],
            check=True,
            capture_output=True,
        ).stdout.decode("utf-8", errors="replace")
        self.assertNotIn("Jyun", shortlog)
        self.assertIn("Aplus 云组会", shortlog)
        self.assertIn("Jyun <15397706+jyun39@user.noreply.gitee.com>", (ROOT / ".mailmap").read_text(encoding="utf-8"))

    def test_yaml_syntax_and_issue_form_structure(self):
        files = list((ROOT / ".github").rglob("*.yml"))
        self.assertGreaterEqual(len(files), 9)
        for path in files:
            with self.subTest(path=path):
                yaml.safe_load(path.read_text(encoding="utf-8"))
        paper_form = yaml.safe_load((ROOT / ".github/ISSUE_TEMPLATE/add-paper.yml").read_text(encoding="utf-8"))
        self.assertEqual(len(paper_form["body"]), 19)
        labels = yaml.safe_load((ROOT / ".github/labels.yml").read_text(encoding="utf-8"))
        self.assertTrue(all(isinstance(config["color"], str) for config in labels.values()))

    def test_svg_well_formedness(self):
        svgs = list((ROOT / "assets").glob("*.svg"))
        self.assertGreaterEqual(len(svgs), 7)
        for path in svgs:
            with self.subTest(path=path):
                ET.parse(path)

    def test_bibtex_structure_and_renderer_slots(self):
        self.assertEqual(validate.check_bibtex(ROOT / "bibtex/references.bib"), [])
        readme = render_readme.generated_files()[ROOT / "README.md"]
        self.assertNotIn("<!-- BEGIN:", readme)
        self.assertNotIn("<!-- END:", readme)
        self.assertIn("Twitter-2015 / 2017 End-to-End MABSA", readme)
        self.assertIn("C9 · Evaluation Critique", readme)
        self.assertIn("Missing-Modality / Intra-Modal Missingness Benchmarks (Isolated Protocol)", readme)
        self.assertIn("CMU-MOSI Unaligned", readme)
        self.assertIn("2027 Top-Venue Calendar", readme)
        category_page = render_readme.generated_files()[ROOT / "docs/by-category/C1-classic-bridge.md"]
        self.assertTrue(category_page.startswith("[← Back to the main directory](../../README.md)"))
        survey_links = [item for item in load("data/surveys.json") if item.get("url")]
        self.assertTrue(all(item["url"].startswith("https://") for item in survey_links))

    def test_surveys_use_complete_verified_metadata(self):
        surveys = load("data/surveys.json")
        self.assertEqual(len(surveys), 10)
        for survey in surveys:
            with self.subTest(survey=survey["id"]):
                for field in ("title", "authors", "venue", "identifier", "url"):
                    self.assertTrue(survey.get(field), f"{field} is missing")
                self.assertTrue(survey["url"].startswith("https://"))
        self.assertEqual(surveys[1]["title"], "Large language models meet text-centric multimodal sentiment analysis: a survey")
        self.assertEqual(surveys[9]["title"], "A review of multimodal emotion recognition from datasets, preprocessing, features, and fusion methods")
        expected_dois = {
            "survey-01": "10.1109/TAFFC.2020.3038167",
            "survey-02": "10.1007/s11432-024-4593-8",
            "survey-03": "10.48550/arXiv.2509.24322",
            "survey-04": "10.24963/ijcai.2026/897",
            "survey-05": "10.1109/TPAMI.2026.3651319",
            "survey-06": "10.48550/arXiv.2611.40573",
            "survey-07": "10.1145/3586075",
            "survey-08": "10.1109/ACCESS.2024.3354844",
            "survey-09": "10.1016/j.iswa.2026.200642",
            "survey-10": "10.1016/j.neucom.2023.126866",
        }
        for survey in surveys:
            self.assertIn(expected_dois[survey["id"]], survey["identifier"])
        readme = render_readme.generated_files()[ROOT / "README.md"]
        section = readme.split("## Surveys & Anchor Papers", 1)[1].split("## Curated Paper Lists", 1)[0]
        self.assertNotIn("null", section.casefold())
        self.assertNotIn("N/A", section)
        self.assertNotIn("[Resource 1]", section)
        self.assertNotIn("ResearchGate", section)
        self.assertIn("[arXiv]", section)
        self.assertIn("[Code]", section)

    def test_verified_paper_links_are_direct_and_rendered(self):
        registry = load("data/verified_paper_links.json")
        entries = registry["entries"]
        papers = {paper["id"]: paper for paper in load("data/papers.json")}
        self.assertGreaterEqual(len(entries), 67)
        self.assertEqual(registry["verified_date"], "2026-12-21")
        for paper_id, metadata in entries.items():
            with self.subTest(paper_id=paper_id):
                self.assertIn(paper_id, papers)
                self.assertTrue(metadata.get("metadata_source"))
                self.assertEqual(metadata.get("verified_date"), "2026-12-21")
                urls = [metadata.get("paper_url"), metadata.get("code_url")]
                self.assertTrue(any(url and url.startswith("https://") for url in urls))
                for url in filter(None, urls):
                    self.assertNotEqual(url, "#")
                    self.assertNotIn("openreview.net/profile", url)
                    self.assertNotIn("openreview.net/search", url)
                    self.assertNotIn("researchgate.net", url)
        expected = {
            "zadeh2017tfn": "https://doi.org/10.18653/v1/d17-1115",
            "yu2021selfmm": "https://doi.org/10.1609/aaai.v35i12.17289",
            "sun2023emtdlfr": "https://ieeexplore.ieee.org/document/10122560",
            "emoprefer2026": "https://arxiv.org/abs/2507.04278",
            "mmeemotion2026": "https://arxiv.org/abs/2508.09210",
        }
        for paper_id, url in expected.items():
            self.assertEqual(entries[paper_id]["paper_url"], url)
        readme = render_readme.generated_files()[ROOT / "README.md"]
        for paper in papers.values():
            with self.subTest(primary_link=paper["id"]):
                self.assertTrue(paper.get("paper_url") or paper.get("arxiv_id"))
        self.assertNotIn("](#)", readme)
        self.assertNotIn("openreview.net/profile", readme)
        self.assertNotIn("openreview.net/search", readme)
        self.assertIn("[arXiv:2612.29280v1](https://arxiv.org/abs/2612.29280v1)", readme)
        self.assertIn("Multi-Faceted Evaluation and Mitigation of Emotion Hallucinations in MLLMs", readme)

    def test_independent_paper_audit_metadata_is_structured_and_applied(self):
        registry = load("data/verified_paper_metadata.json")
        entries = registry["entries"]
        papers = {paper["id"]: paper for paper in load("data/papers.json")}
        self.assertEqual(registry["verified_date"], "2026-12-21")
        self.assertEqual(registry["audit_report"], "docs/independent-paper-audit.md")
        self.assertTrue((ROOT / registry["audit_report"]).exists())
        self.assertEqual(len(entries), 60)
        allowed_fields = {"title", "authors", "year", "venue", "doi", "paper_url", "key_boundary_or_caveat"}
        for paper_id, entry in entries.items():
            with self.subTest(paper_id=paper_id):
                self.assertIn(paper_id, papers)
                self.assertIsInstance(entry.get("audit_entry"), int)
                self.assertIn(entry.get("verdict"), {"MINOR", "MISMATCH"})
                self.assertTrue(entry.get("evidence_url", "").startswith("https://"))
                self.assertTrue(entry.get("metadata_source"))
                self.assertEqual(entry.get("verified_date"), "2026-12-21")
                self.assertTrue(entry.get("fields"))
                self.assertLessEqual(set(entry["fields"]), allowed_fields)
                for field, value in entry["fields"].items():
                    self.assertEqual(papers[paper_id][field], value)

        self.assertEqual({paper_id for paper_id, paper in papers.items() if not paper.get("authors")}, set())
        for paper in papers.values():
            with self.subTest(paper_id=paper["id"]):
                self.assertNotIn("full title not printed", paper["title"].casefold())
                self.assertNotIn("title not printed", paper["title"].casefold())
                self.assertNotRegex(paper.get("authors") or "", r"\bet al\b|等")
                self.assertTrue(paper.get("year"))
                self.assertTrue(paper.get("venue"))

        self.assertEqual(
            papers["luo2026msathinker"]["title"],
            "C2F-Thinker: Coarse-to-Fine Reasoning with Hint-Guided Reinforcement Learning for Multimodal Sentiment Analysis",
        )
        self.assertEqual(
            papers["dimasr2026xlmr"]["title"],
            "NCL-BU at SemEval-2026 Task 3: Fine-tuning XLM-RoBERTa for Multilingual Dimensional Sentiment Regression",
        )
        former_placeholder_titles = {
            "htrn2025": "HTRN (full title not printed in excerpt)",
            "kdmsa2025": "KD-MSA / KAN-MSA (full title not printed)",
            "lagcauot2026": "LA-GCA-UOT (full title not printed)",
            "scef2026": "SCEF (full title not printed)",
            "eanet2026": "EaNet (full title not printed in IEEE CSDL preview)",
            "madsc2026": "MADSC (full title not printed in ORO PDF excerpt)",
            "symmetry2026lvlm": "Parameter-Efficient LVLM Adaptation for MABSA (Symmetry 2026, full title not printed)",
        }
        for paper_id, placeholder in former_placeholder_titles.items():
            self.assertNotEqual(papers[paper_id]["title"], placeholder)
        self.assertEqual(
            papers["zhao2026pap"]["paper_url"],
            "https://openaccess.thecvf.com/content/CVPR2026/papers/Zhao_Prototype-as-Prompt_Multimodal_Sentiment_Prototypes_Endowing_Large_Language_Models_the_Capability_CVPR_2026_paper.pdf",
        )
        readme = render_readme.generated_files()[ROOT / "README.md"]
        self.assertIn("C2F-Thinker: Coarse-to-Fine Reasoning", readme)
        self.assertNotIn("MSA-Thinker", readme)

    def test_repository_citation_and_readme_metadata(self) -> None:
        citation = yaml.safe_load((ROOT / "CITATION.cff").read_text(encoding="utf-8"))
        self.assertEqual(citation["cff-version"], "1.2.0")
        self.assertEqual(citation["repository-code"], "https://github.com/MMAC-Framework/Awesome-MLLM-MSA")
        self.assertEqual(citation["url"], "https://mmac-framework.github.io/Awesome-MLLM-MSA/")
        self.assertEqual(citation["authors"][0]["name"], "Aplus 云组会")
        self.assertEqual(citation["authors"][0]["alias"], "Aplus-Nexus")
        readme = render_readme.generated_files()[ROOT / "README.md"]
        self.assertNotRegex(readme, r"(?i)(?<!\w)(?:null|none|n/a)(?!\w)")
        self.assertIn("[`CITATION.cff`](CITATION.cff)", readme)


if __name__ == "__main__":
    unittest.main(verbosity=2)
