# Coding guide

Read each original review in full. Record the feedback level, criticized issues and framing flags. Treat the review as the author's reported opinion.

## 1. Feedback specificity (one code)

| Code | Question | Rule | Example (invented) |
|---|---|---|---|
| F0 — General reaction | Is there an identifiable problem? No. | General reaction without identifiable critical feedback; may include dissatisfaction, preference, ambiguous praise or advice. | “Civ V is better.” |
| F1 — Problem | What is wrong? | Names a problem but does not clearly ask for a change. | “The game crashes every turn.” |
| F2 — Requested change | What should change? | Clearly asks for an improvement or states a desired change. A solution is unnecessary. | “Please fix the crashes.” |
| F3 — Proposed solution | How should it change? | Proposes a particular intervention, feature, rule, option or alternative design. | “Add an option to disable leader animations.” |

Read the full review and assign the highest level supported by its wording. F levels measure expressed feedback specificity, not sentiment, complexity, importance or design value. A detailed F1 may be more useful than an F3. Do not infer a change that the reviewer has not clearly expressed. These clarifications do not change the coding boundaries used for the published labels. One explicit request anywhere in the review is enough for F2, even if the rest describes problems. A named solution qualifies for F3.

- “The AI is terrible” is F1; “Improve the AI” is F2; “Make AI attacks depend on military strength” is F3.
- “There is no mute option” is F1; “Add a mute option” is F3. Describing a missing feature alone is a complaint.
- Requests to redesign the game or return to an earlier game's overall approach are F2. Requests to restore a particular mechanic are F3.
- Advice to buyers (e.g., wait for patches) is not itself a developer request. A hypothetical price used to illustrate poor value is F1; an explicit pricing or packaging proposal is F3.
- “Not worth the price” names a value concern (F1). General purchase regret and intelligible short reactions such as “no” or “not fun” are F0.
- Code specific allegations such as spyware as F1 when no change is requested. Their factual accuracy is a separate question.
- For ambiguous cases, assign the best-supported level and record the uncertainty. Use UNCLEAR only if no defensible level can be assigned. Exclude only blank, unintelligible or predominantly non-English texts and log the replacement.

## 2. Issue categories (multiple codes)

Code issues the reviewer criticizes.

| Code | Family | More specific focus |
|---|---|---|
| G | Game systems | AI opponents; balance/difficulty; diplomacy; combat; city management/economy; pacing/progression; religion; map/terrain; other named mechanics |
| U | Interface & presentation | UI/controls; tutorials/accessibility; visual style; audio; localization |
| T | Technical & online | Crashes; performance; compatibility; online/multiplayer failure; broken updates or mod support |
| C | Content & pricing | Missing content; DLC/expansions; price/value; paid-content model |
| P | Platform & policy | Launcher; accounts/access; privacy/EULA; customer support |
| O | Other | A specific issue outside these families; explain briefly |

Choose the most specific issue described. Use these labels to count the broader families. The tags use a family prefix (G.ai, G.diplomacy, etc.). Codes are separated by semicolons in the dataset. Each review counts once per tag or family. For F2/F3, the requested change must concern the game, its delivery or the publisher's practices (including pricing and privacy). Requests for personal troubleshooting, refunds or changes to Steam's recommendation interface do not qualify. AI decisions and difficulty bonuses are distinct. For example, a broken launcher can receive both P and T, but a dislike of the launcher alone is P. Missing mod tools or broken mod support is T; criticism of a gameplay rule is G. Do not assign O simply because a review is vague. A review may have no issue codes.

### Tag dictionary

| Family | Tags |
|---|---|
| G | ai (AI behavior), balance (balance/difficulty), diplomacy, combat, city (city/economy), pacing, religion, map, other (other gameplay issues, including multiplayer design without a technical failure) |
| U | ui (interface/controls), tutorial, visual, audio, localization |
| T | crash, performance, compat (compatibility/launch failure), online, mod, bug |
| C | content, dlc, price, paid (monetization model) |
| P | launcher, access (access/refund/platform restrictions), privacy, support |
| O | other (specific issue outside the above families) |

## 3. Framing (multiple flags)

| Flag | When to assign |
|---|---|
| previous_game_comparison | Explicitly compares Civ VI with an earlier Civilization game, including a preference for the earlier game |
| release_readiness | Describes the game as unfinished, not ready, or needing updates, or advises waiting for fixes |
| purchase_advice | Recommends buying, avoiding, refunding, or waiting for a sale |
| prior_experience | Explicitly states previous Civilization play or ownership |

Assign a comparison flag when the author actually compares the games. The civ5_comparison subflag records comparisons specifically with Civ V, including its expansions. Assign prior_experience only for self-reported play or ownership. Record mixed praise and criticism in the note and count the criticized issues.

## 4. Review context

Keep the review creation/edit dates, edit flag and playtime at review separate from the December 2026 snapshot of lifetime Civ VI hours, public review count and helpful votes. These later values are not historical values. The API does not establish Civ V playtime, ownership of expansions, reviewer demographics or the truth of a claim.

## 5. Human–AI collaborative coding

1. ChatGPT reads the original review texts and assigns initial feedback levels, issue labels, framing flags and short reasons.
2. The student separately annotates a subset of the same reviews for feedback specificity and interpretation (22 distinct reviews in total).
3. Compare the two sets of judgments, discuss disagreements, and clarify the coding rules. Preserve both original judgments and any uncertainty.
4. ChatGPT applies the revised guide to all 200 reviews, recording the level, issue labels, framing flags, reason and uncertainty.
5. Human verification (completed): the student inspected 40 revised records (IDs 001–008 per period), discussed three interpretation concerns, and retained the existing classifications. See [the verification record](data/human_verification.md). The student did not independently recode the entire subset, so no accuracy or reliability rate is reported.

The single 22-review comparison record combines the early calibration annotations (12 reviews, one ambiguous F level) and the subsequent blind check (10 reviews, two per period, one UNCLEAR judgment). Across the two sets, 15 human labels exactly matched the initial AI labels, five definite labels differed, and two human judgments were uncertain. These are descriptive comparison counts from different stages of a developing guide, not a pooled reliability estimate. The disagreements helped clarify the distinction between complaints and explicit requests, specific proposals and missing features, and identifiable problems and unverified allegations.

The comparison informed the coding strategy. It does not mean that both coders independently coded all 200 reviews. The additional human verification is complete. It clarified the meaning and limitations of the F levels without changing the classification rules or the existing labels. The public dataset contains the retained final AI-assisted coding; earlier coding versions are preserved in Git history. The combined record and original human worksheets remain private.

Use project sample IDs in the public dataset. Include review text, metadata, codes and short paraphrased reasons. Keep source review IDs, account IDs and private human worksheets out of the repository.
