# Coding taxonomy change — December 2026

The previous 200-case AI first-pass was **not** coded under a frozen, consistently enforced topic taxonomy. Tags were added during the analysis, and `game_other` was too broad. This is why v2 separates **F levels**, **six issue families**, **gameplay focus**, **comparative/update framing**, and **objective/context metadata**.

The original 200-case AI labels remain unchanged at [the first-pass CSV](ai_first_pass_200_codes.csv). [This crosswalk](ai_v2_issue_family_candidates.csv) is a **deterministic remapping of the old tags**, **NOT a completed fresh review of original texts**. Its candidate domain counts can contain false positives or omissions and are inappropriate as final findings.

## Mapping from legacy labels

| v2 family | Legacy labels included |
| --- | --- |
| G (game systems) | game_ai_opponents, game_balance, game_diplomacy, game_combat_units, game_city_management, game_pacing_progression, game_map_generation, game_religion, game_other |
| U (usability/presentation) | ui_onboarding, visual_style |
| T (technical/online) | technical_performance, update_mods, multiplayer_online |
| C (content/value) | dlc_pricing |
| P (platform/policy) | launcher, privacy_terms |
| O (other concrete) | content_representation, other |

Legacy `general_comparison` is **not an issue**: it becomes a candidate framing signal. Legacy `no_identifiable_issue` is not a substantive problem family. New frames such as *waiting for updates*, *post-launch readiness*, and *self-described series experience* require **actual text review**; these cannot be reliably computed from the old tags. Likewise `C` currently misses some missing-content complaints formerly placed in `game_other`.

## Human review observations (not public user notes)

The first 12 private worksheet rows contain 11 valid single F values and one ambiguous `F1~F2`. Three single-level ratings differ from the provisional AI ratings. These are genuine **judgment disagreements**, not evidence of human error or an independent reliability coefficient. The student's unedited source worksheet remains private; no free-text human notes are posted here.

## Next research questions supported by this structure

1. What is criticized? **G/U/T/C/P/O**, plus optional named game systems (particularly AI).
2. How concrete is the feedback? **F0–F3**.
3. What comparison or expectation frames appear? **Civ V reference, calls to wait for updates, launch-readiness judgments and purchase advice**, distinguished from specific issues.
4. How do explicit frames relate to review **creation time**, **edit history**, **Civ VI playtime at review**, and any appropriately available **new snapshot** account/review metadata?

All four remain **exploratory** for a stratified sample of English-labeled negative reviews; the study does not observe all Steam players, verify DLC ownership, or establish update causation. See [v2 Codebook](../CODEBOOK_PILOT.md).
## Exploratory evidence for the historical-framing hypothesis

A literal regex screen for written mentions of *Civ V / Civilization V / Brave New World* in the **same 200 sampled original texts** produced the following **candidate flags**, 40 reviews per period: 2017 **19**, 2018 **14**, 2019 **10**, 2020 **4**, 2026 **5**. [Case-level screening table](civ5_literal_reference_candidates_200.csv).

These are **literal reference detections only**, not validated thematic coding or proof the author played Civ V. They may miss indirect comparisons and do not measure *waiting for updates*. The student's qualitative observation warrants a second analytic pass that separates **prior-game comparison** from **readiness/update expectation**, and checks explicit self-reports separately. This is a promising exploratory question, not yet a final time-trend claim.
