# SEO Outreach and Backlink Log

Updated: 2026-12-24

The goal is relevant, editorial discovery rather than bulk link placement. No paid links, link
farms, automated comments, or invented citations are used or recommended.

## Completed placements and discovery surfaces

- The GitHub repository homepage now points to the published site.
- The repository description and 16 GitHub topics identify CMU-MOSI, CMU-MOSEI, CH-SIMS,
  missing-modality, test-time adaptation, MABSA, and related research areas.
- The README and every rendered website page link prominently to the repository with a clear
  invitation to star it.
- The site is verified in Google Search Console. `sitemap.xml` and `sitemap-index.xml` are
  submitted, and priority indexing was requested for the homepage plus the CMU-MOSI/MOSEI,
  missing-modality, CH-SIMS, and MABSA guides.
- On 2026-12-24, URL Inspection confirmed that the CH-SIMS guide is on Google and that the
  live sitemap XML is available to Google. The sitemap report still showed a stale
  `Couldn't fetch` state at the last check; no sitemap record was deleted or re-added because
  Google's live fetch succeeded.
- On 2026-12-24, live URL Inspection reported the homepage as `URL is on Google`, and a
  `site:mmac-framework.github.io/Awesome-MLLM-MSA/` Google search returned the homepage plus
  protocol, MABSA, missing-modality, and CMU-MOSI/MOSEI guide pages.
- A manual Google check from Singapore on 2026-12-24 returned
  `https://mmac-framework.github.io/Awesome-MLLM-MSA/leaderboards/` as the first organic Web
  result for `multimodal sentiment analysis benchmark leaderboard`. Because results are
  personalized and volatile, this is recorded as an observed discovery signal, not a ranking
  guarantee.
- Search Console ownership is retained through the HTML verification file
  `googlef854b2e830983ba9.html`, copied into every production build.

## Current editorial PRs

| Upstream project | Submission | Verified state on 2026-12-24 | Contribution scope |
| --- | --- | --- | --- |
| `thuiar/AWESOME-MSA` | [PR #3](https://github.com/thuiar/AWESOME-MSA/pull/3) | Open, mergeable, no review yet | Related-successor entry in an existing related-repositories section |
| `laugustyniak/awesome-sentiment-analysis` | [PR #25](https://github.com/laugustyniak/awesome-sentiment-analysis/pull/25) | Open, mergeable, no review yet | Protocol-audited research index in an existing resources section |
| `yuntaoshou/Awesome-Emotion-Reasoning` | [PR #4](https://github.com/yuntaoshou/Awesome-Emotion-Reasoning/pull/4) | Open, mergeable, no review yet | Relevant related-research resource entry |
| `jmhmaxsat/Awesome-Multimodal-Affective-Computing` | [PR #1](https://github.com/jmhmaxsat/Awesome-Multimodal-Affective-Computing/pull/1) | Open, mergeable, no review yet | Relevant multimodal-affective-computing resource entry |
| `donghao51/awesome-multimodal-adaptation` | [PR #7](https://github.com/donghao51/Awesome-Multimodal-Adaptation/pull/7) | Open, mergeable, no review yet | Related-resource entry in the existing resource-introduction area |
| `Yasen03/awesome-affective-computing` | [PR #5](https://github.com/Yasen03/awesome-affective-computing/pull/5) | Open, mergeable, no review yet | Related-work entry in an existing Related Works section |

A link is not claimed as a live backlink until an upstream maintainer merges it.

## Verified future opportunities

These are relevant, active repositories with a clear contribution surface. They should be
approached only when there is a substantive contribution or a relevant section to update.

| Repository | Verified audience signal | Appropriate approach |
| --- | --- | --- |
| [pliang279/awesome-multimodal-ml](https://github.com/pliang279/awesome-multimodal-ml) | 6,959+ stars; active; the author explicitly welcomes corrections and missing resources | Send a focused suggestion for a related-resource entry; do not rewrite the paper taxonomy. |
| [Eurus-Holmes/Awesome-Multimodal-Research](https://github.com/Eurus-Holmes/Awesome-Multimodal-Research) | 1,413+ stars; active; README explicitly welcomes pull requests | Propose a narrowly scoped related-list entry, not a site-wide promotional edit. |
| [xiamx/awesome-sentiment-analysis](https://github.com/xiamx/awesome-sentiment-analysis) | 935+ stars; active; README defines a pull-request process | Wait for a more exact text-sentiment resource fit; the current project is primarily multimodal. |
| [yuntaoshou/Awesome-Emotion-Reasoning](https://github.com/yuntaoshou/Awesome-Emotion-Reasoning) | 100+ stars; active; README welcomes relevant papers and code | Consider only if the contribution adds a genuinely useful survey/resource entry. |

Counts are not ranking claims; they are audit-time discovery signals from the public GitHub API.

## Contribution wording

Use a factual, maintainer-first note:

> This is a maintained successor to `thuiar/AWESOME-MSA`, focused on source-audited
> LLM/MLLM-era MSA papers, protocol-separated leaderboards, datasets, evaluation guides, and
> machine-readable metadata. The submission is intentionally limited to the repository's
> existing related-resource section. If it does not fit, please ignore or close it.

Do not claim rankings, endorsements, acceptance, or traffic that cannot be verified.

## Guardrails

- One relevant upstream PR is preferable to many low-quality placements.
- Never ask for exact-match anchor text.
- Do not submit to unrelated link lists or leave repetitive issue comments.
- Re-check that a target repository is active, relevant, and has an existing contribution path
  before proposing a change.
- Treat external acceptance as outside project control. Record the PR or issue URL and wait for
  maintainer review.
