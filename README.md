# Beyond Thumbs Down
### Negative Steam Reviews, Game Systems, and Change Over Time

HCDE 410 · Final project (A7) · Wangshu Gao

**Start here: [Read the A7 report notebook](HCDE410_A4_Proposal.ipynb).** You can read the report and its figures directly on GitHub without downloading anything.

This study asks what players criticize in negative Steam reviews of *Sid Meier's Civilization VI*, how specific their feedback is, and how review language varies across five points in the game's development. The study includes only negative Steam recommendations written in English, not positive reviews. It uses 200 selected reviews from five date-window collections. The notebook includes the background, research questions, methods, analysis code, provisional findings, discussion, conclusion, and references.

**Current status:** Data collection and sampling are complete. The 200-review first-pass coding is **provisional**; the coding guide is being refined using a small human-coded pilot. The figures should not yet be treated as final validated findings.

## Dataset

Steam's official [review API](https://partner.steamgames.com/doc/webapi/IUserReviewsService) returned **3,191 negative, English-labeled reviews** across the selected windows (2017, 2018, 2019, 2020, 2026). After verifying each period's retrieval count, the project selected **40 reviews and 10 reserves per period** with fixed random seeds. Five unusable comments were replaced from the reserve lists, leaving 200 selected texts.

The public [study table](data/study_sample_200.csv) is a supporting dataset, not the main report. It contains one row per selected review: pseudonymous ID, period, review/edit dates, playtime, later review-account metadata, and first-pass feedback and topic labels. The **six-family** issue labels are approximate mappings from the original first-pass tags; they are not yet verified thematic codes. [Coding guide](CODEBOOK.md).

The public CSV can be downloaded directly from GitHub. The original review texts can be collected through the Steam API using the scripts below, although live results may differ from the original snapshot.

## How the reviews are coded

The first-pass labels come from AI-assisted reading of each review's text and context, not a keyword filter. F0 means general dissatisfaction, F1 identifies a problem, F2 requests an improvement, and F3 proposes a concrete remedy. Each review receives one F level and can receive multiple issue labels. I independently annotated 12 reviews during the pilot. After refining the coding guide, I will use AI to recode the full sample and independently check a small additional subset rather than manually recode every review. The separate literal search for references to *Civilization V* is only a screening step, not a thematic classification.

| File | Use |
|---|---|
| [Main report notebook](HCDE410_A4_Proposal.ipynb) | Report and all analysis/plotting code |
| [Public study table](data/study_sample_200.csv) | 200 reviews' nonidentifying metadata and provisional codes |
| [Sampling manifest](data/stratified_collection_manifest.json) | Original date windows, API filters, seed, and matching counts |
| [Metadata availability](data/reviewer_metadata_availability.json) | Separate December 2, 2026 snapshot; 200/200 sampled records matched |
| [Exclusion log](data/exclusions.csv) | Five excluded reviews and deterministic replacements |
| [Coding guide](CODEBOOK.md) | F0–F3 definitions, topic families, and review rules |

The original review text and identifying review IDs are **not** in the public analysis CSV. The original frame, selected review texts, and a later metadata snapshot have encrypted research archives in [data_encrypted/](data_encrypted/); the decryption key is held separately. The MIT license covers original project code and writing, not third-party Steam data.

## Reproduce the analysis

Install Python 3.11+ and run from the repository root:

```bash
python -m pip install -r requirements.txt
jupyter lab HCDE410_A4_Proposal.ipynb
```

Run the notebook cells in order. The published figures use the public CSV and **do not need an API key, a private archive, or internet access**.

To repeat the original data retrieval on a network-enabled machine:

```bash
python scripts/collect_stratified_200.py
python scripts/collect_reviewer_context.py
```

These scripts use the API, query the five periods, and encrypt the text/ID records before publishing any derived data. Live Steam totals can change, so a new run may not reproduce the exact November/December snapshots. To reconstruct the original 200 texts for authorized private research, decrypt the selected-text archive with your separately held private key using [decrypt_archive.py](scripts/decrypt_archive.py), then run [apply_screening.py](scripts/apply_screening.py). Do not upload the resulting CSV.

## Interpretation and limitations

The study samples only **negative, English-labeled Steam reviews**. The five strata have equal sample sizes rather than sample sizes proportional to the Steam review population. Reviews can be edited after posting, and dates do not establish DLC ownership or exposure to particular patches. Additional author statistics, such as lifetime *Civ VI* hours, were retrieved in December 2026 and should not be treated as historical values.

The initial feedback-specificity results (F0 36, F1 130, F2 29, F3 5) come from an **AI-assisted first pass**. The human-coded pilot informs the revised guide; a separate small spot-check is planned. The full sample will remain AI-assisted, not individually human-verified. The Notebook identifies this distinction and documents AI assistance in its conclusion. History of earlier A4/A5 drafts and exploratory pilots is preserved in Git commits without cluttering the current report.

## Submission

Submit this repository URL to Canvas by **Friday, December 11, 2026, 10:00 p.m.** The notebook itself is the A7 report; the code, public data, coding guide, and license are included here.
