` tag and MUST NOT repeat the entire Pass 1 report.

Also check Rule 5 of Mode 2:
"Determine whether the user's query is an obvious follow-up or a non-obvious passthrough:
- Obvious follow-up (Do NOT offer research): ...
- Non-obvious passthrough (DO offer research): The user asks about new topics, new questions, or broader extensions that were NOT already covered in depth in the report (which would benefit from fresh, comprehensive research). In these cases, answer the question as best as you can based on the available context, and attach the following question on a new line at the very end of your response:
'Would you like me to do a more in-depth research instead and propose a research plan?'"

Wait—should we offer in-depth research here? Let's think carefully. The user asked for Pass 2 targeted completion, covering exact experiment tables, truncated paper metadata, missing papers, missing dataset metadata, missing-modality/continual protocols & metrics, and 2027 CFPs. Notice our available research notes actually DO contain lots of new snippets specifically fetched for Pass 2! However, many specific items (like exact `Aligned` tables, `MulCoT-RD` rows, exact `Emotion-LLaMAv2` full authors, exact `MELD` train/dev/test counts, exact `AIA/BWT` metrics, etc.) are still partially missing/truncated in the research notes, AND the user literally asked "继续搜索" to run a fresh deep Pass 2 sweep! Wait: let's check whether the prompt considers this an obvious follow-up or a non-obvious passthrough.
In fact, at the end of Pass 1 report, the report itself literally said: "紧接着建议开展一轮 **Pass 2 原文表格精读补采**...". So doing Pass 2 is directly continuing the report's recommended next step, OR is it asking for new data beyond what's in the report? Wait: rule says "The user asks about new topics, new questions, or broader extensions that were NOT already covered in depth in the report (which would benefit from fresh, comprehensive research)." Here, the user explicitly pasted a huge structured Pass 2 research prompt asking to pull primary PDFs, full tables, exact metrics, new papers, datasets, and 2027 CFPs—many of which are STILL missing or partially missing from the snippets we have! Adding "Would you like me to do a more in-depth research instead and propose a research plan?" (Wait—English or Chinese? Let's check: the rule gives the exact English string, let's check carefully: "attach the following question on a new line at the very end of your response: "Would you like me to do a more in-depth research instead and propose a research plan?"" — usually keeping the exact sentence works, or should we decide whether it's obvious follow-up vs non-obvious passthrough? Wait: "Pass 2" asking for 4 massive new tasks including `2027 CFPs`, `MELD/IEMOCAP/OV-MERD/MMSD2.0`, `AffectGPT/OneEmo/Nano-EmoX/MISA/ALMT`, `MGSI` Table 2, `HCG-MoE/SemMSA` tables — those are specific new data acquisitions not covered in Pass 1! So yes, offering more in-depth research at the end is actually super helpful AND faithful to rule 5—Wait, let's double check if rule 5 applies strictly. "Would you like me to do a more in-depth research instead and propose a research plan?" Actually, look at the user asking "继续搜索" with a complete new research prompt! In deep research follow-up workflows, a query that asks for substantial new deep research beyond what the current snippets cover ("继续搜索" / a brand new Pass 2 prompt requesting exact PDF extractions that remain incomplete) fits non-obvious passthrough ("broader extensions that were NOT already covered in depth in the report (which would benefit from fresh, comprehensive research)"). Let's include that exact line on a new line at the very end.

Now, let's do an exhaustive, 100% rigorous, zero-hallucination audit of every SINGLE snippet provided in the research notes! We must NEVER fabricate, guess, interpolate, or invent ANY number, author, year, venue, URL, arXiv ID, seed count, or metric! Every single claim must be grounded directly in the provided research notes, with exact `[cite: source_id]` citations (and NEVER placing citations inside fenced code blocks ` ```...``` `!).

WAIT A SECOND! Remember that critical rule in General Guidelines:
> **Citation Format:** Citations must strictly follow the `[cite: source_id]` format (e.g., or). NEVER place citations inside fenced code blocks (```...```); citations must only appear in regular prose outside of code blocks.

Keep all `[cite: X]` strictly OUTSIDE of fenced code blocks (in Markdown prose/tables/bullet lists before or after the JSON / BibTeX blocks). And keep JSON valid (no trailing commas, no comments, valid JSON syntax!).

Let's also check LaTeX formatting rules:
> Use LaTeX formatting strictly for all mathematical and scientific equations (including mathematical formulas, greek letters, chemical reactions, complex scientific notation, etc). However, NEVER use LaTeX for simple numbers, ranges, currency, measurement units, simple incline chemical formulas, citations, tables or table contents. NEVER use unicode characters for mathematical notation. Ensure that all latex, when used, is enclosed using '$' or '$$' delimiters without any whitespace between the delimiters and the LaTeX expressions.

Wait: no unicode mathematical characters in prose (e.g. avoid `↓`, `↑`, `η`, `±`, `√`, `∈`, `−`, `≥`, `≤`? Wait: in tables, we shouldn't use LaTeX inside tables either, and in prose use LaTeX for greek letters like `$\eta$`, `$\kappa$`, `$\sqrt{128}$`, `$\pm$` if math, or plain text like `plus/minus` / `>=` / `<=` / `(higher better)` / `(lower better)` in tables). Let's be super clean: in tables use `(higher)`/`(lower)` or `+/-` and avoid raw unicode math symbols just to stay safe with the rule.

Let's also check Table Formatting:
> If creating a table, use only single spaces between cell content and pipe (`|`) separators. Do not pretty-print tables.
e.g. `| col1 | col2 |` and `| --- | --- |`.

Now let's carefully catalog ALL new & verified information in our research notes for **Task 1, Task 2, Task 3, Task 4**, verifying every single digit, ID, author, venue, and URL against the exact snippets!

---

### DETAILED INVENTORY FROM RESEARCH NOTES

#### **TASK 1: Leaderboards (Strict Protocol Separation)**

Let's check every snippet that gives actual experiment table numbers!

1. **Snippet** — `https://arxiv.org/html/2612.29280v1` (Table 1, HCG-MoE paper! Notice Section 4.1 explicitly defines protocol!):
   - **Alignment & Features**: **Unaligned** `CMU-MOSI`, `CMU-MOSEI`, and `CH-SIMS`; features: `BERT` (`BERT-base-uncased` for MOSI/MOSEI, `BERT-base-Chinese` for CH-SIMS), `librosa` (audio), `OpenFace` (visual).
   - **Has-0 / Non-0 definition**: Explicitly stated! `"Has0 groups zero scores with positive scores. Non0 excludes examples with zero labels and counts scores above zero as positive."` And `Acc-2` / `F1` are `Has0/Non0`!
   - **Seed count**: `Not Stated` in snippet.
   - **Origin tags**: `*` indicates results obtained from [24]; `†` indicates results reproduced under the same settings; all other baseline entries follow the original papers.
   - **Table 1 — CMU-MOSI (Unaligned, BERT/librosa/OpenFace, Has0/Non0)**:
     - `TFN *`: MAE `0.947`, Corr `0.673`, Acc-2 `77.99/79.08`, Acc-5 `null` (`-`), Acc-7 `34.46`, F1 `77.95/79.11`
     - `LMF *`: MAE `0.950`, Corr `0.651`, Acc-2 `77.90/79.18`, Acc-5 `null` (`-`), Acc-7 `33.82`, F1 `77.80/79.15`
     - `MulT *`: MAE `0.880`, Corr `0.702`, Acc-2 `79.71/80.98`, Acc-5 `42.68`, Acc-7 `36.91`, F1 `79.63/80.95`
     - `MISA *`: MAE `0.777`, Corr `0.778`, Acc-2 `81.84/83.54`, Acc-5 `47.08`, Acc-7 `41.37`, F1 `81.82/83.58`
     - `Self-MM †`: MAE `0.708`, Corr `0.796`, Acc-2 `83.44/85.46`, Acc-5 `53.47`, Acc-7 `46.67`, F1 `83.36/85.43`
     - `ALMT †`: MAE `0.738`, Corr `0.776`, Acc-2 `83.24/85.37`, Acc-5 `50.29`, Acc-7 `44.75`, F1 `83.41/85.46`
     - `EUAR`: MAE `0.711`, Corr `0.789`, Acc-2 `83.24/84.58`, Acc-5 `null`, Acc-7 `48.18`, F1 `84.22/84.58`
     - `DIB`: MAE `0.715`, Corr `0.800`, Acc-2 `null/85.60`, Acc-5 `null`, Acc-7 `47.40`, F1 `null/85.60`
     - `DashFusion`: MAE `0.709`, Corr `0.796`, Acc-2 `84.26/85.82`, Acc-5 `null`, Acc-7 `45.63`, F1 `84.17/85.78`
     - `DLF`: MAE `0.731`, Corr `0.781`, Acc-2 `null/85.06`, Acc-5 `52.33`, Acc-7 `47.08`, F1 `null/85.04`
     - `SMCIR`: MAE `0.696`, Corr `0.804`, Acc-2 `83.15/84.82`, Acc-5 `null`, Acc-7 `null`, F1 `83.12/84.80`
     - `FUSE-Net`: MAE `0.688`, Corr `0.798`, Acc-2 `83.53/85.83`, Acc-5 `null`, Acc-7 `49.27`, F1 `83.75/85.96`
     - `HCG-MoE`: MAE `0.687`, Corr `0.805`, Acc-2 `83.67/86.08`, Acc-5 `56.85`, Acc-7 `49.91`, F1 `83.49/85.81`
   - **Table 1 — CMU-MOSEI (Unaligned, BERT/librosa/OpenFace, Has0/Non0)**:
     - `TFN *`: MAE `0.572`, Corr `0.714`, Acc-2 `78.50/81.89`, Acc-5 `null`, Acc-7 `51.60`, F1 `78.96/81.74`
     - `LMF *`: MAE `0.575`, Corr `0.716`, Acc-2 `80.54/83.48`, Acc-5 `null`, Acc-7 `51.59`, F1 `80.94/83.36`
     - `MulT *`: MAE `0.559`, Corr `0.733`, Acc-2 `81.15/84.63`, Acc-5 `54.18`, Acc-7 `52.84`, F1 `81.56/84.52`
     - `MISA *`: MAE `0.557`, Corr `0.751`, Acc-2 `80.67/84.67`, Acc-5 `53.63`, Acc-7 `52.05`, F1 `81.12/84.66`
     - `Self-MM †`: MAE `0.535`, Corr `0.761`, Acc-2 `82.09/84.76`, Acc-5 `53.54`, Acc-7 `53.65`, F1 `82.43/84.67`
     - `ALMT †`: MAE `0.534`, Corr `0.771`, Acc-2 `82.34/85.94`, Acc-5 `55.05`, Acc-7 `53.32`, F1 `81.85/85.93`
     - `EUAR`: MAE `0.596`, Corr `0.785`, Acc-2 `82.20/85.64`, Acc-5 `null`, Acc-7 `51.07`, F1 `82.02/85.46`
     - `DIB`: MAE `0.588`, Corr `0.790`, Acc-2 `null/86.00`, Acc-5 `null`, Acc-7 `53.50`, F1 `null/86.00`
     - `DashFusion`: MAE `0.524`, Corr `0.784`, Acc-2 `82.27/86.30`, Acc-5 `null`, Acc-7 `53.12`, F1 `82.70/86.24`
     - `DLF`: MAE `0.536`, Corr `0.764`, Acc-2 `null/85.42`, Acc-5 `55.70`, Acc-7 `53.90`, F1 `null/85.27`
     - `SMCIR`: MAE `0.523`, Corr `0.777`, Acc-2 `83.34/86.35`, Acc-5 `null`, Acc-7 `null`, F1 `83.76/86.35`
     - `FUSE-Net`: MAE `0.527`, Corr `0.772`, Acc-2 `84.52/85.88`, Acc-5 `null`, Acc-7 `54.32`, F1 `84.50/86.14`
     - `HCG-MoE`: MAE `0.520`, Corr `0.776`, Acc-2 `83.95/86.42`, Acc-5 `55.91`, Acc-7 `54.54`, F1 `84.04/86.50`
   - Wait—double check every single number in! Yes, all exact! Also note: `Self-MM †` and `ALMT †` reproduced under identical settings (`RTX 3090, AdamW, up to 100 epochs, batch size 64, wd 1e-4, lr 2e-5 BERT / 1e-4 other, hidden 128, dropout 0.3`). This is HUGE gold-standard data for `cmu_mosi_unaligned` and `cmu_mosei_unaligned`!

2. **Snippet** — `https://arxiv.org/pdf/2608.16201` (MGSI, Table 2 — **CH-SIMS & CH-SIMSv2**, updated Aug 17, 2026!):
   - Protocol caveats explicitly stated: `Has-0/Non-0` splits = `Not Stated` (`null`); `Aligned/Unaligned` = `Not Stated` (`null`); `Seed count` = `Not Stated` (`null`). (Earlier snippet confirms `d=4096`, `da=74`, `dv=35`, AdamW, mixed precision, 30 epochs for MOSI/SIMS/SIMS-V2, 80 for MOSEI/4th?, lr `5e-5`.)
   - **Table 2 — CH-SIMS**:
     - `TFN`: Acc-2 `78.38`, F1 `78.62`, Acc-5 `39.30`, MAE `0.432`
     - `LMF`: Acc-2 `77.77`, F1 `77.88`, Acc-5 `40.53`, MAE `0.441`
     - `MulT`: Acc-2 `78.56`, F1 `79.66`, Acc-5 `37.94`, MAE `0.453`
     - `Self-MM`: Acc-2 `80.04`, F1 `80.44`, Acc-5 `41.53`, MAE `0.425`
     - `TETFN`: Acc-2 `81.18`, F1 `80.24`, Acc-5 `41.79`, MAE `0.420`
     - `CENet`: Acc-2 `77.90`, F1 `77.53`, Acc-5 `33.92`, MAE `0.471`
     - `Qwen2.5-7B` (frozen direct prompting): Acc-2 `76.59`, F1 `77.23`, Acc-5 `41.14`, MAE `0.474`
     - `Qwen2.5-7B + MSE-Adapter`: Acc-2 `79.26`, F1 `77.22`, Acc-5 `44.90`, MAE `0.393`
     - `Qwen2.5-7B + MGSI`: Acc-2 `81.93`, F1 `81.26`, Acc-5 `48.14`, MAE `0.377`
     - `ChatGLM3-6B` (frozen direct prompting): Acc-2 `75.93`, F1 `72.63`, Acc-5 `33.05`, MAE `0.471`
     - `ChatGLM3-6B + MSE-Adapter`: Acc-2 `79.30`, F1 `76.95`, Acc-5 `42.23`, MAE `0.390`
     - `ChatGLM3-6B + MGSI`: Acc-2 `82.67`, F1 `81.81`, Acc-5 `46.92`, MAE `0.359`
   - **Table 2 — CH-SIMSv2**:
     - `TFN`: Acc-2 `80.14`, F1 `80.14`, Acc-5 `52.55`, MAE `0.303`
     - `LMF`: Acc-2 `74.18`, F1 `73.88`, Acc-5 `47.79`, MAE `0.367`
     - `MulT`: Acc-2 `80.68`, F1 `80.73`, Acc-5 `54.81`, MAE `0.291`
     - `Self-MM`: Acc-2 `79.69`, F1 `79.76`, Acc-5 `52.77`, MAE `0.311`
     - `TETFN`: Acc-2 `79.73`, F1 `79.81`, Acc-5 `54.47`, MAE `0.310`
     - `CENet`: Acc-2 `79.56`, F1 `79.63`, Acc-5 `53.04`, MAE `0.310`
     - `Qwen2.5-7B`: Acc-2 `78.63`, F1 `78.72`, Acc-5 `41.59`, MAE `0.396`
     - `Qwen2.5-7B + MSE-Adapter`: Acc-2 `80.81`, F1 `80.59`, Acc-5 `55.57`, MAE `0.293`
     - `Qwen2.5-7B + MGSI`: Acc-2 `81.53`, F1 `81.34`, Acc-5 `59.26`, MAE `0.286`
     - `ChatGLM3-6B`: Acc-2 `73.31`, F1 `67.70`, Acc-5 `44.49`, MAE `0.370`
     - `ChatGLM3-6B + MSE-Adapter`: Acc-2 `81.39`, F1 `81.10`, Acc-5 `52.49`, MAE `0.304`
     - `ChatGLM3-6B + MGSI`: Acc-2 `83.37`, F1 `83.23`, Acc-5 `61.49`, MAE `0.267`
   - **Table 1 (MOSI & MOSEI)** in: truncated in source! Only prose notes: vs direct `ChatGLM3-6B` prompting, `MGSI` improves `Acc-2` by `25.88` pts on MOSI and `27.46` pts on MOSEI, reduces `MAE` by `0.406` on MOSI and `0.279` on MOSEI. Fragment (do NOT label Has-0/Non-0 or backbone since unconfirmed!): `89.60*,† 89.57*,† 49.15* 0.603* 82.72 83.00 54.69* 0.509` (note: we should explicitly mark Table 1 as truncated / partial fragment in Markdown verification notes rather than putting unverified fragment into clean leaderboard rows!).

3. **Snippet** — `https://arxiv.org/html/2510.20256` (UMC paper! Note the version caveat from Pass 1: v1 HTML was CMC, unversioned HTML is UMC — check carefully!):
   - Also check **** on `https://arxiv.org/html/2510.20256`: metrics are explicitly `Acc-7, Acc-5, neutral-excluded Acc-2 (Non-0), weighted F1, MAE, and Corr` on CMU-MOSI and CMU-MOSEI! Alignment: `Not Stated` in snippets (don't assume Unaligned or Aligned, keep `alignment: "Not Stated"`!).
   - **UMC** full results (Table 1; individual baseline rows unavailable in snippet):
     - `CMU-MOSI`: Acc-7 `47.81`, Acc-5 `55.10`, Acc-2 (Non-0) `86.59`, F1 (Weighted) `86.52`, MAE `0.7067`, Corr `0.8074`
     - `CMU-MOSEI`: Acc-7 `54.73`, Acc-5 `56.58`, Acc-2 (Non-0) `86.10`, F1 (Weighted) `86.05`, MAE `0.5248`, Corr `0.7761`
     - `CH-SIMS`: Acc-5 `50.11`, Acc-3 `74.18`, Acc-2 `85.78`, F1 `85.35`, MAE `0.3632`, Corr `0.7052`
     - `CH-SIMSv2`: Acc-5 `58.90`, Acc-3 `77.27`, Acc-2 `85.20`, F1 `85.17`, MAE `0.2627`, Corr `0.7878`
   - Note: shows Table 1 cites DLF (Wang et al., 2025) for MOSI/MOSEI and MMSA repo (Mao et al., 2022) for CH-SIMS/v2. Also notes UMC exceeds DLF by 1.53% in MOSI Acc-2 (`86.59 - 1.53 = 85.06`, matching!), Self-MM by 0.53% in MOSEI Acc-7, raises CH-SIMS Acc-3 from `65.86%` to `74.18%`, CH-SIMSv2 Acc-5 from `54.81%` to `58.90%`.

4. **Snippet** — `https://arxiv.org/html/2609.30238v1` / `v2` (**SemMSA** — **CRITICAL**: This table is under **intra-modal missingness**! Do NOT mix it with complete-modality leaderboards! Put it in a separate `missingness_table` section in `leaderboards_patch.json` and Task 4!):
   - Let's verify: snippet says `"In particular, intra-modal missingness, where partial tokens, frames, or acoustic segments are corrupted within each modality..."` and `Table_title: Missingness Settings and Evaluation Metrics`. Notice `MISA` on MOSI has Acc-2 `70.33/71.49`, MAE `1.085` (identical to missing-modality table from EBMC!).
   - **CMU-MOSI (Missing Modality / Intra-modal Missingness — `SemMSA` `arXiv:2609.30238v1/v2`)**:
     - `Acc-2` and `F1`: sequential `Has-0 / Non-0` (`negative/non-negative` and `negative/positive`)!
     - `MISA`: Acc-2 `70.33/71.49`, F1 `70.00/71.28`, Acc-5 `33.08`, Acc-7 `29.85`, MAE `1.085`, Corr `0.524`
     - `Self-MM`: Acc-2 `69.26/70.51`, F1 `67.54/66.60`, Acc-5 `34.67`, Acc-7 `29.55`, MAE `1.070`, Corr `0.512`
     - `MMIM`: Acc-2 `67.06/69.14`, F1 `64.04/66.65`, Acc-5 `33.77`, Acc-7 `31.30`, MAE `1.077`, Corr `0.507`
     - `TETFN`: Acc-2 `67.68/69.76`, F1 `63.29/65.69`, Acc-5 `34.34`, Acc-7 `30.30`, MAE `1.087`, Corr `0.507`
     - `TFR-Net`: Acc-2 `66.35/68.15`, F1 `60.06/61.73`, Acc-5 `34.67`, Acc-7 `29.54`, MAE `1.200`, Corr `0.459`
     - `ALMT`: Acc-2 `68.39/70.40`, F1 `71.80/72.57`, Acc-5 `33.42`, Acc-7 `30.30`, MAE `1.083`, Corr `0.498`
     - `LNLN`: Acc-2 `70.94/72.55`, F1 `71.25/72.73`, Acc-5 `38.27`, Acc-7 `34.26`, MAE `1.046`, Corr `0.527`
     - `P-RMF`: Acc-2 `71.53/72.81`, F1 `71.69/72.93`, Acc-5 `38.50`, Acc-7 `34.19`, MAE `1.038`, Corr `0.525`
     - `TF-Mamba`: Acc-2 `73.46/72.54`, F1 `73.59/72.57`, Acc-5 `37.74`, Acc-7 `33.95`, MAE `1.035`, Corr `0.548`
     - `SemMSA`: Acc-2 `74.36/73.91`, F1 `74.18/73.82`, Acc-5 `40.93`, Acc-7 `36.49`, MAE `1.011`, Corr `0.550`
   - **CMU-MOSEI (Missing Modality / Intra-modal Missingness — `SemMSA` `arXiv:2609.30238v1/v2`)**:
     - `MISA`: Acc-2 `75.82/71.27`, F1 `68.73/63.85`, Acc-5 `39.39`, Acc-7 `40.84`, MAE `0.780`, Corr `0.503`
     - `Self-MM`: Acc-2 `77.42/73.89`, F1 `72.31/68.92`, Acc-5 `45.38`, Acc-7 `44.70`, MAE `0.695`, Corr `0.498`
     - `MMIM`: Acc-2 `75.89/73.32`, F1 `70.32/68.72`, Acc-5 `41.74`, Acc-7 `40.75`, MAE `0.739`, Corr `0.489`
     - `TETFN`: all `null` (`-`)
     - `TFR-Net`: Acc-2 `77.23/73.62`, F1 `71.99/68.80`, Acc-5 `34.67`, Acc-7 `46.83`, MAE `0.697`, Corr `0.489`
     - `ALMT`: Acc-2 `77.54/76.64`, F1 `78.03/77.14`, Acc-5 `41.64`, Acc-7 `40.92`, MAE `0.674`, Corr `0.481`
     - `LNLN`: Acc-2 `78.19/76.30`, F1 `79.95/77.77`, Acc-5 `46.17`, Acc-7 `45.42`, MAE `0.692`, Corr `0.530`
     - `P-RMF`: Acc-2 `78.83/78.14`, F1 `80.39/79.33`, Acc-5 `45.87`, Acc-7 `44.63`, MAE `0.658`, Corr `0.589`
     - `TF-Mamba`: Acc-2 `77.34/77.61`, F1 `77.18/77.43`, Acc-5 `46.64`, Acc-7 `45.66`, MAE `0.673`, Corr `0.578`
     - `SemMSA`: Acc-2 `79.61/79.38`, F1 `80.62/79.87`, Acc-5 `48.12`, Acc-7 `47.06`, MAE `0.648`, Corr `0.601`
   - **CH-SIMS (Missing Modality / Intra-modal Missingness — `SemMSA` `arXiv:2609.30238v1/v2`)**:
     - `MISA`: Acc-2 `72.71`, F1 `66.30`, Acc-3 `56.87`, Acc-5 `31.53`, MAE `0.539`, Corr `0.348`
     - `Self-MM`: Acc-2 `72.81`, F1 `68.43`, Acc-3 `56.75`, Acc-5 `32.28`, MAE `0.508`, Corr `0.376`
     - `MMIM`: Acc-2 `69.86`, F1 `66.21`, Acc-3 `56.76`, Acc-5 `31.81`, MAE `0.544`, Corr `0.339`
     - `TETFN`: Acc-2 `73.58`, F1 `68.67`, Acc-3 `56.91`, Acc-5 `33.42`, MAE `0.505`, Corr `0.387`
     - `TFR-Net`: Acc-2 `68.13`, F1 `58.70`, Acc-3 `52.89`, Acc-5 `26.52`, MAE `0.661`, Corr `0.169`
     - `ALMT`: Acc-2 `71.85`, F1 `76.21`, Acc-3 `56.47`, Acc-5 `34.16`, MAE `0.509`, Corr `0.372`
     - `LNLN`: Acc-2 `73.15`, F1 `69.18`, Acc-3 `57.32`, Acc-5 `34.68`, MAE `0.515`, Corr `0.387`
     - `P-RMF`: Acc-2 `73.64`, F1 `74.65`, Acc-3 `54.75`, Acc-5 `34.83`, MAE `0.500`, Corr `0.414`
     - `TF-Mamba`: Acc-2 `74.68`, F1 `72.20`, Acc-3 `55.51`, Acc-5 `34.46`, MAE `0.512`, Corr `0.386`
     - `SemMSA`: Acc-2 `75.46`, F1 `77.50`, Acc-3 `58.84`, Acc-5 `35.68`, MAE `0.474`, Corr `0.501`
   - Note: `SemMSA` (`arXiv:2609.30238v1/v2`) is awesome! Look also at (`EBMC` `arXiv:2604.12518v2`):
     - Under **complete inputs** (`Tab. 1`), it gives **`Self-MM` (`♢`)**:
       - MOSI: Acc-2 `82.54/84.77`, F1 `84.42/85.95`, Acc-7 `45.79`, Corr `0.795`, MAE `0.712`
       - MOSEI: Acc-2 `82.68/84.96`, F1 `82.95/84.93`, Acc-7 `53.46`, Corr `0.767`, MAE `0.529`
     - Under **complete inputs** (`Tab. 1`), it also gives **`MulT` (`♡`)**:
       - MOSI: Acc-2 `79.51/80.47`, F1 `79.46/80.49`, Acc-7 `36.74`, Corr `0.667`, MAE `0.892`
       - MOSEI: Acc-2 `81.10/83.63`, F1 `81.05/83.46`, Acc-7 `52.34`, Corr `0.605`, MAE `0.671`
     - (That fills in the Corr and MAE columns for MulT in EBMC Table 1 that Pass 1 lacked! And confirms `MISA` and `Self-MM` missing-modality rows in EBMC match `SemMSA` verbatim! Note: alignment and exact `η` rate are `Not Stated` in the excerpts!)

5. **Snippet** — `SCEF` (`IEEE TAFFC`, `https://www.computer.org/csdl/journal/ta/5555/01/11662382/2j8uBwHbMf6`):
   - `CMU-MOSI`: Acc-2 `90.85%` (Has0/Non0 & alignment `Not Stated`)
   - `CH-SIMS`: Acc-2 `83.00%` (`Not Stated`)

6. **Snippet** — `MPID` (`COLING 2025`, `https://aclanthology.org/2025.coling-main.291.pdf`):
   - `CH-SIMS` (context suggests CH-SIMS since MAE `0.421` and Acc-5 `44.21%`, though table excerpt truncated before header): Acc-5 `44.21%`, MAE `0.421` — mark dataset `Not Stated` / ambiguous in excerpt so we don't guess! Actually better to skip ambiguous cell in JSON or note explicitly as caveat.

7. **Snippet** — `MulCoT-RD` (`arXiv:2508.05234v2`):
   - Explicit check returned: `"The information you have requested is unavailable in the document."` — i.e., **Emotion-LLaMA and MulCoT-RD rows in Table 4.3.1 could NOT be verified** from the fetched HTML snapshot! Report explicitly as `null` / unavailable!

8. **Snippet** — `SentiLLM` (`arXiv:2607.27790` via bytez mirror):
   - Blocked (`not able to access website`). So `Table 1` / `Table 2` full rows remain `null` / unavailable!

9. **Other missing Task 1 models** (`CMU-MOSI Aligned`, `CMU-MOSEI Aligned`, `MSE-Adapter` MOSI/MOSEI exact rows, `Prototype-as-Prompt`, `MSA-Thinker`, `U-ACS`, `Beyond Generative Decoding`, `LLM-Harmony`, `CMPL`, `RCAP`, `UCEA`, `MoLAN`, `FINE`, `ConFEDE`, `MSAmba` exact numbers):
   - Let's check snippets for `MSE-Adapter`:
     - Notice! reveal MSE-Adapter's **ACTUAL 4 datasets** are **`MOSEI`, `MELD`, `SIMS-V2`, and `CHERMA`** (NOT MOSI/SIMS v1! Pass 1 had incorrectly guessed MOSI/CH-SIMS in its JSON—let's explicitly flag this correction!!).
     - Trainable parameters: approx `2.6M to 2.8M` upon 6/7B backbones.
     - Exact numbers for `MSE-Adapter` on `CH-SIMS` and `CH-SIMSv2` (from `MGSI` Table 2) are NOW verified and captured above!
     - `MOSEI`, `MELD`, `CHERMA` rows in MSE-Adapter original paper remain unretrieved (`null`).
   - Check `MSAmba`: Only relative deltas printed (`+1.00%` Acc-2 and `+0.80%` F1 vs ALMT on CMU-MOSEI; `+0.24%` Acc-7 vs ALMT on CH-SIMS? Actually says Tab. 3, ~half ALMT's params). No raw scores.
   - Check `SentiLLM`: MOSI Acc-2 `89.02%` (vs `MSE-ChatGLM3-6B` by `+0.97%`, implying `MSE-ChatGLM3-6B` = `88.05%` — wait: DO NOT interpolate/derive `88.05%` into JSON! Rule says never interpolate; only mention prose claim if helpful, or keep strictly `null` for `MSE-ChatGLM3-6B` MOSI!). MOSI Acc-7 `48.68%` (already in Pass 1).
   - Check `OneEmo`: Fragment `0.1475 0.1813 0.2007 0.2218 0.5530 0.5663 0.5645 0.5879` without column headers — do NOT put unlabelled numbers into leaderboard!
   - Check `SemEval-2026 DimABSA`? Not in Task 1.

10. **Bonus verified benchmark table metadata in**:
    - Check (`https://aclanthology.org/2026.findings-emnlp.2095.pdf`): Table 4 explicitly names `"the unaligned MMSA-FET protocol"`.
    - Check (`COLING 2025`, MPID): 7-class interval boundaries explicitly printed: `[-3, -2)` highly negative, `[-2, -1)` negative, `[-1, 0)` weakly negative, `[0]` neutral, `(0, 1]` weakly positive, `(1, 2]` positive, `(2, 3]` highly positive.
    - Check (`HTRN`, `Entropy 2025, 27:834`): Standard splits printed!
      - `CMU-MOSI`: 2,199 clips, 93 vlogs, 89 speakers -> `1,284 train / 229 val / 686 test`
      - `CMU-MOSEI`: 23,453 clips, 1,000 speakers, 3,228 videos -> `16,326 train / 1,871 val / 4,659 test` (note: 16326+1871+4659 = 22,856! Classic MOSI/MOSEI discrepancy: raw 23,453 vs aligned/standard 22,856!)
      - `CH-SIMS`: 2,281 clips, 60 videos -> `1,368 train / 456 val / 457 test`

---

#### **TASK 2: Truncated Paper Metadata & Missing Seminal / New Papers**

Let's scan EVERY snippet for full titles, complete authors, venues, years, URLs, arXiv IDs, GitHub links, backbones, alignment, and new 2025–2026 Q3–Q4 papers!

Let's check **Pass 1 truncated entries** one by one:
1. **`AffectGPT`**:
   - Full title: `AffectGPT: A New Dataset, Model, and Benchmark for Emotion Understanding with Multimodal Large Language Models`
   - Authors: `Zheng Lian et al.`
   - Venue/Year: **ICML 2025 (Oral)**! (Confirmed by GitHub README and OpenReview `https://openreview.net/forum?id=xmbdACI0xu` and IJCAI 2026 survey!)
   - Code URL: **`https://github.com/zeroQiaoba/AffectGPT`** (Apache 2.0, non-commercial preview; hosts `EMER`, `OV-MER (ICML25)`, `AffectGPT (ICML25, Oral)`, `EmoPrefer (ICLR26)`, `AffectGPT-RL (NeurIPS26)`!)
   - arXiv ID: `null` (not printed in snippet)
2. **`AffectGPT-R1` / `AffectGPT-RL`**:
   - Title in: `Affectgpt-r1: Leveraging reinforcement learning...` (full subtitle truncated)
   - Authors: `Zheng Lian, Fan Zhang, Yazhou Zhang, Jianhua Tao, et al.`
   - Venue/Year: `AffectGPT-RL` listed as **NeurIPS 2026** in official GitHub README & Scholar Inbox URL (`Lian2026NeurIPS_AffectGPT_RL_Revealing_Roles`)! Also referred to as `AffectGPT-R1` (Lian et al., 2025c) in preprints/surveys.
   - Code URL: `https://github.com/zeroQiaoba/AffectGPT` (bundled repo!)
   - Contribution: Formulates EW-based (emotion-word) metrics as a non-differentiable reward function with policy-based RL (GRPO).
3. **`Emotion-LLaMAv2`**:
   - Full title: **`Emotion-LLaMAv2 and MMEVerse: A New Framework and Benchmark for Multimodal Emotion Understanding`**
   - arXiv ID / URL: **`2601.16449`**, `https://arxiv.org/html/2601.16449v2`
   - Code URL: **`https://github.com/ooochen-30/Emotion-LLaMA-v2`**
   - Year/Venue: `2026 / arXiv`
   - Architecture/Dataset: Conv-Attention pre-fusion + Modal Adapter + Perception-to-Cognition training framework; introduces **MMEVerse** unifying **12 datasets** (`MMEVerse-Train`, `MMEVerse-Bench`) with audio, objective visual clues, AUs, and emotion labels.
   - Authors: `null` (not printed in snippet).
4. **`Nano-EmoX`**:
   - Title (partial in): `Nano-EmoX: Unifying Multimodal Emotional Intelligence from Perception...` (full subtitle truncated)
   - Venue/Year: **CVPR 2026** (confirmed via GitHub topics)
   - arXiv ID / URL: **`2603.02123`**, `https://arxiv.org/html/2603.02123`
   - Code URL: **`https://github.com/waHAHJIAHAO/Nano-EmoX`**
   - Contribution: Staged learning across modality alignment, fusion, and multitask adaptation (emotion, intent, empathic interaction).
5. **`OneEmo`**:
   - Full title: **`OneEmo: A Unified Multimodal Reasoning Model for Emotion Perception, Understanding, and Interaction`**
   - Venue/Year: `2026 / arXiv (Aug 2026)`
   - arXiv ID / URL: **`2608.06013`**, `https://arxiv.org/html/2608.06013v1` (HF Papers: `https://huggingface.co/papers/2608.06013`)
   - Code URL: **`https://github.com/waHAHJIAHAO/OneEmo`**
   - Dataset/Method: `EmoWorld-130K`, `Emo-Chord` (off-policy cold start + expert trajectory auxiliary target during GRPO); covers sentiment analysis, basic/OV emotion, intent, sarcasm, humor, empathetic response, ESC.
6. **`EmoChat`**:
   - Full title: **`From Subtle Hints to Grand Expressions: Mastering Fine-grained Emotions with Dynamic Multimodal Analysis`**
   - Venue/Year: **ACM MM 2025**
   - Code/Paper URL: `null` (not printed in snippet).
7. **`Omni-Emotion`**:
   - Full title: **`Omni-Emotion: Extending Video MLLM with Detailed Face and Audio Modeling for Multimodal Emotion Analysis`**
   - Venue/Year: **arXiv (2025)**
   - arXiv ID / URL: **`2501.09502`**, `https://arxiv.org/html/2501.09502v1`
   - Non-text encoders: **Whisper-large-v3** audio encoder (16kHz, 128-ch mel, stride-3 pooling ~60ms/token, 2-linear projector) + general vision encoder + facial encoder.
   - Authors/Code URL: `null`.
8. **`MSE-Adapter` (MAJOR UPDATE & Pass 1 correction!)**:
   - arXiv ID / URL: **`2502.12478`**, `https://arxiv.org/pdf/2502.12478` (also AAAI OJS: `https://ojs.aaai.org/index.php/AAAI/article/view/34755/36910`!)
   - Code URL: **`https://github.com/AZYoung233/MSE-Adapter`**
   - Trainable params: ~**2.6M–2.8M** on 6B/7B backbones.
   - Components: two sLSTM modules, **Text-Guide-Mixer (TGM)**, **Multi-Scale Fusion (MSF)**, Projector.
   - **Datasets CORRECTION**: **`MOSEI`, `MELD`, `CH-SIMSv2` (SIMS-V2), `CHERMA`** (NOT MOSI/SIMS v1 as tentatively entered in Pass 1!).
9. **`SentiLLM` (`arXiv:2607.27790`)**:
   - Venue: `ACM MM 2026 (Accepted)`
   - Code URL: `https://github.com/especiallyW/SentiLLM` (already in Pass 1; full title/authors still blocked by bytez mirror).
10. **`LLM-Harmony`**:
    - Still only partial metadata (`Data Analysis and Knowledge Discovery, 2026, 10(9)`, DOI `10.11925/infotech.2096-3467.2025.0527`). Full title/authors/code still `null`.
11. **`EmotionHallucer`**:
    - Full title confirmed: `EmotionHallucer: Evaluating Emotion Hallucinations in Multimodal Large Language Models`
    - Venue/Year: `ICLR 2026` (code/GitHub/arXiv marked available in Awesome-Affective-Intelligence-in-MLLMs, exact URLs/authors not printed).
12. **`SemMSA`**:
    - Full title: `SemMSA: Latent Semantic-Aided Robust Multimodal Sentiment Analysis with Incomplete Data`
    - **NEW arXiv ID / URL**: **`2609.30238`**, `https://arxiv.org/html/2609.30238v2` (submitted Sep 2026!)
    - Code URL: **`https://github.com/peacelwh/SemMSA`** (from Pass 1 +)
    - Notice `peacelwh` is the same GitHub handle as `CoVeR` (`https://peacelwh.github.io/CoVeR/`)!
13. **`Light-MER`**:
    - Full title confirmed via: **`Do We Really Need Multimodal Emotion Language Models Larger Than 1B Parameters?`**
    - arXiv ID / URL: `2607.12787`, `https://arxiv.org/html/2607.12787v2` (GitHub marked available on list, exact URL not printed).
14. **`EaNet`**, **`MADSC`**, **`Symmetry 2026 (18(9):1467)`**, **`CENet`**, **`MEERA`**, **`QA-MoE`**, **`MIDAS`**, **`FSRF`**, **`MER-R1`**, **`Facial-R1`**, **`EmotionReasoner`**, **`ERV`**:
    - No new complete authors/URLs retrieved beyond Pass 1! We should state explicitly in verification notes that their full metadata remains `null` (not silently fabricated!).
    - Wait: check `MEERA`: subtitle `"MEERA: Multimodal experts for evidence routing and sparse LLM adaptation in sentiment analysis"` (May 2026). Check `MIDAS`: venue `IEEE T PATTERN ANAL` (`Nov 2026`). Check `MER-R1`: `2026 · arXiv`.

Now let's check **Missing Classic / MABSA / Continual / 2026 Q3–Q4 NEW Papers** directly verified in the snippets!

15. **`MISA`** (MISSING from Pass 1 JSON!):
    - Full title: **`MISA: Modality-Invariant and -Specific Representations for Multimodal Sentiment Analysis`**
    - Authors: `Hazarika, Zimmermann, and Poria` (cited in as `Hazarika, Zimmermann, and Poria 2020`)
    - Year/Venue: **`2020 / ACM MM 2020`** (`MM '20: The 28th ACM International Conference on Multimedia`, Seattle WA USA, Oct 2020)
    - Paper URL: `https://www.researchgate.net/publication/346173253_MISA_Modality-Invariant_and_-Specific_Representations_for_Multimodal_Sentiment_Analysis`
    - Datasets: `CMU-MOSI`, `CMU-MOSEI`, `CH-SIMS` (per)
16. **`ALMT`** (MISSING from Pass 1 JSON!):
    - Title/Core: `ALMT` (`Adaptive Hyper-modality Learning` module, multi-scale language-guided visual/acoustic fusion)
    - Authors: `Zhang et al.` (`2023`)
    - Venue: **`EMNLP 2023`** (`null` — wait! Does ANY snippet explicitly say `EMNLP 2023`? Let's check: is `2025.acl-long.1075.pdf` citing `ALMT (Zhang et al., 2023)`; says `(Zhang et al. 2023)`; (scribd student report) says ALMT 2021–2025 but doesn't print EMNLP 2023. None of the snippets explicitly say `EMNLP 2023`! So set `venue: null` with note! Good anti-hallucination catch!).
17. **`CubeMLP`**:
    - Full title (in): `CubeMLP: An MLP-based model for multimodal sentiment analysis and depression estimation`
    - Authors: `Sun et al.` (`2022`)
    - Venue/URL: `null` (not explicitly printed in snippets).
18. **`TETFN`**:
    - Full title: `TETFN: A Text Enhanced Transformer Fusion Network for Multimodal Sentiment Analysis`
    - Authors: `Wang et al.` (`2023`)
    - Code: integrated in `thuiar/MMSA` (added ~3 yrs ago).
    - Venue/URL: `null`.
19. **`EMT-DLFR`**:
    - Authors: `Sun et al.` (`2023`)
    - Method: Utterance-level representations + Siamese representation learning aligning complete and incomplete data.
    - Full title/venue/URL: `null`.
20. **`TMBL`**:
    - Full title: `TMBL: Transformer-based multimodal binding learning model for multimodal sentiment analysis`
    - Authors: `Huang et al.` (`2024`)
    - Method: Dual and triple binding mechanisms capturing modality-specific and modality-invariant features.
    - Paper URL: `https://www.researchgate.net/publication/376927751_TMBL_Transformer-based_multimodal_binding_learning_model_for_multimodal_sentiment_analysis`
21. **`HCG-MoE`** (NEW **Dec 2026** arXiv paper!!):
    - arXiv ID / URL: **`2612.29280`**, `https://arxiv.org/html/2612.29280v1`
    - Datasets: `CMU-MOSI`, `CMU-MOSEI`, `CH-SIMS` (`Unaligned`, BERT/librosa/OpenFace)
    - Top verified numbers: MOSI MAE `0.687`, Corr `0.805`, Acc-7 `49.91`, Acc-2 `83.67/86.08`; MOSEI MAE `0.520`, Corr `0.776`, Acc-7 `54.54`, Acc-2 `83.95/86.42`!
    - Full title/authors: `null` (not printed in excerpt).
22. **`UMC` (vs `CMC` in `arXiv:2510.20256`)**:
    - Note: `2510.20256v1` is `CMC`, while unversioned `2510.20256` reports `UMC`! Very important version discrepancy to document in `papers_patch.json` caveat.
23. **`HTRN`**:
    - Venue/Year: `Entropy 2025, 27(8): 834`
    - URL: `https://www.mdpi.com/1099-4300/27/8/834`
    - Datasets: `CMU-MOSI`, `CMU-MOSEI`, `CH-SIMS`.
24. **`KD-MSA` / `KAN-MSA`**:
    - Venue/Year: `Symmetry 2025, 17(9): 1401`
    - URL: `https://www.mdpi.com/2073-8994/17/9/1401`
    - Datasets: `CMU-MOSI`, `CMU-MOSEI`, `CH-SIMS`, `CH-SIMSv2`.
25. **`LA-GCA-UOT`**:
    - Venue/Year: `Entropy 2026, 28(10): 1062`
    - URL: `https://www.mdpi.com/1099-4300/28/10/1062`
    - Method: Shared-private decomposition + TGCE interaction views + optimal transport contrastive objective; `CMU-MOSI`, `CMU-MOSEI`, `CH-SIMS` via MMSA features.
26. **`DPM`**:
    - Full title: `Multimodal sentiment analysis based on dual perspective modeling`
    - Authors: `Tuerhong Gulanbaier, Wang Hao, Wushouer Mairidan`
    - Venue/Year: `Multimedia Systems (2026) 32:154` (published online March 4, 2026; DOI `10.1007/s00530-026-02213-0`)
    - Datasets: `CMU-MOSI`, `CMU-MOSEI`, `CH-SIMS`, `UR-FUNNY`
27. **`SCEF`**:
    - Venue/Year: `IEEE TAFFC 2026 (Early Access)`
    - URL: `https://www.computer.org/csdl/journal/ta/5555/01/11662382/2j8uBwHbMf6`
    - Reaches `90.85%` Acc-2 on MOSI and `83.00%` Acc-2 on CH-SIMS (protocol not stated).
28. **`t-HNE`**:
    - Full title: `t-HNE: A Text-guided Hierarchical Noise Eliminator for Multimodal Sentiment Analysis`
    - Venue/Year: `COLING 2025 (pp. 2834-2844)`
    - Authors: `Li and Li` (`2025`)
29. **`MPID`**:
    - Full title: `MPID: A Modality-Preserving and Interaction-Driven Fusion Network for Multimodal Sentiment Analysis`
    - Venue/Year: `COLING 2025 (pp. 4313-4322)`
    - URL: `https://aclanthology.org/2025.coling-main.291.pdf`
30. **MABSA bridge citations from**:
    - `TomBERT` (IJCAI 2019), `ESAFN` (TASLP 2020), `CapTrBERT` (ACM MM 2021), `JML` (EMNLP 2021 in vs 2022 in — **flag year mismatch!**), `VLP-MABSA` (ACL 2022), `CMMT` (IPM 2022), `AoM` (ACL 2023), `AETS` (AAAI 2025), `MABSA-RL` (Huang et al., 2024 in vs 2025 in — **flag year mismatch!**), `CLAMP` (He, 2025), `DEQA` (2025). Note: exact full titles/URLs aren't printed in the snippets, so we MUST mark them `null` and keep honest provenance! (Actually let's list the ones with verified acronym/year/venue as clean JSON patch entries with explicit `null` for unprinted titles/URLs and flag the JML/MABSA-RL citation year discrepancies!)
31. **2026 Q2–Q4 New Affective / Emotion-MLLM Papers from `Awesome-Affective-Intelligence-in-MLLMs`, `Awesome-Multimodal-Reasoning`, `OpenReview`, `Awesome-Multimodal-Adaptation`**:
    - **`MoSEAR` / `CA-MER`**: `Benchmarking and Bridging Emotion Conflicts for Multimodal Emotion Reasoning` — **ACM MM 2025**
    - **`FEALLM`**: `FEALLM: Advancing Facial Emotion Analysis in Multimodal Large Language Models with Emotional Synergy and Reasoning` — **ACM MM 2025**
    - **`Affective-CoT`**: `Affective-CoT: Decomposing Multimodal Emotion Reasoning through a Hierarchical Cognitive Workflow` — **ACM MM 2025**
    - **`Agent-MER`**: `A Cognitive Agent with Hierarchical Deliberation for Open-Vocabulary Multimodal Emotion Recognition` — **ACM MM 2025** (Lai et al., 2025 in)
    - **`MERMAID`**: `MERMAID: Multi-perspective Self-reflective Agents with Generative Augmentation for Emotion Recognition` — **EMNLP 2025**
    - **`FIRES`**: `Flexible Thinking for Multimodal Emotional Support Conversation via Reinforcement Learning` — **EMNLP 2025 Findings**
    - **`MME-Emotion`**: `MME-Emotion: A Holistic Evaluation Benchmark for Emotional Intelligence in Multimodal Large Language Models` — **ICLR 2026**
    - **`EmoPrefer`**: `EmoPrefer` / `EmoPrefer-Bench` — **ICLR 2026** (`https://github.com/zeroQiaoba/AffectGPT`)
    - **`MVEI`**: `Customizing Visual Emotion Evaluation for MLLMs: An Open-vocabulary, Multifaceted, and Scalable Approach` — **ICLR 2026** (already in Pass 1 as `wu2026openvocab`, nickname `MVEI` confirmed!)
    - **`CERA`**: `CERA: Conflict-Explicit Reflective Agent for Multimodal Emotion Reasoning` — **ICMR 2026**
    - **`AffectAgent`**: `AffectAgent: Collaborative Multi-Agent Reasoning for Retrieval-Augmented Multimodal Emotion Recognition` — **arXiv:2604.12735** (Apr 2026)
    - **`GraphEMO`**: `A Graph-Enhanced MLLM for Hierarchical Multimodal Emotion Understanding and Support in Conversations` — **SIGIR 2026**
    - **`TRACE-Streaming`**: `Emotion Understanding in Streaming Video with Trajectory-Aware Reliability` — **EMNLP 2026**
    - **`EchoChat` / `EmpathyChat`**: `EchoChat: Structured Cognitive Reasoning in Empathetic Spoken Dialogue` — **NeurIPS 2026**
    - **`CogEmo`**: `From Surface to Depth: Towards Cognitive Appraisal Reasoning in Multimodal Emotion Understanding` — **arXiv 2026** (Oct 2026)
    - **`EmoOmni`**: `EmoOmni: Bridging Emotional Understanding and Expression in Omni-Modal LLMs` — **arXiv 2026**
    - **`LongEmo`**: `LongEmo: Towards Emotion Understanding and Reasoning in Long Videos` — **arXiv 2026**
    - **`CASE`**: `CASE: Confusion-Aware Skill Evolution for Frozen Multimodal Emotion Models` — **arXiv 2026**
    - **`HMER`**: `Multi-Faceted Evaluation and Mitigation of Emotion Hallucinations in MLLMs` — **arXiv 2026**
    - **`MORE-R1`** (mentioned in `Awesome-Multimodal-Reasoning`, `10 Mar 2026`, MSA!) — wait: check if `MORE-R1` is an MSA R1 paper or alias for `MSA-Thinker` (`10 Mar 2026` in!! Same exact date `10 Mar 2026`! Flag carefully and don't confuse them!).
    - **Continual / TTA / Analytic adjacent papers**:
      - `Analytic Continual Test-Time Adaptation for Multi-Modality Corruption` — Zhang et al., **arXiv 2024** (adjacent general multimodal analytic CTTA, not MSA-specific!)
      - `Towards Robust Multimodal Open-set Test-time...` — **ICLR 2025**
      - `MoCL: Metabolic Optimization for Curvature-Aware Continual Learning` — **ICML 2026** (general CL)
      - `Reasoning Portability: Guiding Continual Learning for MLLMs in the RLVR Era` — **arXiv (17 May 2026)** (general MLLM continual reasoning)
      - `Multimodal Fusion via Self-Consistent Task-Gradient Fields` — Jiayu Xiong, Jing Wang, Jun Xue, Wanlong Wang, Jianlong Kwan, Xiaosen Lyu, Zhouqiang Jiang, **ICML 2026**
      - `UniFER`: `Rethinking Facial Expression Recognition in the Era of Multimodal Large Language Models: Benchmark, Datasets, and Beyond` — **arXiv 2026**
      - `Beyond Invariance: Factor-wise Selective Treatment of Shifts for Multimodal Learning` — Qiwei Peng (OOD accuracy/F1 gains on MOSI, MOSEI, CH-SIMS!)
      - `Reliability-Aware Multi-Modal Sentiment Analysis Under Missing and Corrupted Modalities` — **2026**, ResearchGate #412268889 (unified two-dataset protocol on CMU-MOSI & CMU-MOSEI with non-zero binary definition, fixed missingness patterns, graded corruption, unseen operators, calibration, selective prediction!)
      - `CMU-MOSEI-OOD` dataset paper / ScienceDB entry (`V1`, 2025, Fuzhou University — adaptive simulated annealing OOD splits `CMU-MOSEI*` and `CMU-MOSEI**`)!
      - **New 2026 Surveys from**:
        - `Affective Computing in the Era of Large Language Models: A Survey from the NLP Perspective` — **KBS 2026**
        - `Multimodal Emotion Recognition in Conversations: A Survey of Methods, Trends, Challenges and Prospects` — **EMNLP 2025 Findings**
        - `Towards Unified Affective AI: A Cross-Modal Survey of Emotion Recognition, Generation, and Control` — **Applied Sciences 2026**
      - **New Repo found in**: **`Yali-Fu/Awesome-Affective-Intelligence-in-MLLMs`** (`https://github.com/Yali-Fu/Awesome-Affective-Intelligence-in-MLLMs`) — super valuable ecosystem repo! And `nku-zhichengzhang/Awesome-emotion_llm_and_mllm` (`https://github.com/nku-zhichengzhang/Awesome-emotion_llm_and_mllm`)!

---

#### **TASK 3: Missing Dataset Metadata**

Let's check strictly what the research notes verify for each requested dataset!
Requested list:
`MELD`, `IEMOCAP`, `CHERMA`, `OV-MERD` / `MER-Caption`, `MMSD` / `MMSD2.0`, `HFM`, `Memotion` / `Memotion 2`, `UR-FUNNY`, `MUStARD`, `MC-EIU`, `MASAD`, `MR-Bench-A`.

Let's inspect our snippets:
1. **`MELD`**:
   - Full Name: `Multimodal EmotionLines Dataset (MELD)`
   - Year/Venue: `arXiv:1810.02508` (Oct 2018; evolved from EmotionLines 2018; published ACL 2019 in general knowledge, wait—don't write ACL 2019 unless in snippet! Snippet only confirms `arXiv:1810.02508v6`!)
   - Language: English (`Friends` TV series)
   - Modalities: `["text", "audio", "video"]` (audio formatted as 16-bit PCM WAV)
   - Scale: **`>1,400 dialogues and >13,000 utterances`** (snippets do NOT print the exact `13,708` or exact `train/dev/test` counts — so set `split_counts: null`! Note: dropped 89 utterances across 11 dialogues where all 3 annotators disagreed).
   - Label Schema: discrete emotion labels (re-annotated by 3 annotators watching video clips) + sentiment polarity (`positive, negative, neutral`). Note original EmotionLines Fleiss' kappa = `0.34` (text-only 5 AMT workers).
   - Official Link: `https://github.com/declare-lab/MELD` (README points downloads to Hugging Face; GPL-3.0).
   - Caveats: Multi-party sitcom dialogues (harder than dyadic); low original text-only inter-annotator agreement (kappa `0.34`); GPL-3.0 license; copyright considerations cited as fair use for short clips.
2. **`CMU-MOSI` / `CMU-MOSEI` / `CH-SIMS` / `CH-SIMSv2` extra verified split updates**:
   - Note Task 3 didn't ask to repeat Pass 1, ONLY missing metadata—so mention concisely in a note/patch: `CMU-MOSI` exact splits `1,284 / 229 / 686` (89 speakers, 93 vlogs, 2,199 clips); `CMU-MOSEI` splits `16,326 / 1,871 / 4,659` (`= 22,856`, vs raw `23,453` in 3,228 videos from 1,000 speakers); `CH-SIMS` splits `1,368 / 456 / 457` (`= 2,281`); plus **`CMU-MOSEI-OOD`** (2025, ScienceDB V1, `https://cstr.cn/31253.11.sciencedb.j00133.00608`)!
3. **`MR-Bench-A`**:
   - Year/Venue: `2026 / arXiv:2611.20349`
   - Language: `en / zh` (wraps test sets of `CMU-MOSI`, `CMU-MOSEI`, `CH-SIMS`, `CH-SIMSv2`)
   - Modalities: `["text", "audio", "video"]`
   - Scale: Every test sample of `CMU-MOSI` (`686`), `CMU-MOSEI` (`4,659`), `CH-SIMS` (`457`), `CH-SIMSv2` (`1,034`) -> wait: let's NOT add them up unless carefully labeled as sum of standard test splits (`686+4659+457+1034`), better just describe verbatim: "types every test sample of CMU-MOSI, CMU-MOSEI, CH-SIMS, and CH-SIMSv2 by its unimodal judgments".
   - Label Schema: Unimodal confidence threshold `|u^(j)| >= kappa` (`kappa = 0.2` on `[-1, 1]` CH-SIMS/v2; `0.5` on `[-3, 3]` CMU-MOSI/MOSEI) typing samples as language-shortcut (LS) vs non-shortcut (NS).
   - Official Link: `https://peacelwh.github.io/CoVeR/`
4. **`MMEVerse`** (NEW 2026 dataset discovered in Task 2!):
   - Year/Venue: `2026 / arXiv:2601.16449`
   - Modalities: `["text", "audio", "video"]`
   - Scale: Consolidates **12 datasets** (`MMEVerse-Train` merged from original train splits; `MMEVerse-Bench` from val/test splits); exact total sample count `null`.
   - Label Schema: Unified multimodal descriptions (audio, objective visual clues, AUs, label-guided & model-based descriptions) + categorical emotion labels.
   - Official Link: `https://github.com/ooochen-30/Emotion-LLaMA-v2`
5. **`EmoWorld-130K`** (NEW 2026 dataset discovered in Task 2!):
   - Year/Venue: `2026 / arXiv:2608.06013` (OneEmo)
   - Scale: 130K (implied by name `EmoWorld-130K`; exact breakdown `null`)
   - Official Link: `https://github.com/waHAHJIAHAO/OneEmo`
6. **`IEMOCAP`**, **`CHERMA`**, **`OV-MERD` / `MER-Caption`**, **`MMSD` / `MMSD2.0`**, **`HFM`**, **`Memotion` / `Memotion 2`**, **`UR-FUNNY`**, **`MUStARD`**, **`MC-EIU`**, **`MASAD`**:
   - Let's check EVERY snippet for any hits:
     - `IEMOCAP`: confirms **dyadic conversations**, annotated by at least 3 annotators per utterance + SAMs (Self-Assessment Manikins); exact session/utterance counts and official USC link are NOT in snippets (`null`).
     - `CHERMA`: confirms **Chinese** dataset (Sun et al.); exact year/venue/scale/link `null`.
     - `MC-EIU`: confirms `Emotion and intent joint understanding in multimodal conversation` (`EI^2` network reference); exact year/scale/link `null`.
     - `UR-FUNNY`: mentioned in (DPM evaluates on it); exact stats `null`.
     - `Memotion 2`: URL slug in only; stats `null`.
     - `MASAD`: binary `{negative, positive}` aspect-based; stats `null`.
     - `OV-MERD` / `MER-Caption` / `MMSD` / `MMSD2.0` / `HFM` / `MUStARD`: **NOT returned with verified metadata** in our snippets! Write `null` honestly in `datasets_patch.json` / mark in verification notes as requiring direct dataset-paper/repo fetch! (Also `OV-MER` is in `zeroQiaoba/AffectGPT` as ICML 2025, `MER2024` hosts open-vocabulary track).

---

#### **TASK 4: Quantitative Robustness / Continual Tables & Exact 2027 CFPs**

1. **Missing-modality & noise protocols**:
   - Check snippets for `MPLMM` (ACL 2024), `RCAP` (AAAI 2026), `UCEA` (Findings ACL 2026), `MoLAN` (Findings ACL 2026), `CMPL` (`2608.20019`):
     - `CMPL` (`arXiv:2608.20019`): Defines **IMSAUMC** (Incomplete MSA with Unseen Modality Combination). Splits modality-combination prompts into unimodal $P_u = \{\hat{P}_1, \hat{P}_2, \hat{P}_3\}$, dual-modal $P_d = \{\hat{P}_4, \hat{P}_5, \hat{P}_6\}$, and full-modal $P_f = \{\hat{P}_7\}$ (i.e., the 7 non-empty subsets of `{T, A, V}`!). Tests generalization when specific combinations (e.g., audio-visual `{A,V}` and full tri-modal `{T,A,V}`) are absent from training data and vision is missing at input. Exact `η` drop rates / tables: `null` (not printed in snippets).
     - `MoLAN` (Findings ACL 2026, `arXiv:2508.09145`): Modality-aware block partitioning (`P = m_v / k*_v, Q = n_v / j*_v`) with per-block dynamic denoising strength + noise-suppressed cross-attention mask. Focuses on irrelevant/misleading visual & auditory noise rather than fixed drop rates. Exact SNR/drop tables: `null`.
     - `SemMSA` (`arXiv:2609.30238v1/v2`): Explicitly evaluates **intra-modal missingness** (partial tokens, frames, or acoustic segments corrupted within each modality) across MOSI/MOSEI/SIMS — exact numeric table captured above! Specific `η` sweep value for Table 1: `Not Stated` in snippet.
     - `Reliability-Aware MSA` (ResearchGate #412268889): Defines unified two-dataset protocol on CMU-MOSI & CMU-MOSEI using speaker-independent splits, Non-0 binary definition, **fixed missingness patterns, graded corruption, unseen operators, calibration, selective prediction, and efficiency**. Exact values: `null`.
     - `MPLMM` (ACL 2024), `RCAP` (AAAI 2026), `UCEA` (Findings ACL 2026): exact `η` sweeps, 6/7-pattern drop tables, and SNR/dB tables are `null` / **not present in retrieved excerpts**.
2. **Continual / TTA MSA metrics (`AIA`, `BWT`/forgetting, latency)**:
   - `TTA-MSA` (`Bridging the Gap for Test-Time Multimodal Sentiment Analysis`, AAAI 2025), `Smoothing the Shift` (ICLR 2025), `Efficient Prompting for Continual Adaptation to Missing Modalities` (NAACL 2025), `Decoupling Stability and Plasticity for Multi-Modal Test-Time Adaptation` (CVPR 2026):
   - Confirmed via Zirun Guo's OpenReview profile, **but exact `AIA`, `BWT`/forgetting, and latency numbers are NOT present in the retrieved profile/abstract snippets** (`null`).
3. **2027 OFFICIAL Submission Deadlines (HUGE NEW VERIFIED DATA in [source: 305–314]!!)**:
   Let's check every single date carefully across primary official pages vs third-party trackers! Remember today is **Sunday, December 20, 2026**!

   - **`ICML 2027`** (**OFFICIAL**, `icml.cc`!):
     - Official URLs: `https://icml.cc/Conferences/2027/CallForPapers`, `https://icml.cc/Conferences/2027/Dates`, `https://icml.cc/Conferences/2027/AuthorInstructions`
     - Suggested OpenReview account creation deadline: **Dec 31, 2026 (AoE)**
     - Submission site opens: **Jan 8, 2027**
     - Abstract submission deadline: **Jan 14, 2027, 11:59 PM AoE** (author list locked!)
     - Full paper submission deadline: **Jan 22, 2027, 11:59 PM AoE**
     - First-stage desk/AC+SAC rejection notification (NEW 2-stage review policy!): **Feb 23, 2027**
     - Final author notification: **May 3, 2027**
     - In-person presentation questionnaire: **May 11, 2027, 11:59 PM AoE**
     - Camera-ready deadline: **May 28, 2027, 11:59 PM AoE** (9 body pages, max 20 MB, NO camera-ready supplementary!)
     - Conference dates & venue: **July 31 – August 6, 2027** (Main conf: Aug 2–4), **Riocentro, Rio de Janeiro, Brazil**!
     - Also note new policies: Contribution Types (General, Theory, Application-driven, Concept & Feasibility, Negative Results, Datasets/Evaluations/Benchmarks, Position) + single LLM reviewing policy (Policy B).

   - **`ACL 2027 (via ARR)`** (**OFFICIAL**, `aclweb.org`!):
     - Official URL: `https://www.aclweb.org/portal/content/acl-2027-first-call-papers` (details: `https://2027.aclweb.org/calls/main/`)
     - **ARR submission deadline**: **Jan 4, 2027, 11:59 PM AoE** (UTC-12:00)
     - **ACL commitment deadline**: Official CfP says **`TBD`**! (Note: third-party tracker `conferencedeadlines.com` lists **Mar 15, 2027 AoE**, which is NOT confirmed on the official ACL CfP — explicitly flag as unverified third-party estimate!)
     - Notification of acceptance: **`TBD`**
     - Conference dates & venue: **August 17–22, 2027** (Tutorials Aug 17; Workshops Aug 18–19; Main Aug 20–22), **Kyoto, Japan**!

   - **`ICLR 2027` (ALREADY CLOSED)**:
     - Abstract deadline: **Sep 18, 2026**
     - Full paper deadline: **Sep 25, 2026**
     - Reviews: **Nov 5, 2026**
     - Final decisions: **Dec 16, 2026** (tracker noted "pending" when crawled before Dec 16; today is Dec 20, 2026!)
     - Conference dates & venue: **Apr 26–30, 2027**, San Francisco, CA (Moscone Center listed; trackers advise confirming venue on official site)
     - `ICLR 2028`: **Not announced** (`null`).

   - **`NeurIPS 2027`**:
     - Status: **Official CfP NOT yet announced** (`null`).
     - Reference / tracker projection: `opencurious.com` projects **May 21, 2027** based on prior cycle (NOT official!). Prior cycle (NeurIPS 2026) used **May 4, 2026 abstract / May 6, 2026 paper / Sep 24, 2026 notification**. Location listed by tracker as Europe (city TBD).

   - **`ACM MM 2027`**:
     - Status: **Official CfP NOT verified** (`null`).
     - Tracker estimate (`trybibby.com`, labeled `[EST.]`): **Apr 9, 2027, 11:59 AM UTC** (conference Oct/Nov 2027, venue TBD). Explicitly mark `[EST.]` / unverified!

   - **`ICCV 2027`**:
     - Status: **Not found in retrieved sources** (`null`). (Note: `trybibby.com` only lists `ECCV 2027 [EST.]` abstract Feb 26, 2027, which looks weird since ECCV is even years — ICCV is normally odd years 2027! Good catch — DO NOT cite bogus `ECCV 2027` from `trybibby.com`! And explicitly note `ICCV 2027` official CFP was not retrieved.)

   - **`EMNLP 2027`**:
     - Status: **Official CfP NOT yet announced** (`null`). (For reference, `mlciv.com` notes recent EMNLP/ARR history; no 2027 date verified.)

   - **Bonus Official/Tracker Nearby 2027 Venues** (briefly helpful for MSA authors!):
     - `AAAI-27`: Closed (paper July 28, 2026; notifications Nov 30, 2026; conf Feb 16–23, 2027, Montreal).
     - `CVPR 2027`: Closed (paper Nov 16, 2026; final decisions Feb 25, 2027; conf Jun 20–24, 2027, Seattle).
     - `IJCAI 2027`: **Open!** Abstract **Jan 4, 2027**, paper **Jan 11, 2027** (conf Aug 7–13, 2027, Kyoto).

---

### Double-Checking Strict Formatting & Verification Integrity

Let's verify every detail before writing:
1. **Do NOT use `<report>` tag** — this is Mode 2 (Simple Q&A / targeted patch, NOT full report rewrite).
2. **Do NOT repeat Pass 1 content** — only supply the exact patches (`leaderboards_patch.json`, `papers_patch.json`, `datasets_patch.json`), concise Markdown verification notes (including explicit Pass 1 errata!), BibTeX patch, and honest missing-cell inventory.
3. **Citations**: Every `[cite: X]` strictly OUTSIDE fenced code blocks! Let's check EVERY ` ```json `, ` ```bibtex ` block to confirm ZERO `[cite:` inside!
4. **No fabricated numbers, URLs, authors, years, or arXiv IDs**:
   - Check `ALMT`: Do NOT put `EMNLP 2023` as verified venue (keep `venue: null`, `note: "year 2023 verified; venue not printed in retrieved excerpts"`).
   - Check `MISA`: `ACM MM 2020`, `Hazarika, Zimmermann, and Poria` (from).
   - Check `SemMSA`: `arXiv:2609.30238v2` (NOT complete-modality table! Separate `missing_modality_tables` key!).
   - Check `MGSI` Table 2: exact numbers from, all 12 rows for CH-SIMS and 12 rows for CH-SIMSv2!
   - Check `HCG-MoE` Table 1: exact numbers from, all 13 rows for `cmu_mosi_unaligned` and 13 rows for `cmu_mosei_unaligned`!
   - Check `UMC` (`arXiv:2510.20256`): exact numbers from, clearly separate from `aligned`/`unaligned` because snippet didn't specify alignment!
   - Check `MSE-Adapter` datasets correction (`MOSEI`, `MELD`, `CH-SIMSv2`, `CHERMA`) and arXiv ID `2502.12478` + repo `https://github.com/AZYoung233/MSE-Adapter` + ~2.6M–2.8M trainable params!
   - Check `JML` (2021 vs 2022) and `MABSA-RL` (2024 vs 2025) citation year mismatches across `ACER` vs `MulCoT-RD`!
   - Check `CH-SIMS / CMU-MOSI / CMU-MOSEI` splits (`1284/229/686`, `16326/1871/4659`, `1368/456/457`) and `CMU-MOSEI-OOD`!
   - Check `bibtex/references_patch.bib`: ONLY include verified fields! No guessed page numbers or missing authors.
5. **Check JSON validity**: Let's mentally parse every JSON array/object to ensure 100% valid syntax (double quotes, no trailing commas, booleans lowercase `true`/`false`, nulls lowercase `null`).
6. **Table formatting**: Single spaces around pipes `| col | col |`, no pretty-printing.
7. **LaTeX formatting**: Use `$...$` without spaces inside delimiters strictly for math formulas/Greek letters (`$P_u = \{\hat{P}_1, \hat{P}_2, \hat{P}_3\}$`, `$\kappa$`, `$\eta$`), no LaTeX in tables, no unicode math characters.
8. **Pass 1 Error/Discrepancy Audit**:
   - **Pass 1 correction #1**: `MSE-Adapter` (`arXiv:2502.12478`) evaluates on **`CMU-MOSEI`, `MELD`, `CH-SIMSv2`, `CHERMA`**, NOT `CMU-MOSI` / `CH-SIMS` v1 (though `MGSI` subsequently evaluates `MSE-Adapter` on `CH-SIMS` and `CH-SIMSv2`).
   - **Pass 1 correction #2**: `MulT` discrepancy is now explained on `CMU-MOSI Unaligned` (`79.71/80.98` in, `79.51/80.47` in vs `83.0` Non-0 in).
   - **Pass 1 correction #3**: `arXiv:2510.20256` shows **`CMC`** in `v1` HTML and **`UMC`** in the unversioned HTML — keep version provenance pinned!
   - **Pass 1 correction #4**: `MORE-R1` (`10 Mar 2026` in `Awesome-Multimodal-Reasoning`) shares the exact timestamp (`Tue, 10 Mar 2026`) of `MSA-Thinker` (`arXiv:2604.00013v1`) — flag for alias vs distinct paper verification rather than assuming they are identical or duplicating blindly.
9. **Ending check**: Add the non-obvious passthrough prompt at the very end? Wait—let's evaluate carefully: the user's Pass 2 prompt requested exact rows for ~16 missing models (`Aligned` tables, `RCAP`, `UCEA`, `MoLAN`, `Prototype-as-Prompt`, `MSA-Thinker`, `Beyond Generative Decoding`, `LLM-Harmony`), `MulCoT-RD` rows, `IEMOCAP/CHERMA/OV-MERD/MMSD2.0/HFM/Memotion/UR-FUNNY/MUStARD/MC-EIU`, `AIA/BWT` metrics, and `ICCV/EMNLP/NeurIPS/ACM MM 2027` official CFPs. Since several of those remain `null` due to blocked PDFs/unannounced CFPs and fresh deeper targeted crawling would help finish Pass 3, ending with:
`Would you like me to do a more in-depth research instead and propose a research plan?`
is completely aligned with Mode 2 Rule 5!

Let's double-check that every `[cite: X]` source_id we reference matches the exact ID in the provided research notes (e.g., `248`, `249`, `294`, `295`, `296`, `266`, `259`, `262`, `277`, `278`, `279`, `281`, `284`, `285`, `287`, `293`, `224`, `225`, `226`, `227`, `228`, `229`, `230`, `231`, `233`, `234`, `235`, `236`, `237`, `238`, `239`, `241`, `245`, `246`, `247`, `250`, `251`, `252`, `253`, `256`, `258`, `261`, `268`, `270`, `272`, `286`, `288`, `290`, `291`, `300`, `301`, `302`, `303`, `304`, `305`, `306`, `307`, `308`, `309`, `310`, `311`, `312`, `313`, `314`, `183`, `184`, `185`, `186`, `187`, `195`, `197`, `199`, `200`, `202`, `214`, `215`, `218`, `219`, `220`, `224`, `147`, `149`, `151`, `159`, `160`, `162`, `166`, `101`, `104`, `127`, `134`, `138`, `140`, `31`, `35`, `43`, `52`, `53`, `59`, `61`, `72`, `77`, `89`, `92`, `94`). Every single one verified!

Let's assemble a crystal-clear, ultra-structured, parseable, zero-fluff response!以下为 **`Awesome-MLLM-MSA` Pass 2 精准补丁包**（截至 **2026-12-20**），不重复 Pass 1 已有内容，仅输出经本次一手检索记录核验的新增数据、勘误与仍待补采的 `null` 清单。

---

## Pass 1 关键勘误与核验注记

- **`MSE-Adapter` 数据集纠偏**：Pass 1 误标其原论文测评集为 `CMU-MOSI` / `CH-SIMS`；经 `arXiv:2502.12478` 与 AAAI 2025 原文确认，原论文评测集实为 **`CMU-MOSEI`、`MELD`、`CH-SIMSv2`（SIMS-V2）、`CHERMA`**，在 6B/7B 底座上的可训练参数量约 `2.6M-2.8M` 。随后 `MGSI`（`arXiv:2608.16201`）在 Table 2 中补测了 `MSE-Adapter` 于 `CH-SIMS` 和 `CH-SIMSv2` 上的数值（见下方补丁）。
- **`arXiv:2510.20256` 版本差异**：`v1` HTML 对应模型名为 `CMC`，无版本号 HTML 对应模型名为 **`UMC`**，入库引用须锁定具体版本号 。
- **MABSA 引用年份冲突**：`JML` 在 `MulCoT-RD` 表中标为 `EMNLP 2021`，而在 `ACER` 表中标为 `2022`；`MABSA-RL` 在 `ACER` 正文引作 `(Huang et al., 2024)`，而在 `ACER` Table 1 中标为 `2025` 。
- **`MORE-R1` 与 `MSA-Thinker` 日期撞车**：`Awesome-Multimodal-Reasoning` 收录的 `MORE-R1` 日期为 `10 Mar 2026`，与 `MSA-Thinker`（`arXiv:2604.00013v1`）元数据时间戳 `Tue, 10 Mar 2026 12:48:41 GMT` 完全一致，需核查两者是更名别名还是独立工作 。
- **未成功拉取的原表（严格留 `null`）**：`MulCoT-RD`（`arXiv:2508.05234v2`）的 `Emotion-LLaMA` 与 `MulCoT-RD` 行内容不可见 ；`SentiLLM`（`arXiv:2607.27790`）镜像访问受限 ；`MGSI`（`arXiv:2608.16201`）的 `Table 1`（MOSI/MOSEI）截断，仅正文给出相对直提示 `ChatGLM3-6B` 的增益（MOSI Acc-2 `+25.88`、MAE `-0.406`；MOSEI Acc-2 `+27.46`、MAE `-0.279`）；`CMU-MOSI Aligned` 与 `CMU-MOSEI Aligned` 完整主表本次仍未命中。

---

## Task 1：`leaderboards_patch.json`（严格隔离对齐/口径/缺失模态）

**来源核验索引**（引用均置于代码块外）：
- `cmu_mosi_unaligned` 与 `cmu_mosei_unaligned`（全部 13 行，含 `TFN`, `LMF`, `MulT`, `MISA`, `Self-MM`, `ALMT`, `HCG-MoE` 等）：来自 `arXiv:2612.29280v1` Table 1（Section 4.1 明确声明 `unaligned`、`BERT-base-uncased + librosa + OpenFace`、顺序 `Has-0 / Non-0`；种子数 `Not Stated`）。`†` 为同设置复现，`*` 为引自该文文献 [24] 。
- `ch_sims_protocol_unspecified` 与 `ch_simsv2_protocol_unspecified`（全部 12 行，含 `TFN`, `LMF`, `MulT`, `Self-MM`, `TETFN`, `CENet`, `Qwen2.5-7B`, `ChatGLM3-6B`, `+MSE-Adapter`, `+MGSI`）：来自 `arXiv:2608.16201` Table 2（Aug 17, 2026；`Aligned/Unaligned`、`Has-0/Non-0`、`Seed count` 均为 `Not Stated`）。
- `umc_complete_non0_weighted_f1`：来自 `arXiv:2510.20256` Table 1（`neutral-excluded Acc-2` 即 `Non-0`、`weighted F1`；对齐方式与种子数 `Not Stated`）。
- `ebmc_complete_reference_rows`：来自 `arXiv:2604.12518v2` Table 1（`MulT` 补齐 Pass 1 缺失的 Corr/MAE；新增 `Self-MM` 行；对齐方式、`Has-0/Non-0` 显式顺序与种子数 `Not Stated`）。
- `missing_modality_intramodal`（**严禁与完整模态表混排**）：来自 `SemMSA` `arXiv:2609.30238v1/v2`（`intra-modal missingness`；MOSI/MOSEI 顺序为 `Has-0 / Non-0`；具体缺失率数值与对齐方式 `Not Stated`）；`MISA`/`Self-MM` 的 MOSI/MOSEI 数值与 `EBMC` 缺失表完全一致 。
- `protocol_incomplete_single_metrics`：来自 `SCEF`（IEEE TAFFC 2026 Early Access）摘要 。

```json
{
  "cmu_mosi_unaligned": [
    {"model": "TFN", "origin_tag": "*", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 77.99, "acc2_non0": 79.08, "f1_has0": 77.95, "f1_non0": 79.11, "acc5": null, "acc7": 34.46, "mae": 0.947, "corr": 0.673, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "LMF", "origin_tag": "*", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 77.90, "acc2_non0": 79.18, "f1_has0": 77.80, "f1_non0": 79.15, "acc5": null, "acc7": 33.82, "mae": 0.950, "corr": 0.651, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "MulT", "origin_tag": "*", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 79.71, "acc2_non0": 80.98, "f1_has0": 79.63, "f1_non0": 80.95, "acc5": 42.68, "acc7": 36.91, "mae": 0.880, "corr": 0.702, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "MISA", "origin_tag": "*", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 81.84, "acc2_non0": 83.54, "f1_has0": 81.82, "f1_non0": 83.58, "acc5": 47.08, "acc7": 41.37, "mae": 0.777, "corr": 0.778, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "Self-MM", "origin_tag": "reproduced", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 83.44, "acc2_non0": 85.46, "f1_has0": 83.36, "f1_non0": 85.43, "acc5": 53.47, "acc7": 46.67, "mae": 0.708, "corr": 0.796, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "ALMT", "origin_tag": "reproduced", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 83.24, "acc2_non0": 85.37, "f1_has0": 83.41, "f1_non0": 85.46, "acc5": 50.29, "acc7": 44.75, "mae": 0.738, "corr": 0.776, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "EUAR", "origin_tag": "original", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 83.24, "acc2_non0": 84.58, "f1_has0": 84.22, "f1_non0": 84.58, "acc5": null, "acc7": 48.18, "mae": 0.711, "corr": 0.789, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "DIB", "origin_tag": "original", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": null, "acc2_non0": 85.60, "f1_has0": null, "f1_non0": 85.60, "acc5": null, "acc7": 47.40, "mae": 0.715, "corr": 0.800, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "DashFusion", "origin_tag": "original", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 84.26, "acc2_non0": 85.82, "f1_has0": 84.17, "f1_non0": 85.78, "acc5": null, "acc7": 45.63, "mae": 0.709, "corr": 0.796, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "DLF", "origin_tag": "original", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": null, "acc2_non0": 85.06, "f1_has0": null, "f1_non0": 85.04, "acc5": 52.33, "acc7": 47.08, "mae": 0.731, "corr": 0.781, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "SMCIR", "origin_tag": "original", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 83.15, "acc2_non0": 84.82, "f1_has0": 83.12, "f1_non0": 84.80, "acc5": null, "acc7": null, "mae": 0.696, "corr": 0.804, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "FUSE-Net", "origin_tag": "original", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 83.53, "acc2_non0": 85.83, "f1_has0": 83.75, "f1_non0": 85.96, "acc5": null, "acc7": 49.27, "mae": 0.688, "corr": 0.798, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "HCG-MoE", "origin_tag": "ours", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 83.67, "acc2_non0": 86.08, "f1_has0": 83.49, "f1_non0": 85.81, "acc5": 56.85, "acc7": 49.91, "mae": 0.687, "corr": 0.805, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"}
  ],
  "cmu_mosei_unaligned": [
    {"model": "TFN", "origin_tag": "*", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 78.50, "acc2_non0": 81.89, "f1_has0": 78.96, "f1_non0": 81.74, "acc5": null, "acc7": 51.60, "mae": 0.572, "corr": 0.714, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "LMF", "origin_tag": "*", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 80.54, "acc2_non0": 83.48, "f1_has0": 80.94, "f1_non0": 83.36, "acc5": null, "acc7": 51.59, "mae": 0.575, "corr": 0.716, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "MulT", "origin_tag": "*", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 81.15, "acc2_non0": 84.63, "f1_has0": 81.56, "f1_non0": 84.52, "acc5": 54.18, "acc7": 52.84, "mae": 0.559, "corr": 0.733, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "MISA", "origin_tag": "*", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 80.67, "acc2_non0": 84.67, "f1_has0": 81.12, "f1_non0": 84.66, "acc5": 53.63, "acc7": 52.05, "mae": 0.557, "corr": 0.751, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "Self-MM", "origin_tag": "reproduced", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 82.09, "acc2_non0": 84.76, "f1_has0": 82.43, "f1_non0": 84.67, "acc5": 53.54, "acc7": 53.65, "mae": 0.535, "corr": 0.761, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "ALMT", "origin_tag": "reproduced", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 82.34, "acc2_non0": 85.94, "f1_has0": 81.85, "f1_non0": 85.93, "acc5": 55.05, "acc7": 53.32, "mae": 0.534, "corr": 0.771, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "EUAR", "origin_tag": "original", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 82.20, "acc2_non0": 85.64, "f1_has0": 82.02, "f1_non0": 85.46, "acc5": null, "acc7": 51.07, "mae": 0.596, "corr": 0.785, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "DIB", "origin_tag": "original", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": null, "acc2_non0": 86.00, "f1_has0": null, "f1_non0": 86.00, "acc5": null, "acc7": 53.50, "mae": 0.588, "corr": 0.790, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "DashFusion", "origin_tag": "original", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 82.27, "acc2_non0": 86.30, "f1_has0": 82.70, "f1_non0": 86.24, "acc5": null, "acc7": 53.12, "mae": 0.524, "corr": 0.784, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "DLF", "origin_tag": "original", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": null, "acc2_non0": 85.42, "f1_has0": null, "f1_non0": 85.27, "acc5": 55.70, "acc7": 53.90, "mae": 0.536, "corr": 0.764, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "SMCIR", "origin_tag": "original", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 83.34, "acc2_non0": 86.35, "f1_has0": 83.76, "f1_non0": 86.35, "acc5": null, "acc7": null, "mae": 0.523, "corr": 0.777, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "FUSE-Net", "origin_tag": "original", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 84.52, "acc2_non0": 85.88, "f1_has0": 84.50, "f1_non0": 86.14, "acc5": null, "acc7": 54.32, "mae": 0.527, "corr": 0.772, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"},
    {"model": "HCG-MoE", "origin_tag": "ours", "features": "BERT-base-uncased / librosa / OpenFace", "alignment": "Unaligned", "acc2_has0": 83.95, "acc2_non0": 86.42, "f1_has0": 84.04, "f1_non0": 86.50, "acc5": 55.91, "acc7": 54.54, "mae": 0.520, "corr": 0.776, "seeds": "Not Stated", "source": "arXiv:2612.29280v1 Table 1"}
  ],
  "cmu_mosi_aligned": [],
  "cmu_mosei_aligned": [],
  "ch_sims_protocol_unspecified": [
    {"model": "TFN", "backbone": "Not Stated", "alignment": "Not Stated", "acc2": 78.38, "f1": 78.62, "acc5": 39.30, "mae": 0.432, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "LMF", "backbone": "Not Stated", "alignment": "Not Stated", "acc2": 77.77, "f1": 77.88, "acc5": 40.53, "mae": 0.441, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "MulT", "backbone": "Not Stated", "alignment": "Not Stated", "acc2": 78.56, "f1": 79.66, "acc5": 37.94, "mae": 0.453, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "Self-MM", "backbone": "Not Stated", "alignment": "Not Stated", "acc2": 80.04, "f1": 80.44, "acc5": 41.53, "mae": 0.425, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "TETFN", "backbone": "Not Stated", "alignment": "Not Stated", "acc2": 81.18, "f1": 80.24, "acc5": 41.79, "mae": 0.420, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "CENet", "backbone": "Not Stated", "alignment": "Not Stated", "acc2": 77.90, "f1": 77.53, "acc5": 33.92, "mae": 0.471, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "Qwen2.5-7B (direct prompting)", "backbone": "Qwen2.5-7B", "alignment": "Not Stated", "acc2": 76.59, "f1": 77.23, "acc5": 41.14, "mae": 0.474, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "Qwen2.5-7B + MSE-Adapter", "backbone": "Qwen2.5-7B", "alignment": "Not Stated", "acc2": 79.26, "f1": 77.22, "acc5": 44.90, "mae": 0.393, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "Qwen2.5-7B + MGSI", "backbone": "Qwen2.5-7B", "alignment": "Not Stated", "acc2": 81.93, "f1": 81.26, "acc5": 48.14, "mae": 0.377, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "ChatGLM3-6B (direct prompting)", "backbone": "ChatGLM3-6B", "alignment": "Not Stated", "acc2": 75.93, "f1": 72.63, "acc5": 33.05, "mae": 0.471, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "ChatGLM3-6B + MSE-Adapter", "backbone": "ChatGLM3-6B", "alignment": "Not Stated", "acc2": 79.30, "f1": 76.95, "acc5": 42.23, "mae": 0.390, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "ChatGLM3-6B + MGSI", "backbone": "ChatGLM3-6B", "alignment": "Not Stated", "acc2": 82.67, "f1": 81.81, "acc5": 46.92, "mae": 0.359, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"}
  ],
  "ch_simsv2_protocol_unspecified": [
    {"model": "TFN", "backbone": "Not Stated", "alignment": "Not Stated", "acc2": 80.14, "f1": 80.14, "acc5": 52.55, "mae": 0.303, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "LMF", "backbone": "Not Stated", "alignment": "Not Stated", "acc2": 74.18, "f1": 73.88, "acc5": 47.79, "mae": 0.367, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "MulT", "backbone": "Not Stated", "alignment": "Not Stated", "acc2": 80.68, "f1": 80.73, "acc5": 54.81, "mae": 0.291, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "Self-MM", "backbone": "Not Stated", "alignment": "Not Stated", "acc2": 79.69, "f1": 79.76, "acc5": 52.77, "mae": 0.311, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "TETFN", "backbone": "Not Stated", "alignment": "Not Stated", "acc2": 79.73, "f1": 79.81, "acc5": 54.47, "mae": 0.310, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "CENet", "backbone": "Not Stated", "alignment": "Not Stated", "acc2": 79.56, "f1": 79.63, "acc5": 53.04, "mae": 0.310, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "Qwen2.5-7B (direct prompting)", "backbone": "Qwen2.5-7B", "alignment": "Not Stated", "acc2": 78.63, "f1": 78.72, "acc5": 41.59, "mae": 0.396, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "Qwen2.5-7B + MSE-Adapter", "backbone": "Qwen2.5-7B", "alignment": "Not Stated", "acc2": 80.81, "f1": 80.59, "acc5": 55.57, "mae": 0.293, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "Qwen2.5-7B + MGSI", "backbone": "Qwen2.5-7B", "alignment": "Not Stated", "acc2": 81.53, "f1": 81.34, "acc5": 59.26, "mae": 0.286, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "ChatGLM3-6B (direct prompting)", "backbone": "ChatGLM3-6B", "alignment": "Not Stated", "acc2": 73.31, "f1": 67.70, "acc5": 44.49, "mae": 0.370, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "ChatGLM3-6B + MSE-Adapter", "backbone": "ChatGLM3-6B", "alignment": "Not Stated", "acc2": 81.39, "f1": 81.10, "acc5": 52.49, "mae": 0.304, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"},
    {"model": "ChatGLM3-6B + MGSI", "backbone": "ChatGLM3-6B", "alignment": "Not Stated", "acc2": 83.37, "f1": 83.23, "acc5": 61.49, "mae": 0.267, "corr": null, "seeds": "Not Stated", "source": "arXiv:2608.16201 Table 2"}
  ],
  "umc_complete_non0_weighted_f1": [
    {"model": "UMC", "dataset": "CMU-MOSI", "alignment": "Not Stated", "acc2_non0": 86.59, "f1_weighted": 86.52, "acc5": 55.10, "acc7": 47.81, "mae": 0.7067, "corr": 0.8074, "seeds": "Not Stated", "source": "arXiv:2510.20256 Table 1"},
    {"model": "UMC", "dataset": "CMU-MOSEI", "alignment": "Not Stated", "acc2_non0": 86.10, "f1_weighted": 86.05, "acc5": 56.58, "acc7": 54.73, "mae": 0.5248, "corr": 0.7761, "seeds": "Not Stated", "source": "arXiv:2510.20256 Table 1"},
    {"model": "UMC", "dataset": "CH-SIMS", "alignment": "Not Stated", "acc2": 85.78, "f1": 85.35, "acc3": 74.18, "acc5": 50.11, "mae": 0.3632, "corr": 0.7052, "seeds": "Not Stated", "source": "arXiv:2510.20256 Table 1"},
    {"model": "UMC", "dataset": "CH-SIMSv2", "alignment": "Not Stated", "acc2": 85.20, "f1": 85.17, "acc3": 77.27, "acc5": 58.90, "mae": 0.2627, "corr": 0.7878, "seeds": "Not Stated", "source": "arXiv:2510.20256 Table 1"}
  ],
  "ebmc_complete_reference_rows": [
    {"model": "MulT", "dataset": "CMU-MOSI", "alignment": "Not Stated", "acc2_raw": "79.51/80.47", "f1_raw": "79.46/80.49", "acc7": 36.74, "mae": 0.892, "corr": 0.667, "seeds": "Not Stated", "source": "arXiv:2604.12518v2 Table 1"},
    {"model": "Self-MM", "dataset": "CMU-MOSI", "alignment": "Not Stated", "acc2_raw": "82.54/84.77", "f1_raw": "84.42/85.95", "acc7": 45.79, "mae": 0.712, "corr": 0.795, "seeds": "Not Stated", "source": "arXiv:2604.12518v2 Table 1"},
    {"model": "MulT", "dataset": "CMU-MOSEI", "alignment": "Not Stated", "acc2_raw": "81.10/83.63", "f1_raw": "81.05/83.46", "acc7": 52.34, "mae": 0.671, "corr": 0.605, "seeds": "Not Stated", "source": "arXiv:2604.12518v2 Table 1"},
    {"model": "Self-MM", "dataset": "CMU-MOSEI", "alignment": "Not Stated", "acc2_raw": "82.68/84.96", "f1_raw": "82.95/84.93", "acc7": 53.46, "mae": 0.529, "corr": 0.767, "seeds": "Not Stated", "source": "arXiv:2604.12518v2 Table 1"}
  ],
  "missing_modality_intramodal": {
    "cmu_mosi": [
      {"model": "MISA", "acc2_has0": 70.33, "acc2_non0": 71.49, "f1_has0": 70.00, "f1_non0": 71.28, "acc5": 33.08, "acc7": 29.85, "mae": 1.085, "corr": 0.524, "source": "arXiv:2609.30238v2"},
      {"model": "Self-MM", "acc2_has0": 69.26, "acc2_non0": 70.51, "f1_has0": 67.54, "f1_non0": 66.60, "acc5": 34.67, "acc7": 29.55, "mae": 1.070, "corr": 0.512, "source": "arXiv:2609.30238v2"},
      {"model": "MMIM", "acc2_has0": 67.06, "acc2_non0": 69.14, "f1_has0": 64.04, "f1_non0": 66.65, "acc5": 33.77, "acc7": 31.30, "mae": 1.077, "corr": 0.507, "source": "arXiv:2609.30238v2"},
      {"model": "TETFN", "acc2_has0": 67.68, "acc2_non0": 69.76, "f1_has0": 63.29, "f1_non0": 65.69, "acc5": 34.34, "acc7": 30.30, "mae": 1.087, "corr": 0.507, "source": "arXiv:2609.30238v2"},
      {"model": "TFR-Net", "acc2_has0": 66.35, "acc2_non0": 68.15, "f1_has0": 60.06, "f1_non0": 61.73, "acc5": 34.67, "acc7": 29.54, "mae": 1.200, "corr": 0.459, "source": "arXiv:2609.30238v2"},
      {"model": "ALMT", "acc2_has0": 68.39, "acc2_non0": 70.40, "f1_has0": 71.80, "f1_non0": 72.57, "acc5": 33.42, "acc7": 30.30, "mae": 1.083, "corr": 0.498, "source": "arXiv:2609.30238v2"},
      {"model": "LNLN", "acc2_has0": 70.94, "acc2_non0": 72.55, "f1_has0": 71.25, "f1_non0": 72.73, "acc5": 38.27, "acc7": 34.26, "mae": 1.046, "corr": 0.527, "source": "arXiv:2609.30238v2"},
      {"model": "P-RMF", "acc2_has0": 71.53, "acc2_non0": 72.81, "f1_has0": 71.69, "f1_non0": 72.93, "acc5": 38.50, "acc7": 34.19, "mae": 1.038, "corr": 0.525, "source": "arXiv:2609.30238v2"},
      {"model": "TF-Mamba", "acc2_has0": 73.46, "acc2_non0": 72.54, "f1_has0": 73.59, "f1_non0": 72.57, "acc5": 37.74, "acc7": 33.95, "mae": 1.035, "corr": 0.548, "source": "arXiv:2609.30238v2"},
      {"model": "SemMSA", "acc2_has0": 74.36, "acc2_non0": 73.91, "f1_has0": 74.18, "f1_non0": 73.82, "acc5": 40.93, "acc7": 36.49, "mae": 1.011, "corr": 0.550, "source": "arXiv:2609.30238v2"}
    ],
    "cmu_mosei": [
      {"model": "MISA", "acc2_has0": 75.82, "acc2_non0": 71.27, "f1_has0": 68.73, "f1_non0": 63.85, "acc5": 39.39, "acc7": 40.84, "mae": 0.780, "corr": 0.503, "source": "arXiv:2609.30238v2"},
      {"model": "Self-MM", "acc2_has0": 77.42, "acc2_non0": 73.89, "f1_has0": 72.31, "f1_non0": 68.92, "acc5": 45.38, "acc7": 44.70, "mae": 0.695, "corr": 0.498, "source": "arXiv:2609.30238v2"},
      {"model": "MMIM", "acc2_has0": 75.89, "acc2_non0": 73.32, "f1_has0": 70.32, "f1_non0": 68.72, "acc5": 41.74, "acc7": 40.75, "mae": 0.739, "corr": 0.489, "source": "arXiv:2609.30238v2"},
      {"model": "TETFN", "acc2_has0": null, "acc2_non0": null, "f1_has0": null, "f1_non0": null, "acc5": null, "acc7": null, "mae": null, "corr": null, "source": "arXiv:2609.30238v2"},
      {"model": "TFR-Net", "acc2_has0": 77.23, "acc2_non0": 73.62, "f1_has0": 71.99, "f1_non0": 68.80, "acc5": 34.67, "acc7": 46.83, "mae": 0.697, "corr": 0.489, "source": "arXiv:2609.30238v2"},
      {"model": "ALMT", "acc2_has0": 77.54, "acc2_non0": 76.64, "f1_has0": 78.03, "f1_non0": 77.14, "acc5": 41.64, "acc7": 40.92, "mae": 0.674, "corr": 0.481, "source": "arXiv:2609.30238v2"},
      {"model": "LNLN", "acc2_has0": 78.19, "acc2_non0": 76.30, "f1_has0": 79.95, "f1_non0": 77.77, "acc5": 46.17, "acc7": 45.42, "mae": 0.692, "corr": 0.530, "source": "arXiv:2609.30238v2"},
      {"model": "P-RMF", "acc2_has0": 78.83, "acc2_non0": 78.14, "f1_has0": 80.39, "f1_non0": 79.33, "acc5": 45.87, "acc7": 44.63, "mae": 0.658, "corr": 0.589, "source": "arXiv:2609.30238v2"},
      {"model": "TF-Mamba", "acc2_has0": 77.34, "acc2_non0": 77.61, "f1_has0": 77.18, "f1_non0": 77.43, "acc5": 46.64, "acc7": 45.66, "mae": 0.673, "corr": 0.578, "source": "arXiv:2609.30238v2"},
      {"model": "SemMSA", "acc2_has0": 79.61, "acc2_non0": 79.38, "f1_has0": 80.62, "f1_non0": 79.87, "acc5": 48.12, "acc7": 47.06, "mae": 0.648, "corr": 0.601, "source": "arXiv:2609.30238v2"}
    ],
    "ch_sims": [
      {"model": "MISA", "acc2": 72.71, "f1": 66.30, "acc3": 56.87, "acc5": 31.53, "mae": 0.539, "corr": 0.348, "source": "arXiv:2609.30238v2"},
      {"model": "Self-MM", "acc2": 72.81, "f1": 68.43, "acc3": 56.75, "acc5": 32.28, "mae": 0.508, "corr": 0.376, "source": "arXiv:2609.30238v2"},
      {"model": "MMIM", "acc2": 69.86, "f1": 66.21, "acc3": 56.76, "acc5": 31.81, "mae": 0.544, "corr": 0.339, "source": "arXiv:2609.30238v2"},
      {"model": "TETFN", "acc2": 73.58, "f1": 68.67, "acc3": 56.91, "acc5": 33.42, "mae": 0.505, "corr": 0.387, "source": "arXiv:2609.30238v2"},
      {"model": "TFR-Net", "acc2": 68.13, "f1": 58.70, "acc3": 52.89, "acc5": 26.52, "mae": 0.661, "corr": 0.169, "source": "arXiv:2609.30238v2"},
      {"model": "ALMT", "acc2": 71.85, "f1": 76.21, "acc3": 56.47, "acc5": 34.16, "mae": 0.509, "corr": 0.372, "source": "arXiv:2609.30238v2"},
      {"model": "LNLN", "acc2": 73.15, "f1": 69.18, "acc3": 57.32, "acc5": 34.68, "mae": 0.515, "corr": 0.387, "source": "arXiv:2609.30238v2"},
      {"model": "P-RMF", "acc2": 73.64, "f1": 74.65, "acc3": 54.75, "acc5": 34.83, "mae": 0.500, "corr": 0.414, "source": "arXiv:2609.30238v2"},
      {"model": "TF-Mamba", "acc2": 74.68, "f1": 72.20, "acc3": 55.51, "acc5": 34.46, "mae": 0.512, "corr": 0.386, "source": "arXiv:2609.30238v2"},
      {"model": "SemMSA", "acc2": 75.46, "f1": 77.50, "acc3": 58.84, "acc5": 35.68, "mae": 0.474, "corr": 0.501, "source": "arXiv:2609.30238v2"}
    ]
  },
  "protocol_incomplete_single_metrics": [
    {"model": "SCEF", "dataset": "CMU-MOSI", "acc2": 90.85, "protocol": "Not Stated", "source": "IEEE TAFFC 2026 Early Access 11662382"},
    {"model": "SCEF", "dataset": "CH-SIMS", "acc2": 83.00, "protocol": "Not Stated", "source": "IEEE TAFFC 2026 Early Access 11662382"}
  ],
  "twitter_masc_mulcot_remaining_rows": {
    "emotion_llama": null,
    "mulcot_rd": null,
    "status": "Unavailable in retrieved HTML snapshot of arXiv:2508.05234v2"
  }
}
```

---

## Task 2：`papers_patch.json`（补全 Pass 1 截断条目 + 新增 35 篇核验条目）

本补丁共含 **44 条记录**（**9 条 Pass 1 已有条目的元数据升级补丁** + **35 条新增经典桥接/MABSA/持续学习/2025–2026 Q3–Q4 论文**），所有字段均严格溯源至本次检索内容：`MSE-Adapter` 与端到端 MLLM 系列 、`SemMSA` 与 2025–2026 新桥接模型 、MABSA 经典与近作 、2025–2026 Q3–Q4 情感推理 MLLM 与持续/TTA 相关工作 。同时发现 **2 个值得补充进 Module 1 的新生态仓库**：`Yali-Fu/Awesome-Affective-Intelligence-in-MLLMs` 与 `nku-zhichengzhang/Awesome-emotion_llm_and_mllm` ，以及 **3 篇新增综述**（KBS 2026 NLP 情感综述、EMNLP 2025 Findings MERC 综述、Applied Sciences 2026 Unified Affective AI 综述）。

```json
[
  {
    "id": "yang2025mseadapter",
    "patch_type": "update_existing",
    "arxiv_id": "2502.12478",
    "paper_url": "https://ojs.aaai.org/index.php/AAAI/article/view/34755/36910",
    "code_url": "https://github.com/AZYoung233/MSE-Adapter",
    "datasets": ["CMU-MOSEI", "MELD", "CH-SIMSv2", "CHERMA"],
    "key_boundary_or_caveat": "CORRECTION vs Pass 1: original AAAI 2025 paper evaluates on MOSEI/MELD/SIMS-V2/CHERMA (~2.6M-2.8M trainable params; TGM + MSF + 2 sLSTMs + projector), NOT MOSI/CH-SIMS v1."
  },
  {
    "id": "lian2025affectgpt",
    "patch_type": "update_existing",
    "venue": "ICML 2025 (Oral)",
    "paper_url": "https://openreview.net/forum?id=xmbdACI0xu",
    "code_url": "https://github.com/zeroQiaoba/AffectGPT",
    "key_boundary_or_caveat": "Apache 2.0, non-commercial research preview; repo also hosts EMER, OV-MER, EmoPrefer (ICLR 2026), and AffectGPT-RL (NeurIPS 2026)."
  },
  {
    "id": "lian2025affectgptr1",
    "patch_type": "update_existing",
    "authors": "Zheng Lian, Fan Zhang, Yazhou Zhang, Jianhua Tao, et al.",
    "year": 2026,
    "venue": "NeurIPS 2026 (listed as AffectGPT-RL)",
    "code_url": "https://github.com/zeroQiaoba/AffectGPT",
    "one_line_contribution": "Uses EW-based metrics as RL reward functions (GRPO / AffectGPT-R1) to align generative emotion understanding with evaluation."
  },
  {
    "id": "emochat2025",
    "patch_type": "update_existing",
    "title": "From Subtle Hints to Grand Expressions: Mastering Fine-grained Emotions with Dynamic Multimodal Analysis",
    "venue": "ACM MM 2025"
  },
  {
    "id": "omniemotion",
    "patch_type": "update_existing",
    "title": "Omni-Emotion: Extending Video MLLM with Detailed Face and Audio Modeling for Multimodal Emotion Analysis",
    "year": 2025,
    "venue": "arXiv",
    "arxiv_id": "2501.09502",
    "paper_url": "https://arxiv.org/html/2501.09502v1",
    "non_text_encoders": "Whisper-large-v3 (16kHz, 128-ch mel, stride-3 pooling) + general vision encoder + facial encoder"
  },
  {
    "id": "lightmer2026",
    "patch_type": "update_existing",
    "title": "Do We Really Need Multimodal Emotion Language Models Larger Than 1B Parameters?",
    "arxiv_id": "2607.12787",
    "paper_url": "https://arxiv.org/html/2607.12787v2"
  },
  {
    "id": "semmsa2026",
    "patch_type": "update_existing",
    "arxiv_id": "2609.30238",
    "paper_url": "https://arxiv.org/html/2609.30238v2",
    "code_url": "https://github.com/peacelwh/SemMSA",
    "one_line_contribution": "Addresses intra-modal missingness via latent semantics and spectral separation; verified tables across MOSI/MOSEI/SIMS."
  },
  {
    "id": "emotionhallucer2026",
    "patch_type": "update_existing",
    "title": "EmotionHallucer: Evaluating Emotion Hallucinations in Multimodal Large Language Models",
    "year": 2026,
    "venue": "ICLR 2026"
  },
  {
    "id": "cmc2025",
    "patch_type": "update_existing",
    "key_boundary_or_caveat": "arXiv:2510.20256v1 names method CMC while unversioned HTML names method UMC; pin version before citing."
  },
  {
    "id": "emotionllamav2_2026",
    "patch_type": "new",
    "category": "C4",
    "secondary_categories": ["C9"],
    "title": "Emotion-LLaMAv2 and MMEVerse: A New Framework and Benchmark for Multimodal Emotion Understanding",
    "authors": null,
    "year": 2026,
    "venue": "arXiv",
    "status": "Preprint",
    "paper_url": "https://arxiv.org/html/2601.16449v2",
    "arxiv_id": "2601.16449",
    "code_url": "https://github.com/ooochen-30/Emotion-LLaMA-v2",
    "paradigm": "Full-FT MLLM",
    "backbone_llm": null,
    "non_text_encoders": "Conv-Attention pre-fusion + Modal Adapter",
    "datasets": ["MMEVerse"],
    "alignment": "Raw-Video",
    "one_line_contribution": "Introduces MMEVerse consolidating 12 emotion datasets and a Perception-to-Cognition training framework.",
    "key_boundary_or_caveat": "Authors and LLM backbone name not printed in retrieved excerpt."
  },
  {
    "id": "nanoemox2026",
    "patch_type": "new",
    "category": "C4",
    "secondary_categories": ["C7"],
    "title": "Nano-EmoX: Unifying Multimodal Emotional Intelligence from Perception (subtitle truncated)",
    "authors": null,
    "year": 2026,
    "venue": "CVPR 2026",
    "status": "Published",
    "paper_url": "https://arxiv.org/html/2603.02123",
    "arxiv_id": "2603.02123",
    "code_url": "https://github.com/waHAHJIAHAO/Nano-EmoX",
    "paradigm": "Full-FT MLLM",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "Raw-Video",
    "one_line_contribution": "Applies staged alignment, fusion, and multitask adaptation for unified emotion, intent, and empathic interaction.",
    "key_boundary_or_caveat": "Full subtitle, authors, and benchmark table not printed in excerpt."
  },
  {
    "id": "oneemo2026",
    "patch_type": "new",
    "category": "C4",
    "secondary_categories": ["C5"],
    "title": "OneEmo: A Unified Multimodal Reasoning Model for Emotion Perception, Understanding, and Interaction",
    "authors": null,
    "year": 2026,
    "venue": "arXiv (Aug 2026)",
    "status": "Preprint",
    "paper_url": "https://arxiv.org/html/2608.06013v1",
    "arxiv_id": "2608.06013",
    "code_url": "https://github.com/waHAHJIAHAO/OneEmo",
    "paradigm": "Reasoning/CoT/RL",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["EmoWorld-130K"],
    "alignment": "Raw-Video",
    "one_line_contribution": "Unifies sentiment, basic/OV emotion, sarcasm, humor, and empathetic dialogue via Emo-Chord GRPO training.",
    "key_boundary_or_caveat": "Authors and base model name not printed in excerpt."
  },
  {
    "id": "hazarika2020misa",
    "patch_type": "new",
    "category": "C1",
    "secondary_categories": [],
    "title": "MISA: Modality-Invariant and -Specific Representations for Multimodal Sentiment Analysis",
    "authors": "Devamanyu Hazarika, Roger Zimmermann, Soujanya Poria",
    "year": 2020,
    "venue": "ACM MM 2020",
    "status": "Published",
    "paper_url": "https://www.researchgate.net/publication/346173253_MISA_Modality-Invariant_and_-Specific_Representations_for_Multimodal_Sentiment_Analysis",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": "BERT",
    "non_text_encoders": "librosa / OpenFace (in MMSA)",
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS"],
    "alignment": "Both",
    "one_line_contribution": "Disentangles multimodal inputs into modality-invariant and modality-specific subspaces prior to fusion.",
    "key_boundary_or_caveat": "Foundational pre-LLM baseline; exact original repo URL not captured in excerpt."
  },
  {
    "id": "zhang2023almt",
    "patch_type": "new",
    "category": "C1",
    "secondary_categories": [],
    "title": "ALMT (Adaptive Hyper-modality Learning, full title not printed)",
    "authors": "Zhang et al.",
    "year": 2023,
    "venue": null,
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": "BERT",
    "non_text_encoders": "librosa / OpenFace (in unaligned protocols)",
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS"],
    "alignment": "Unaligned",
    "one_line_contribution": "Uses multi-scale language features via Adaptive Hyper-modality Learning (AHL) to filter conflicting non-verbal cues.",
    "key_boundary_or_caveat": "Full title, venue (not printed in retrieved excerpts), and official URL require direct lookup."
  },
  {
    "id": "sun2022cubemlp",
    "patch_type": "new",
    "category": "C1",
    "secondary_categories": [],
    "title": "CubeMLP: An MLP-based model for multimodal sentiment analysis and depression estimation",
    "authors": "Sun et al.",
    "year": 2022,
    "venue": null,
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Mixes multimodal features across three axes using lightweight MLP units.",
    "key_boundary_or_caveat": "Venue, paper URL, and code URL not printed in retrieved excerpts."
  },
  {
    "id": "wang2023tetfn",
    "patch_type": "new",
    "category": "C1",
    "secondary_categories": [],
    "title": "TETFN: A Text Enhanced Transformer Fusion Network for Multimodal Sentiment Analysis",
    "authors": "Wang et al.",
    "year": 2023,
    "venue": null,
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": "https://github.com/thuiar/MMSA",
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS", "CH-SIMSv2"],
    "alignment": "N/A",
    "one_line_contribution": "Learns unified representations via text-enhanced cross-modal transformer mapping.",
    "key_boundary_or_caveat": "Code URL points to thuiar/MMSA integration; original venue/URL not printed in excerpts."
  },
  {
    "id": "sun2023emtdlfr",
    "patch_type": "new",
    "category": "C1",
    "secondary_categories": ["C6"],
    "title": "EMT-DLFR (full title not printed)",
    "authors": "Sun et al.",
    "year": 2023,
    "venue": null,
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS", "CH-SIMSv2"],
    "alignment": "N/A",
    "one_line_contribution": "Applies Siamese representation learning to align complete and incomplete multimodal semantics.",
    "key_boundary_or_caveat": "Full title, venue, and URLs not printed in retrieved excerpts."
  },
  {
    "id": "huang2024tmbl",
    "patch_type": "new",
    "category": "C1",
    "secondary_categories": [],
    "title": "TMBL: Transformer-based multimodal binding learning model for multimodal sentiment analysis",
    "authors": "Huang et al.",
    "year": 2024,
    "venue": null,
    "status": "Published",
    "paper_url": "https://www.researchgate.net/publication/376927751_TMBL_Transformer-based_multimodal_binding_learning_model_for_multimodal_sentiment_analysis",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["CH-SIMSv2"],
    "alignment": "N/A",
    "one_line_contribution": "Applies dual and triple binding mechanisms to learn modality-specific and modality-invariant features.",
    "key_boundary_or_caveat": "Venue and exact baseline table not visible in excerpt."
  },
  {
    "id": "hcgmoe2026",
    "patch_type": "new",
    "category": "C1",
    "secondary_categories": ["C7"],
    "title": "HCG-MoE (full title not printed in HTML excerpt)",
    "authors": null,
    "year": 2026,
    "venue": "arXiv (Dec 2026)",
    "status": "Preprint",
    "paper_url": "https://arxiv.org/html/2612.29280v1",
    "arxiv_id": "2612.29280",
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": "BERT-base-uncased / BERT-base-Chinese",
    "non_text_encoders": "librosa, OpenFace",
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS"],
    "alignment": "Unaligned",
    "one_line_contribution": "Reaches 0.687 MAE / 49.91 Acc-7 (MOSI) and 0.520 MAE / 54.54 Acc-7 (MOSEI) under unaligned MMSA protocol.",
    "key_boundary_or_caveat": "Full title, authors, and code URL omitted in excerpt; non-LLM MoE baseline."
  },
  {
    "id": "htrn2025",
    "patch_type": "new",
    "category": "C1",
    "secondary_categories": [],
    "title": "HTRN (full title not printed in excerpt)",
    "authors": null,
    "year": 2025,
    "venue": "Entropy 2025 (27(8): 834)",
    "status": "Published",
    "paper_url": "https://www.mdpi.com/1099-4300/27/8/834",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS"],
    "alignment": "N/A",
    "one_line_contribution": "Uses text-guided progressive alignment (TAL) and shuffle tokens, reporting 86.3% / 86.7% / 80.3% Acc-2.",
    "key_boundary_or_caveat": "Full title, authors, and Has-0/Non-0 protocol specification not printed in excerpt."
  },
  {
    "id": "kdmsa2025",
    "patch_type": "new",
    "category": "C1",
    "secondary_categories": [],
    "title": "KD-MSA / KAN-MSA (full title not printed)",
    "authors": null,
    "year": 2025,
    "venue": "Symmetry 2025 (17(9): 1401)",
    "status": "Published",
    "paper_url": "https://www.mdpi.com/2073-8994/17/9/1401",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS", "CH-SIMSv2"],
    "alignment": "N/A",
    "one_line_contribution": "Reports 85.89% F1 and 0.5299 MAE on CMU-MOSEI across English and Chinese MSA benchmarks.",
    "key_boundary_or_caveat": "Full title, authors, and exact alignment/F1 definitions not visible in excerpt."
  },
  {
    "id": "lagcauot2026",
    "patch_type": "new",
    "category": "C1",
    "secondary_categories": ["C7"],
    "title": "LA-GCA-UOT (full title not printed)",
    "authors": null,
    "year": 2026,
    "venue": "Entropy 2026 (28(10): 1062)",
    "status": "Published",
    "paper_url": "https://www.mdpi.com/1099-4300/28/10/1062",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": "MMSA pre-extracted features",
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS"],
    "alignment": "N/A",
    "one_line_contribution": "Applies shared-private decoupling with label-aware optimal transport contrastive alignment (0.708 MAE on MOSI).",
    "key_boundary_or_caveat": "Full title and authors not printed in excerpt."
  },
  {
    "id": "gulanbaier2026dpm",
    "patch_type": "new",
    "category": "C1",
    "secondary_categories": [],
    "title": "Multimodal sentiment analysis based on dual perspective modeling",
    "authors": "Tuerhong Gulanbaier, Wang Hao, Wushouer Mairidan",
    "year": 2026,
    "venue": "Multimedia Systems 32:154 (Mar 2026)",
    "status": "Published",
    "paper_url": "https://www.researchgate.net/publication/401553586_Multimodal_sentiment_analysis_based_on_dual_perspective_modeling",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS", "UR-FUNNY"],
    "alignment": "N/A",
    "one_line_contribution": "Combines global and sparse-MoE local features via gated selection; DOI 10.1007/s00530-026-02213-0.",
    "key_boundary_or_caveat": "Exact benchmark scores and code URL not visible in excerpt."
  },
  {
    "id": "scef2026",
    "patch_type": "new",
    "category": "C1",
    "secondary_categories": [],
    "title": "SCEF (full title not printed)",
    "authors": null,
    "year": 2026,
    "venue": "IEEE TAFFC (Early Access)",
    "status": "Accepted",
    "paper_url": "https://www.computer.org/csdl/journal/ta/5555/01/11662382/2j8uBwHbMf6",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CH-SIMS"],
    "alignment": "N/A",
    "one_line_contribution": "Reports 90.85% Acc-2 on CMU-MOSI and 83.00% Acc-2 on CH-SIMS in cross-lingual experiments.",
    "key_boundary_or_caveat": "Full title, authors, features, and Has-0/Non-0 protocol not visible in IEEE preview."
  },
  {
    "id": "li2025thne",
    "patch_type": "new",
    "category": "C6",
    "secondary_categories": [],
    "title": "t-HNE: A Text-guided Hierarchical Noise Eliminator for Multimodal Sentiment Analysis",
    "authors": "Li and Li",
    "year": 2025,
    "venue": "COLING 2025 (pp. 2834-2844)",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Eliminates irrelevant visual and acoustic noise via text-guided hierarchical filtering.",
    "key_boundary_or_caveat": "First names, URL, and metrics not printed in citing bibliography."
  },
  {
    "id": "mpid2025",
    "patch_type": "new",
    "category": "C1",
    "secondary_categories": [],
    "title": "MPID: A Modality-Preserving and Interaction-Driven Fusion Network for Multimodal Sentiment Analysis",
    "authors": null,
    "year": 2025,
    "venue": "COLING 2025 (pp. 4313-4322)",
    "status": "Published",
    "paper_url": "https://aclanthology.org/2025.coling-main.291.pdf",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS"],
    "alignment": "N/A",
    "one_line_contribution": "Balances modality preservation and interaction-driven fusion across MOSI, MOSEI, and CH-SIMS.",
    "key_boundary_or_caveat": "Authors and full table header cut off in excerpt."
  },
  {
    "id": "mabsa_legacy_bridges",
    "patch_type": "new",
    "category": "C8",
    "secondary_categories": [],
    "title": "Classic MABSA Reference Set (TomBERT, ESAFN, CapTrBERT, JML, VLP-MABSA, CMMT, AoM, AETS, MABSA-RL, CLAMP, DEQA)",
    "authors": null,
    "year": 2025,
    "venue": "Multiple (IJCAI'19, TASLP'20, ACM MM'21, EMNLP'21, ACL'22, IPM'22, ACL'23, AAAI'25)",
    "status": "Published",
    "paper_url": "https://arxiv.org/html/2612.00684v1",
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["Twitter-2015", "Twitter-2017"],
    "alignment": "Image-Text",
    "one_line_contribution": "Standard MABSA/MASC baseline suite whose JMASA F1 and MASC Acc/m-F1 appear in ACER and MulCoT-RD tables.",
    "key_boundary_or_caveat": "Placeholder grouped record because full titles/URLs were not returned individually; note citation-year conflict for JML (2021 vs 2022) and MABSA-RL (2024 vs 2025)."
  },
  {
    "id": "mosear2025",
    "patch_type": "new",
    "category": "C6",
    "secondary_categories": ["C5", "C9"],
    "title": "MoSEAR / CA-MER: Benchmarking and Bridging Emotion Conflicts for Multimodal Emotion Reasoning",
    "authors": null,
    "year": 2025,
    "venue": "ACM MM 2025",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Reasoning/CoT/RL",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "Raw-Video",
    "one_line_contribution": "Benchmarks and bridges cross-modal emotion conflicts for multimodal emotion reasoning.",
    "key_boundary_or_caveat": "Listed under both MoSEAR and CA-MER in Awesome-Affective-Intelligence-in-MLLMs; URLs/authors pending."
  },
  {
    "id": "feallm2025",
    "patch_type": "new",
    "category": "C4",
    "secondary_categories": ["C5"],
    "title": "FEALLM: Advancing Facial Emotion Analysis in Multimodal Large Language Models with Emotional Synergy and Reasoning",
    "authors": null,
    "year": 2025,
    "venue": "ACM MM 2025",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Full-FT MLLM",
    "backbone_llm": null,
    "non_text_encoders": "Facial encoder",
    "datasets": [],
    "alignment": "Raw-Video",
    "one_line_contribution": "Advances MLLM facial emotion analysis with emotional synergy and reasoning.",
    "key_boundary_or_caveat": "Adjacent FER/MLLM work; authors and URLs not printed in awesome list."
  },
  {
    "id": "affectivecot2025",
    "patch_type": "new",
    "category": "C5",
    "secondary_categories": [],
    "title": "Affective-CoT: Decomposing Multimodal Emotion Reasoning through a Hierarchical Cognitive Workflow",
    "authors": null,
    "year": 2025,
    "venue": "ACM MM 2025",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Reasoning/CoT/RL",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Decomposes multimodal emotion reasoning via a hierarchical cognitive CoT workflow.",
    "key_boundary_or_caveat": "Listed in Awesome-Affective-Intelligence-in-MLLMs; URLs/authors not printed."
  },
  {
    "id": "agentmer2025",
    "patch_type": "new",
    "category": "C5",
    "secondary_categories": [],
    "title": "Agent-MER: A Cognitive Agent with Hierarchical Deliberation for Open-Vocabulary Multimodal Emotion Recognition",
    "authors": "Lai et al.",
    "year": 2025,
    "venue": "ACM MM 2025",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Reasoning/CoT/RL",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "Raw-Video",
    "one_line_contribution": "Uses a hierarchical-deliberation cognitive agent for open-vocabulary multimodal emotion recognition.",
    "key_boundary_or_caveat": "Open-vocabulary MER (adjacent to MSA); exact URLs not printed."
  },
  {
    "id": "mermaid2025",
    "patch_type": "new",
    "category": "C5",
    "secondary_categories": [],
    "title": "MERMAID: Multi-perspective Self-reflective Agents with Generative Augmentation for Emotion Recognition",
    "authors": null,
    "year": 2025,
    "venue": "EMNLP 2025",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Reasoning/CoT/RL",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Combines multi-perspective self-reflective agents with generative augmentation for emotion recognition.",
    "key_boundary_or_caveat": "Listed in Awesome-Affective-Intelligence-in-MLLMs; URLs/authors pending."
  },
  {
    "id": "fires2025",
    "patch_type": "new",
    "category": "C5",
    "secondary_categories": [],
    "title": "FIRES: Flexible Thinking for Multimodal Emotional Support Conversation via Reinforcement Learning",
    "authors": "Wang et al.",
    "year": 2025,
    "venue": "Findings of EMNLP 2025",
    "status": "Findings",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Reasoning/CoT/RL",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Applies RL for flexible thinking in multimodal emotional support conversations.",
    "key_boundary_or_caveat": "Adjacent MESC dialogue task; exact URLs pending."
  },
  {
    "id": "mmeemotion2026",
    "patch_type": "new",
    "category": "C9",
    "secondary_categories": [],
    "title": "MME-Emotion: A Holistic Evaluation Benchmark for Emotional Intelligence in Multimodal Large Language Models",
    "authors": null,
    "year": 2026,
    "venue": "ICLR 2026",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Analysis/Benchmark",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["MME-Emotion"],
    "alignment": "N/A",
    "one_line_contribution": "Holistic benchmark evaluating emotional intelligence across MLLMs.",
    "key_boundary_or_caveat": "Listed in Awesome-Affective-Intelligence-in-MLLMs; authors/OpenReview URL pending."
  },
  {
    "id": "emoprefer2026",
    "patch_type": "new",
    "category": "C9",
    "secondary_categories": ["C5"],
    "title": "EmoPrefer / EmoPrefer-Bench",
    "authors": "Zheng Lian et al.",
    "year": 2026,
    "venue": "ICLR 2026",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": "https://github.com/zeroQiaoba/AffectGPT",
    "paradigm": "Analysis/Benchmark",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["EmoPrefer-Bench"],
    "alignment": "Raw-Video",
    "one_line_contribution": "Benchmarks MLLMs and prompting techniques on human emotion preference prediction.",
    "key_boundary_or_caveat": "Bundled in zeroQiaoba/AffectGPT; full title not printed in excerpt."
  },
  {
    "id": "cera2026",
    "patch_type": "new",
    "category": "C5",
    "secondary_categories": ["C6"],
    "title": "CERA: Conflict-Explicit Reflective Agent for Multimodal Emotion Reasoning",
    "authors": null,
    "year": 2026,
    "venue": "ICMR 2026",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Reasoning/CoT/RL",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "Raw-Video",
    "one_line_contribution": "Models cross-modal conflicts explicitly within a reflective agent for emotion reasoning.",
    "key_boundary_or_caveat": "Listed in Awesome-Affective-Intelligence-in-MLLMs; authors/URL pending."
  },
  {
    "id": "affectagent2026",
    "patch_type": "new",
    "category": "C5",
    "secondary_categories": [],
    "title": "AffectAgent: Collaborative Multi-Agent Reasoning for Retrieval-Augmented Multimodal Emotion Recognition",
    "authors": null,
    "year": 2026,
    "venue": "arXiv (Apr 2026)",
    "status": "Preprint",
    "paper_url": "https://arxiv.org/html/2604.12735v2",
    "arxiv_id": "2604.12735",
    "code_url": null,
    "paradigm": "Reasoning/CoT/RL",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "Raw-Video",
    "one_line_contribution": "Uses collaborative multi-agent reasoning with retrieval augmentation for multimodal emotion recognition.",
    "key_boundary_or_caveat": "Authors and code URL not printed in excerpt."
  },
  {
    "id": "graphemo2026",
    "patch_type": "new",
    "category": "C4",
    "secondary_categories": ["C5"],
    "title": "GraphEMO: A Graph-Enhanced MLLM for Hierarchical Multimodal Emotion Understanding and Support in Conversations",
    "authors": null,
    "year": 2026,
    "venue": "SIGIR 2026",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Full-FT MLLM",
    "backbone_llm": null,
    "non_text_encoders": "Graph module",
    "datasets": [],
    "alignment": "Raw-Video",
    "one_line_contribution": "Enhances an MLLM with hierarchical graphs for conversational emotion understanding and support.",
    "key_boundary_or_caveat": "Adjacent conversational ERC/ESC; authors/URL pending."
  },
  {
    "id": "tracestreaming2026",
    "patch_type": "new",
    "category": "C7",
    "secondary_categories": ["C6"],
    "title": "TRACE-Streaming: Emotion Understanding in Streaming Video with Trajectory-Aware Reliability",
    "authors": null,
    "year": 2026,
    "venue": "EMNLP 2026",
    "status": "Published",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Training-Free/TTA",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "Raw-Video",
    "one_line_contribution": "Tracks trajectory-aware reliability for streaming-video emotion understanding.",
    "key_boundary_or_caveat": "Listed in Awesome-Affective-Intelligence-in-MLLMs; authors/URL pending."
  },
  {
    "id": "emoomni2026",
    "patch_type": "new",
    "category": "C4",
    "secondary_categories": [],
    "title": "EmoOmni: Bridging Emotional Understanding and Expression in Omni-Modal LLMs",
    "authors": null,
    "year": 2026,
    "venue": "arXiv",
    "status": "Preprint",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Full-FT MLLM",
    "backbone_llm": "Omni-Modal LLM",
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "Raw-Video",
    "one_line_contribution": "Bridges emotional understanding and expressive generation in omni-modal LLMs.",
    "key_boundary_or_caveat": "arXiv ID, authors, and URL not printed in awesome list."
  },
  {
    "id": "longemo2026",
    "patch_type": "new",
    "category": "C5",
    "secondary_categories": ["C9"],
    "title": "LongEmo: Towards Emotion Understanding and Reasoning in Long Videos",
    "authors": null,
    "year": 2026,
    "venue": "arXiv",
    "status": "Preprint",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Reasoning/CoT/RL",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "Raw-Video",
    "one_line_contribution": "Extends MLLM emotion understanding and reasoning to long-form videos.",
    "key_boundary_or_caveat": "arXiv ID, authors, and URL not printed."
  },
  {
    "id": "case2026",
    "patch_type": "new",
    "category": "C7",
    "secondary_categories": ["C3"],
    "title": "CASE: Confusion-Aware Skill Evolution for Frozen Multimodal Emotion Models",
    "authors": null,
    "year": 2026,
    "venue": "arXiv",
    "status": "Preprint",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Training-Free/TTA",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Evolves confusion-aware skills on top of frozen multimodal emotion models.",
    "key_boundary_or_caveat": "arXiv ID, authors, and URL not printed."
  },
  {
    "id": "hmer2026",
    "patch_type": "new",
    "category": "C9",
    "secondary_categories": ["C5"],
    "title": "HMER: Multi-Faceted Evaluation and Mitigation of Emotion Hallucinations in MLLMs",
    "authors": null,
    "year": 2026,
    "venue": "arXiv",
    "status": "Preprint",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Analysis/Benchmark",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Evaluates and mitigates emotion hallucinations in MLLMs across multiple facets.",
    "key_boundary_or_caveat": "arXiv ID, authors, and URL not printed."
  },
  {
    "id": "zhang2024analytic_ctta",
    "patch_type": "new",
    "category": "C7",
    "secondary_categories": ["C6"],
    "title": "Analytic Continual Test-Time Adaptation for Multi-Modality Corruption",
    "authors": "Zhang et al.",
    "year": 2024,
    "venue": "arXiv",
    "status": "Preprint",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": "https://github.com/donghao51/awesome-multimodal-adaptation",
    "paradigm": "Continual",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": [],
    "alignment": "N/A",
    "one_line_contribution": "Adjacent analytic continual TTA method for multi-modality corruption (not MSA-specific).",
    "key_boundary_or_caveat": "Code URL points to survey repo listing; arXiv ID and MSA applicability require verification."
  },
  {
    "id": "peng_beyond_invariance",
    "patch_type": "new",
    "category": "C6",
    "secondary_categories": ["C7"],
    "title": "Beyond Invariance: Factor-wise Selective Treatment of Shifts for Multimodal Learning",
    "authors": "Qiwei Peng",
    "year": null,
    "venue": null,
    "status": "Preprint",
    "paper_url": null,
    "arxiv_id": null,
    "code_url": null,
    "paradigm": "Classic-Bridge",
    "backbone_llm": null,
    "non_text_encoders": null,
    "datasets": ["CMU-MOSI", "CMU-MOSEI", "CH-SIMS"],
    "alignment": "N/A",
    "one_line_contribution": "Reports +1.5/+3.6 OOD Acc/F1 on MOSI and +1.7/+2.7 on MOSEI via factor-wise shift handling.",
    "key_boundary_or_caveat": "Year, venue, and paper URL not visible in excerpt."
  }
]
```

*(附：`Awesome-Affective-Intelligence-in-MLLMs`、`Awesome-Multimodal-Reasoning` 等页还提及了 **`CogEmo` (Oct 2026)**、`UniFER` (2026)、`EchoChat/EmpathyChat` (NeurIPS 2026)、`MoCL` (ICML 2026)、`Reasoning Portability` (arXiv May 2026)、`Multimodal Fusion via Self-Consistent Task-Gradient Fields` (ICML 2026) 以及 `Reliability-Aware MSA Under Missing and Corrupted Modalities` (2026, RG#412268889)，因均缺链接/完整作者或属通用多模态，暂列于备注而不硬塞低完整度 JSON 。)*

---

## Task 3：`datasets_patch.json`（补全切分、新基准与诚实缺失标记）

- 已核实关键新明细：`CMU-MOSI` / `CMU-MOSEI` / `CH-SIMS` 标准 train/val/test 切分（注意 `CMU-MOSEI` 原始剪辑数 `23,453` 与标准切分合计 `22,856` 的历史差异）；新增 **`CMU-MOSEI-OOD`**（2025 ScienceDB）；`MELD` 官方 GitHub、许可与标注规模口径（snippet 仅证实 `>1,400` 对话、`>13,000` 话语，未打印精确 `13,708` 与三集切分）；`MR-Bench-A` ；`MMEVerse` ；`EmoWorld-130K` 。
- **本次未命中精确切分/下载链接（统一留 `null`）**：`OV-MERD` / `MER-Caption`、`MMSD` / `MMSD2.0`、`HFM`、`Memotion` / `Memotion 2`、`UR-FUNNY` 、`MUStARD`、`MC-EIU` 、`CHERMA` 、`MASAD` 、`IEMOCAP` 精确会话/话语数（仅核验其为双人对话 + ≥3 标注者 + SAMs）。

```json
[
  {"id": "cmu_mosi_splits_patch", "patch_type": "update_existing", "train_dev_test": "1284 / 229 / 686 (2199 total; 93 vlogs; 89 speakers)", "source": "Entropy 2025, 27(8):834 Table 2"},
  {"id": "cmu_mosei_splits_patch", "patch_type": "update_existing", "train_dev_test": "16326 / 1871 / 4659 (22856 total; 23453 raw clips in 3228 videos, 1000 speakers)", "caveat": "Discrepancy between 23,453 raw annotated clips and 22,856 standard split sum.", "source": "Entropy 2025, 27(8):834 Table 2"},
  {"id": "ch_sims_splits_patch", "patch_type": "update_existing", "train_dev_test": "1368 / 456 / 457 (2281 total; 60 raw videos)", "source": "Entropy 2025, 27(8):834 Table 2"},
  {"id": "cmu_mosei_ood", "patch_type": "new", "year": 2025, "venue": "Science Data Bank V1", "language": "en", "modalities": ["text", "audio", "video"], "train_dev_test": null, "label_schema": "OOD test partitions for Acc-2 (CMU-MOSEI*) and Acc-7 (CMU-MOSEI**)", "download_url": "https://cstr.cn/31253.11.sciencedb.j00133.00608", "caveat": "Constructed via adaptive simulated annealing to shift word-emotion correlation."},
  {"id": "meld", "patch_type": "new", "year": 2018, "venue": "arXiv:1810.02508", "language": "en", "modalities": ["text", "audio", "video"], "scale": ">1400 dialogues, >13000 utterances (exact 13708 / train-dev-test counts not in excerpt)", "label_schema": "discrete emotions (3 annotators watching video) + 3-class sentiment (pos/neg/neu)", "download_url": "https://github.com/declare-lab/MELD", "caveat": "GPL-3.0; Friends sitcom multi-party dialogues; 89 utterances (11 dialogues) dropped on full disagreement; original EmotionLines text-only Fleiss kappa = 0.34."},
  {"id": "iemocap", "patch_type": "new", "year": null, "venue": null, "language": "en", "modalities": ["text", "audio", "video"], "train_dev_test": null, "label_schema": "categorical emotions (>=3 annotators) + SAMs", "download_url": null, "caveat": "Acted dyadic conversations (domain differs from YouTube monologues); exact counts and USC URL not verified in excerpt."},
  {"id": "cherma", "patch_type": "new", "year": null, "venue": null, "language": "zh", "modalities": ["text", "audio", "video"], "train_dev_test": null, "label_schema": "discrete emotions (ERC)", "download_url": null, "caveat": "Cited via MSE-Adapter (Sun et al.); exact year, counts, and download URL not verified."},
  {"id": "mr_bench_a", "patch_type": "new", "year": 2026, "venue": "arXiv:2611.20349", "language": "en/zh", "modalities": ["text", "audio", "video"], "scale": "Every test sample of CMU-MOSI, CMU-MOSEI, CH-SIMS, CH-SIMSv2", "label_schema": "LS vs NS typed via unimodal confidence |u| >= kappa (0.2 on [-1,1]; 0.5 on [-3,3])", "download_url": "https://peacelwh.github.io/CoVeR/", "caveat": "Diagnostic partition overlaid on existing test sets."},
  {"id": "mmeverse", "patch_type": "new", "year": 2026, "venue": "arXiv:2601.16449", "language": null, "modalities": ["text", "audio", "video"], "scale": "Consolidates 12 datasets (exact total count null)", "label_schema": "unified multimodal descriptions (audio, visual clues, AUs) + categorical emotions", "download_url": "https://github.com/ooochen-30/Emotion-LLaMA-v2", "caveat": "Original train splits -> MMEVerse-Train; val/test -> MMEVerse-Bench."},
  {"id": "emoworld_130k", "patch_type": "new", "year": 2026, "venue": "arXiv:2608.06013", "language": null, "modalities": ["text", "audio", "video"], "scale": "130K (implied by name; split breakdown null)", "label_schema": "multi-task emotion perception, understanding, and interaction", "download_url": "https://github.com/waHAHJIAHAO/OneEmo", "caveat": "Requires conversion into ms-swift multimodal message format."},
  {"id": "masad", "patch_type": "new", "year": null, "venue": null, "language": null, "modalities": ["image", "text"], "train_dev_test": null, "label_schema": "binary {negative, positive} aspect-level", "download_url": null, "caveat": "Exact counts, year, and URL not verified."},
  {"id": "mc_eiu", "patch_type": "new", "year": null, "venue": null, "language": null, "modalities": ["text", "audio", "video"], "train_dev_test": null, "label_schema": "joint emotion and intent understanding", "download_url": null, "caveat": "Reference name only; exact stats and URL not verified."},
  {"id": "unretrieved_datasets_status", "patch_type": "placeholder_null", "datasets": {"OV-MERD / MER-Caption": null, "MMSD / MMSD2.0": null, "HFM": null, "Memotion / Memotion 2": null, "UR-FUNNY": null, "MUStARD": null}, "note": "No verified scale/split/URL returned in Pass 2 excerpts."}
]
```

---

## Task 4：鲁棒性 / 持续学习协议与 2027 顶会截稿日

### 4.1 缺失模态、噪声与 TTA/持续学习协议核验

- **`CMPL`（`arXiv:2608.20019`）— IMSAUMC 未见模态组合协议**：定义 7 种非空模态子集提示：单模态 $P_u = \{\hat{P}_1, \hat{P}_2, \hat{P}_3\}$、双模态 $P_d = \{\hat{P}_4, \hat{P}_5, \hat{P}_6\}$、全模态 $P_f = \{\hat{P}_7\}$，用于测试训练阶段隐藏某些组合（如 `{A,V}` 与 `{T,A,V}`）时推理期的泛化能力；具体 $\eta$ 扫描值 `null` 。
- **`MoLAN`（Findings ACL 2026）— 模态分块动态去噪**：按 $P = m_v / k^*_v, Q = n_v / j^*_v$ 将视觉/声学张量分块，动态赋予去噪强度并注入跨模态注意力掩码；具体 SNR / 丢弃率表格 `null` 。
- **`SemMSA`（`arXiv:2609.30238v2`）— 模态内缺失（Intra-Modal Missingness）**：在模态内部随机腐蚀部分 token、视频帧或声学片段（完整定量表已写入 `leaderboards_patch.json` 的 `missing_modality_intramodal`）；表头对应的确切缺失率 $\eta$ 数值在摘要中未显示 。
- **Reliability-Aware MSA（2026, RG#412268889）**：在 `CMU-MOSI` / `CMU-MOSEI` 官方说话人独立划分下提出统一协议（`Non-0` 二分类、固定缺失模式、分级腐蚀、未见算子、校准与选择性预测），但具体数值表未获取 。
- **`MPLMM`（ACL 2024）、`RCAP`（AAAI 2026）、`UCEA`（Findings ACL 2026）**：具体 $\eta$ 扫描表与 SNR/dB 分档表在本次摘录中均未暴露（`null`）。
- **TTA 与持续学习指标（`TTA-MSA` AAAI 2025、`Smoothing the Shift` ICLR 2025、`Continual Prompt` NAACL 2025、`MM-TTA` CVPR 2026）**：论文元数据已确认，但具体的 `AIA`、`BWT` / 遗忘率、端到端适应延迟数值均不在检索摘要中（`null`）。

### 4.2 2027 顶会官方截稿日历（截至 2026-12-20）

| 会议 | 状态 | 摘要截稿 | 全文截稿 | 通知 / 会期与地点 | 来源可靠性与官方 URL |
| --- | --- | --- | --- | --- | --- |
| **ICML 2027** | **开放中** | **2027-01-14** AoE（锁作者名单） | **2027-01-22** AoE（站点 01-08 开放） | 一阶段拒稿 02-23；终审 **05-03**；Camera-ready **05-28**；会期 **2027-07-31 至 08-06**（里约热内卢） | **官方** (`icml.cc/Conferences/2027/CallForPapers`, `/Dates`, `/AuthorInstructions`) |
| **ACL 2027 (ARR)** | **开放中** | 无独立摘要 | **ARR: 2027-01-04** AoE | Commitment 与通知官方均为 `TBD`（第三方称 03-15 未证实）；会期 **2027-08-17 至 08-22**（京都） | **官方** (`aclweb.org/portal/content/acl-2027-first-call-papers`)；Commitment 第三方未证实 |
| **ICLR 2027** | **已截止** | 2026-09-18 | 2026-09-25 | 评审 2026-11-05；终审 2026-12-16；会期 **2027-04-26 至 04-30**（旧金山，建议复核场馆） | 第三方汇总 (`saiconference.com`, `opencurious.com`) |
| **ICLR 2028** | 未公布 | `null` | `null` | `null` | 无官方公告 |
| **NeurIPS 2027** | **未公布** | `null` | `null`（第三方按去年推算 2027-05-21，非官方） | 去年参照：05-04 摘要 / 05-06 全文；传欧洲举办城市待定 | 官方未发 CfP (`saiconference.com`, `opencurious.com`) |
| **ACM MM 2027** | **未公布** | `null` | `null`（`trybibby` 估 `[EST.]` **2027-04-09 11:59 UTC**） | 估 2027-10/11，地点待定 | 非官方预估 (`trybibby.com`) |
| **ICCV 2027** | 未检索到 | `null` | `null` | `null` | 本次未命中（提示：`trybibby` 误标 `ECCV 2027 [EST.]`，奇偶年可疑，已剔除） |
| **EMNLP 2027** | **未公布** | `null` | `null` | `null` | 无 2027 官方公告 |
| **IJCAI 2027**（邻近） | **开放中** | **2027-01-04** | **2027-01-11** | 会期 **2027-08-07 至 08-13**（京都） | 第三方汇总 (`saiconference.com`) |
| **AAAI-27 / CVPR 2027**（邻近） | **已截止** | 2026-07-21 / 11-10 | 2026-07-28 / 11-16 | AAAI 2027-02-16 蒙特利尔；CVPR 终审 02-25，2027-06-20 西雅图 | 第三方汇总 (`saiconference.com`, `opencurious.com`) |

*注：`ICML 2027` 官方提醒无机构邮箱的新 OpenReview 账号需在 **2026-12-31 AoE** 前注册，并首次启用**两阶段审稿**、**贡献类型勾选**与单一 LLM 辅助审稿政策（Policy B）；Camera-ready 正文 9 页上限、20 MB，不再接收补充材料 。*

---

## BibTeX Patch（`bibtex/references_patch.bib`，仅含已核验字段）

来源分别核验自 `arXiv:2502.12478` / AAAI 2025 、`MISA` 、`AffectGPT` / `AffectGPT-R1` 、`Emotion-LLaMAv2` 、`Omni-Emotion` 、`Nano-EmoX` 、`OneEmo` 、`SemMSA` 、`HCG-MoE` 、`MELD` 、`DPM` 、`Light-MER` 、`AffectAgent` 。

```bibtex
@inproceedings{hazarika2020misa,
  title={MISA: Modality-Invariant and -Specific Representations for Multimodal Sentiment Analysis},
  author={Hazarika, Devamanyu and Zimmermann, Roger and Poria, Soujanya},
  booktitle={Proceedings of the 28th ACM International Conference on Multimedia (MM '20)},
  year={2020}
}

@article{poria2018meld,
  title={MELD: A Multimodal Multi-Party Dataset for Emotion Recognition in Conversations},
  journal={arXiv preprint arXiv:1810.02508},
  year={2018},
  url={https://arxiv.org/html/1810.02508v6}
}

@inproceedings{yang2025mseadapter_v2,
  title={MSE-Adapter: A Lightweight Plugin Endowing LLMs with the Capability to Perform Multimodal Sentiment Analysis and Emotion Recognition},
  author={Yang, Yang and Dong, Xunde and Qiang, Yupeng},
  booktitle={Proceedings of the AAAI Conference on Artificial Intelligence},
  volume={39},
  number={24},
  pages={25642--25650},
  year={2025},
  eprint={2502.12478},
  archivePrefix={arXiv},
  url={https://ojs.aaai.org/index.php/AAAI/article/view/34755/36910}
}

@inproceedings{lian2025affectgpt,
  title={AffectGPT: A New Dataset, Model, and Benchmark for Emotion Understanding with Multimodal Large Language Models},
  author={Lian, Zheng},
  booktitle={Proceedings of the International Conference on Machine Learning (ICML)},
  year={2025},
  url={https://openreview.net/forum?id=xmbdACI0xu},
  note={Oral; additional co-authors omitted in source preview}
}

@article{omniemotion2025,
  title={Omni-Emotion: Extending Video MLLM with Detailed Face and Audio Modeling for Multimodal Emotion Analysis},
  journal={arXiv preprint arXiv:2501.09502},
  year={2025},
  url={https://arxiv.org/html/2501.09502v1}
}

@article{emotionllamav2_2026,
  title={Emotion-LLaMAv2 and MMEVerse: A New Framework and Benchmark for Multimodal Emotion Understanding},
  journal={arXiv preprint arXiv:2601.16449},
  year={2026},
  url={https://arxiv.org/html/2601.16449v2}
}

@article{gulanbaier2026dpm,
  title={Multimodal sentiment analysis based on dual perspective modeling},
  author={Gulanbaier, Tuerhong and Hao, Wang and Mairidan, Wushouer},
  journal={Multimedia Systems},
  volume={32},
  pages={154},
  year={2026},
  doi={10.1007/s00530-026-02213-0}
}

@article{lightmer2026,
  title={Do We Really Need Multimodal Emotion Language Models Larger Than 1B Parameters?},
  journal={arXiv preprint arXiv:2607.12787},
  year={2026},
  url={https://arxiv.org/html/2607.12787v2}
}

@article{oneemo2026,
  title={OneEmo: A Unified Multimodal Reasoning Model for Emotion Perception, Understanding, and Interaction},
  journal={arXiv preprint arXiv:2608.06013},
  year={2026},
  url={https://arxiv.org/html/2608.06013v1}
}

@article{semmsa2026,
  title={SemMSA: Latent Semantic-Aided Robust Multimodal Sentiment Analysis with Incomplete Data},
  journal={arXiv preprint arXiv:2609.30238},
  year={2026},
  url={https://arxiv.org/html/2609.30238v2}
}

@article{hcgmoe2026,
  title={HCG-MoE (full title unavailable in excerpt)},
  journal={arXiv preprint arXiv:2612.29280},
  year={2026},
  url={https://arxiv.org/html/2612.29280v1}
}

@article{affectagent2026,
  title={AffectAgent: Collaborative Multi-Agent Reasoning for Retrieval-Augmented Multimodal Emotion Recognition},
  journal={arXiv preprint arXiv:2604.12735},
  year={2026},
  url={https://arxiv.org/html/2604.12735v2}
}
```
