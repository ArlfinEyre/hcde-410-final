# Coding audit

## Calibration (22 reviews)

The student separately annotated 12 early calibration reviews and 10 additional reviews (two per period, random seed 427). The latter were coded without seeing the initial AI labels. The comparison yielded 15 exact matches, five definite disagreements and two uncertain judgments. These counts describe an evolving guide, not final coding reliability.

| Stage | Sample IDs |
|---|---|
| Early calibration | `CIV6_2017_028`, `CIV6_2017_006`, `CIV6_2017_013`, `CIV6_2017_015`, `CIV6_2017_037`, `CIV6_2017_011`, `CIV6_2017_032`, `CIV6_2017_018`, `CIV6_2018_028`, `CIV6_2018_037`, `CIV6_2018_011`, `CIV6_2018_023` |
| Blind check | `CIV6_2017_014`, `CIV6_2017_040`, `CIV6_2018_027`, `CIV6_2018_003`, `CIV6_2019_013`, `CIV6_2019_021`, `CIV6_2020_006`, `CIV6_2020_001`, `CIV6_2026_043`, `CIV6_2026_029` |

## Final human verification (40 reviews)

The student reviewed the existing revised coding for 40 of the 200 reviews (20%), selecting sample IDs 001–008 within each of the five periods. This was an inspection of the recorded classifications, not a new blind recoding or a separate random draw. Four reviews overlap with the earlier calibration set: `CIV6_2017_006`, `CIV6_2018_003`, `CIV6_2020_001`, `CIV6_2020_006`. Across the 22 calibration annotations and the 40-record verification, 58 distinct reviews received human attention.

## Reviewed records

| Period | Sample IDs |
|---|---|
| 2017 | `CIV6_2017_001`, `CIV6_2017_002`, `CIV6_2017_003`, `CIV6_2017_004`, `CIV6_2017_005`, `CIV6_2017_006`, `CIV6_2017_007`, `CIV6_2017_008` |
| 2018 | `CIV6_2018_001`, `CIV6_2018_002`, `CIV6_2018_003`, `CIV6_2018_004`, `CIV6_2018_005`, `CIV6_2018_006`, `CIV6_2018_007`, `CIV6_2018_008` |
| 2019 | `CIV6_2019_001`, `CIV6_2019_002`, `CIV6_2019_003`, `CIV6_2019_004`, `CIV6_2019_005`, `CIV6_2019_006`, `CIV6_2019_007`, `CIV6_2019_008` |
| 2020 | `CIV6_2020_001`, `CIV6_2020_002`, `CIV6_2020_003`, `CIV6_2020_004`, `CIV6_2020_005`, `CIV6_2020_006`, `CIV6_2020_007`, `CIV6_2020_008` |
| 2026 | `CIV6_2026_001`, `CIV6_2026_002`, `CIV6_2026_003`, `CIV6_2026_004`, `CIV6_2026_005`, `CIV6_2026_006`, `CIV6_2026_007`, `CIV6_2026_008` |

## Observations and decisions

| Concern raised by the student | Examples in the reviewed records | Decision |
|---|---|---|
| An addictive-game comment could be a humorous positive reaction rather than a complaint. | CIV6_2020_002 (F0) | Retain F0; no identifiable critical feedback is expressed. Do not infer positive or negative sentiment. |
| Similar privacy concerns may receive different levels because of how the reviewer expresses a change. | CIV6_2018_006 (F1), CIV6_2018_007 (F3) | Retain both. The latter specifies removing Red Shell, but the two reviews can convey similar concerns and information value. |
| Detailed comparisons praising earlier Civilization mechanics can be informative without explicitly asking for an improvement. | CIV6_2017_007 (F1), an illustrative example from the reviewed set | Retain F1 when the text identifies problems without clearly requesting a change. Discuss the design insights that F levels omit. |

These observations summarize the student's feedback and the subsequent discussion with ChatGPT. The examples are drawn from the published [study sample](reviews_200.csv); the student did not supply a second label for each of the 40 records. There is no calculated agreement rate for this verification. The [coding guide](../CODEBOOK.md) clarifies the scope of F0–F3 without changing the decision boundaries. All 200 classifications and analysis results remain unchanged.

The original 22 calibration annotations and their comparison record are kept privately, separate from this completed verification.
