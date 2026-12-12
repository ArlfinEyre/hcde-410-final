# Coding guide

Read each original review in full. Record the feedback level, criticized issues and framing flags. Treat the review as the author's reported opinion.

## 1. Feedback specificity

Assign one feedback level per review.

| Code | Question | Rule | Example (invented) |
|---|---|---|---|
| F0 — General reaction | Is there an identifiable problem? No. | General reaction without identifiable critical feedback; may include dissatisfaction, preference, ambiguous praise or advice. | “Civ V is better.” |
| F1 — Problem | What is wrong? | Names a problem but does not clearly ask for a change. | “The game crashes every turn.” |
| F2 — Requested change | What should change? | Clearly asks for an improvement or states a desired change. A solution is unnecessary. | “Please fix the crashes.” |
| F3 — Proposed solution | How should it change? | Proposes a particular intervention, feature, rule, option or alternative design. | “Add an option to disable leader animations.” |

Read the full review and assign the highest level supported by its wording. F levels measure expressed feedback specificity, not sentiment, complexity, importance or design value. A detailed F1 may be more useful than an F3. Do not infer a change that the reviewer has not clearly expressed. One explicit request anywhere in the review is enough for F2, even if the rest describes problems. A named solution qualifies for F3. F2/F3 changes must concern the game, its delivery or the publisher's practices, including pricing and privacy. Requests for personal troubleshooting, refunds or changes to Steam's recommendation interface do not qualify.

- “The AI is terrible” is F1; “Improve the AI” is F2; “Make AI attacks depend on military strength” is F3.
- “There is no mute option” is F1; “Add a mute option” is F3. Describing a missing feature alone is a complaint.
- Requests to redesign the game or return to an earlier game's overall approach are F2. Requests to restore a particular mechanic are F3.
- Advice to buyers (e.g., wait for patches) is not itself a developer request. A hypothetical price used to illustrate poor value is F1; an explicit pricing or packaging proposal is F3.
- “Not worth the price” names a value concern (F1). General purchase regret and intelligible short reactions such as “no” or “not fun” are F0.
- Code specific allegations such as spyware as F1 when no change is requested. Their factual accuracy is a separate question.
- For ambiguous cases, assign the best-supported level and record the uncertainty. Use UNCLEAR only if no defensible level can be assigned. Exclude only blank, unintelligible or predominantly non-English texts and log the replacement.

## 2. Issue categories

Assign the most specific applicable tags for issues the reviewer criticizes. Separate tags with semicolons; count each review once per tag and once per family. The prefix identifies the issue family.

| Family | Tags and meanings |
|---|---|
| G — Game systems | `G.ai` — AI behavior; `G.balance` — balance/difficulty; `G.diplomacy` — diplomacy; `G.combat` — combat/units; `G.city` — city management/economy; `G.pacing` — pacing/progression; `G.religion` — religion; `G.map` — map/terrain; `G.other` — other gameplay mechanics, including nontechnical multiplayer design |
| U — Interface & presentation | `U.ui` — interface/controls; `U.tutorial` — tutorials/accessibility; `U.visual` — visual style; `U.audio` — audio; `U.localization` — localization |
| T — Technical & online | `T.crash` — crashes; `T.performance` — performance; `T.compat` — compatibility/launch failure; `T.online` — online/multiplayer failure; `T.mod` — mod tools/support; `T.bug` — bugs or broken updates |
| C — Content & pricing | `C.content` — missing content; `C.dlc` — DLC/expansions; `C.price` — price/value; `C.paid` — monetization model |
| P — Platform & policy | `P.launcher` — launcher; `P.access` — accounts/access/refund/platform restrictions; `P.privacy` — privacy/EULA; `P.support` — customer support |
| O — Other | `O.other` — a specific issue outside the above families; explain briefly |

Distinguish AI decisions from difficulty bonuses. A broken launcher may receive both P and T tags; dislike of the launcher alone belongs to P. Missing mod tools or broken mod support belong to T, while criticism of a gameplay rule belongs to G. Leave the tags blank when no specific issue is identified rather than assigning O.

## 3. Framing

Assign all applicable framing flags.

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
5. Human verification (completed): the student inspected 40 revised records (IDs 001–008 per period), discussed three interpretation concerns, and retained the existing classifications. See [the coding audit](data/coding_audit.md). The student did not independently recode the entire subset, so no accuracy or reliability rate is reported.

The single 22-review comparison record combines the early calibration annotations (12 reviews, one ambiguous F level) and the subsequent blind check (10 reviews, two per period, one UNCLEAR judgment). Across the two sets, 15 human labels exactly matched the initial AI labels, five definite labels differed, and two human judgments were uncertain. These are descriptive comparison counts from different stages of a developing guide, not a pooled reliability estimate. The disagreements helped clarify the distinction between complaints and explicit requests, specific proposals and missing features, and identifiable problems and unverified allegations.

The comparison informed the coding strategy. It does not mean that both coders independently coded all 200 reviews. The additional human verification is complete. It clarified the meaning and limitations of the F levels without changing the classification rules or the existing labels. The public dataset contains the retained final AI-assisted coding; earlier coding versions are preserved in Git history. The combined record and original human worksheets remain private.

Use project sample IDs in the public dataset. Include review text, metadata, codes and short paraphrased reasons. Keep source review IDs, account IDs and private human worksheets out of the repository.
