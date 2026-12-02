# Beyond Thumbs Down
### Negative Steam Reviews, Game Systems, and Change Over Time

HCDE 410 · Final project (A7) · Wangshu Gao

**Start here: [Read the A7 report notebook](HCDE410_A4_Proposal.ipynb).** The report and its figures are visible on GitHub.

This study examines what players criticize in negative Steam reviews of *Sid Meier's Civilization VI*, how specific their feedback is, and how complaints vary across five periods. The sample contains 200 English-language negative reviews, 40 per period. The current figures use the first round of coding; recoding under the revised guide is pending.

## Data

I collected 3,191 reviews from the [Steam User Reviews API](https://partner.steamgames.com/doc/webapi/IUserReviewsService) across selected date windows in 2017, 2018, 2019, 2020 and 2026. I randomly selected 40 reviews and 10 reserves per period using fixed seeds. Five unsuitable reviews were replaced with reserves from the same period.

The [public CSV](data/study_sample_200.csv) contains sample IDs, dates, playtime, reviewer metadata and first-round labels. Download it directly from GitHub. The original texts are stored in encrypted archives. The collection scripts can retrieve reviews from Steam again; live results may change.

## How the reviews are coded

The [coding guide](CODEBOOK.md) defines four feedback levels: F0 (general dissatisfaction), F1 (specific problem), F2 (improvement request), and F3 (specific remedy). Each review receives one F level and may receive several issue labels. ChatGPT assigned the initial labels by reading the original review texts. I independently annotated 12 reviews to help refine the guide. The next round will apply the revised guide to all 200 reviews, followed by an independent check of 10 reviews, two per period. The current six issue categories are derived from the first-round tags.

| File | Contents |
|---|---|
| [Main report notebook](HCDE410_A4_Proposal.ipynb) | Research report, analysis code and figures |
| [Public study table](data/study_sample_200.csv) | Metadata and initial codes for 200 reviews |
| [Coding guide](CODEBOOK.md) | Category definitions, examples and checking procedure |
| [Sampling manifest](data/stratified_collection_manifest.json) | Date windows, API filters, seeds and counts |
| [Metadata availability](data/reviewer_metadata_availability.json) | December 2, 2026 collection; all 200 sampled records matched |
| [Exclusion log](data/exclusions.csv) | Five exclusions and replacements |

## Reproduce the analysis

Install Python 3.11+ and run from the repository root:

```bash
python -m pip install -r requirements.txt
jupyter lab HCDE410_A4_Proposal.ipynb
```

Run the notebook cells in order. The plots and counts use the public CSV and run offline.

To repeat the data collection on a network-enabled machine:

```bash
python scripts/collect_stratified_200.py
python scripts/collect_reviewer_context.py
```

The scripts query the five periods and encrypt original texts and source identifiers. Authorized researchers with the separate private key can use [decrypt_archive.py](scripts/decrypt_archive.py) and [apply_screening.py](scripts/apply_screening.py) to reconstruct the original selected texts in the private data directory.

## Interpretation and limitations

The results describe the selected English-language negative reviews. The equal-size samples make period comparisons possible but do not represent the relative volume of Steam reviews in each period. Review edits, expansion ownership, and differences between reviewers limit historical interpretation. The December 2026 account statistics reflect later activity. See the report's Discussion for the coding limitations.

## License

The [MIT license](LICENSE) covers original project code and documentation. The Steam review texts are third-party material. The public CSV contains pseudonymous IDs and paraphrases; the original records are stored in [encrypted archives](data_encrypted/).
