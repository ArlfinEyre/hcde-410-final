# Beyond Gameplay
### Understanding Negative Steam Reviews of Civilization VI

HCDE 410 · Final project (A7) · Wangshu Gao

**Start here: [Read the A7 report notebook](HCDE410_A4_Proposal.ipynb).** The report and its figures are visible on GitHub.

This study examines what players criticize in negative Steam reviews of *Sid Meier's Civilization VI*, how specific their feedback is, and how complaints vary across five periods. The sample contains 200 English-language negative reviews, 40 per period. All 200 reviews have been coded using the revised guide, and the separate 40-record human verification is complete. The notebook uses the retained final coding.

## Data

I collected 3,191 reviews from the [Steam User Reviews API](https://partner.steamgames.com/doc/webapi/IUserReviewsService) across selected date windows in 2017, 2018, 2019, 2020 and 2026. I sampled 40 primary reviews and 10 reserves per period without replacement using fixed seeds 410–414. Negative means the author's Not Recommended vote (`voted_up=false`). Four primary reviews were replaced with reserves from the same periods. An initially excluded short reaction was restored during the sampling audit.

[**Download the 200-review dataset (CSV)**](data/study_sample_200.csv). It contains the review texts collected on November 26, 2026, project sample IDs, dates, playtime, reviewer metadata and final codes. Steam account IDs and source review IDs are omitted.

## How the reviews are coded

The [coding guide](CODEBOOK.md) defines four feedback levels: F0 (general reaction), F1 (specific problem), F2 (improvement request), and F3 (specific remedy). Each review receives one F level and may receive several issue labels. I used a collaborative human–AI coding process. ChatGPT coded the full sample, and I independently annotated 22 of the same reviews for feedback specificity and interpretation. I compared our judgments, discussed disagreements with ChatGPT and refined the coding rules. ChatGPT then applied the revised guide to all 200 reviews. The 22 annotations are retained in a single private comparison record, with the original human and AI judgments and the final labels kept distinct. The comparison was used to improve the coding strategy; it is not an independent reliability test of the revised labels. I subsequently reviewed 40 revised records (eight per period, IDs 001–008), including four calibration records. The [verification record](data/human_verification.md) documents the observations and interpretation decisions. The audit clarified the limits of F0–F3; no coding labels were changed. It was not a blind recoding exercise or an accuracy test. The dataset contains `feedback_level`, `issue_tags`, `framing`, `coding_note` and `coding_uncertainty`. Issue families are derived from the prefixes of the final tags. Earlier coding versions are preserved in Git history. The counts and plots are reproducible from the fixed final labels; repeating AI-assisted coding may yield different labels.

| File | Contents |
|---|---|
| [Main report notebook](HCDE410_A4_Proposal.ipynb) | Research report, analysis code and figures |
| [Public study table](data/study_sample_200.csv) | Original texts, metadata and final codes for 200 reviews |
| [Coding guide](CODEBOOK.md) | Category definitions, examples and checking procedure |
| [Human verification record](data/human_verification.md) | 40 reviewed records, observations and decisions |
| [Sampling manifest](data/stratified_collection_manifest.json) | Date windows, API filters, seeds and counts |
| [Metadata availability](data/reviewer_metadata_availability.json) | December 2, 2026 collection; 199 final sampled records have verified later metadata |
| [Exclusion log](data/exclusions.csv) | Four exclusions and replacements |
| [Analysis validation](scripts/check_report.py) | Offline checks and execution of notebook cells |
| [Sampling validation](scripts/check_sampling.py) | Replay of the recorded random draw |

## Reproduce the analysis

Install Python 3.11+ and run from the repository root:

```bash
python -m pip install -r requirements.txt
jupyter lab HCDE410_A4_Proposal.ipynb
```

Run the notebook cells in order. The plots and counts use the public CSV and run offline. Run `python scripts/check_report.py` to check the sample, report tables and analysis code.

Check the original random draw and replacement records with:

```bash
python scripts/check_sampling.py
```

The manifest records the 250 sampled positions in the sorted nonblank review pools. This command reproduces those positions and verifies all 200 final sample IDs. To additionally verify the original source texts, provide the original full-frame CSV with `--frame path/to/full_steam_frame_private.csv`; the original 3,191-record frame is retained locally and the public repository includes the 200 analyzed texts.

## Collect the source data

The reviews come from Steam's [User Reviews API](https://partner.steamgames.com/doc/webapi/IUserReviewsService), App ID 289070. The [sampling manifest](data/stratified_collection_manifest.json) records the five date windows, filters, counts and random seeds.

To collect a fresh snapshot, run these commands from a fresh clone of the repository with internet access. The scripts refuse to overwrite existing local snapshot files:

```bash
python scripts/collect_stratified_200.py
python scripts/collect_reviewer_context.py
```

The first script saves the full review collection and 200 primary plus 50 reserve candidates as CSV files in `data_private/`. The second saves a fresh metadata snapshot in the same directory. Source review IDs are used locally to match records. These files are excluded from Git. Live reviews can be edited, deleted or added, so a new collection may differ from the published sample. Use the published CSV for the exact 200 texts analyzed in this report.

## Interpretation and limitations

The results describe the selected English-language negative reviews. The equal-size samples make period comparisons possible but do not represent the relative volume of Steam reviews in each period. Review edits, expansion ownership, and differences between reviewers limit historical interpretation. The December 2026 account statistics reflect later activity. See the report's Discussion for the coding limitations.

## License

The [MIT license](LICENSE) covers original project code and documentation. The Steam review texts are third-party material. Review texts are included for research and course assessment; the project license does not cover them.
