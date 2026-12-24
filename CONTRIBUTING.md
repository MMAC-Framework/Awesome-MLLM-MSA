# Contributing to Awesome-MLLM-MSA

Thank you for helping build a protocol-auditable MLLM-MSA directory. This repository favors a smaller verified record over a larger unverifiable one.

## Two Supported Tracks

### 1. Structured Issue Form → Bot PR

1. Open the [Add Paper](https://github.com/MMAC-Framework/Awesome-MLLM-MSA/issues/new?template=add-paper.yml), [Add Benchmark](https://github.com/MMAC-Framework/Awesome-MLLM-MSA/issues/new?template=add-leaderboard.yml), or [Errata](https://github.com/MMAC-Framework/Awesome-MLLM-MSA/issues/new?template=errata-report.yml) form.
2. Provide a primary-source URL and the exact table/page reference where relevant.
3. A maintainer checks provenance and adds `approved-for-pr`.
4. The bot creates an isolated branch, validates the record, rerenders Markdown, and opens a pull request that closes the issue.

The bot only runs when a write/maintain/admin collaborator applies `approved-for-pr`.

### 2. Manual Pull Request

Use this for schema changes, multiple linked records, documentation work, or fixes that cannot be represented safely in one form. Complete `.github/PULL_REQUEST_TEMPLATE.md`, run the checks below, and keep one logical change per PR.

## Non-Negotiable Data Rules

1. **Primary source first.** Use arXiv, ACL Anthology, CVF, OpenReview, AAAI OJS, IEEE/ACM, or the official project page. A list aggregator alone is not sufficient for a numeric claim.
2. **Never guess.** Leave missing authors, years, venues, URLs, encoders, seeds, or metrics explicitly marked as **not reported**; do not infer them from another paper or benchmark.
3. **Separate protocols.** CMU-MOSI/MOSEI rows must state Aligned or Unaligned and Has-0 or Non-0. CH-SIMS rows must preserve the task's binary convention.
4. **Separate feature stacks.** Record GloVe, BERT, COVAREP, Facet, OpenFace, CLIP, Whisper, and raw encoders; do not attribute gains across incompatible input versions.
5. **Separate tasks and metrics.** End-to-end MABSA (P/R/F1), MASC (Acc/Macro-F1), MOSI/MOSEI regression, and DimABSA continuous VA metrics are never merged.
6. **Isolate missing-modality tables.** SemMSA intra-modal missingness lives under `missing_modality_intramodal` and must not be mixed with complete-modality leaderboards.
7. **Trace numbers.** Include the paper, table number, PDF page, seed policy, and any footnote needed to reproduce the row.
8. **No synthetic records.** A group of legacy methods is not one paper. The 11 legacy MABSA baselines remain documented as a reference set in `docs/evaluation-protocols.md`.

## Local Checks

```bash
python -m pip install -r requirements.txt
python scripts/bootstrap_from_research.py
python scripts/hydrate_arxiv.py --dry-run
python scripts/render_readme.py
python scripts/validate.py
python scripts/test_pipeline.py
```

For a live metadata backfill, run `python scripts/hydrate_arxiv.py`. The hydrator may fill only missing title, authors, year, and paper URL fields; it must not overwrite verified venue, code URL, caveat, or contribution fields.

## Review Checklist

- [ ] Every changed factual field has a primary source.
- [ ] JSON validates and no ID, arXiv ID, or normalized title is duplicated.
- [ ] URLs use `https://` or `http://` and resolve to the intended resource.
- [ ] CMU alignment and Acc-2/F1 protocols are explicit.
- [ ] MABSA and MASC are not mixed.
- [ ] Seeds and aggregation are either stated, or explicitly marked **not reported**.
- [ ] New BibTeX keys are unique and braces are balanced.
- [ ] Generated README, category pages, stats, and reading path are current.
- [ ] No temporary files, API dumps, or unverified staging records are committed.

## Aplus 云组会 Credit and Authorship Boundary

A reading session or implementation contribution can be credited in the repository's contributor history. Include the session date in the optional form field and tag the verifier in the PR description when applicable.

**Repository contribution does not imply co-authorship of a separate academic paper.** Authorship on research publications follows the norms and decisions of that publication's authors and institution, not this repository's contribution process.

## Security and Conduct

Do not include secrets, private datasets, or copyrighted full texts you are not allowed to redistribute. Report conduct concerns privately to the maintainers through the repository's moderation channels. See `CODE_OF_CONDUCT.md`.

## Pass 2 Priorities

The open audit list is maintained in [`docs/pass2-wanted.md`](docs/pass2-wanted.md). Complete aligned CMU tables, unretrieved dataset metadata, and missing TTA/continual-learning `AIA/BWT` rows are especially welcome.
