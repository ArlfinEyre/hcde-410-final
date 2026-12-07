# Coding guide

Read each original review in full. Record the feedback level, criticized issues and framing flags. Treat the review as the author's reported opinion.

## 1. Feedback specificity (one code)

| Code | Rule | Example (invented) |
|---|---|---|
| F0 | General dissatisfaction, preference or buyer advice without an identifiable issue | “Civ V is better.” |
| F1 | Identifies at least one problem, but does not clearly request a change | “The AI keeps declaring pointless wars.” |
| F2 | Explicitly requests a change or states a desired improvement, without proposing a specific remedy | “The AI needs to make better decisions.” |
| F3 | Proposes a particular feature, rule, option, or alternative design | “Add an option to disable leader animations.” |

Assign the highest level supported by the review's negative feedback. Base the F level on the wording of the review.

- General dislike of the game or its mechanics is F0; criticism of an identifiable system (e.g., AI or diplomacy) is at least F1.
- A concrete complaint remains F1 even if it describes a missing feature, unless the author clearly asks for its addition or return. A wish for a particular existing mechanic to return can qualify as F3.
- “Wait for a patch before buying” or “needs work before it is worth buying” is not by itself a developer request. “Fix the frequent crashes” is F2. A general instruction to fix the game is F2 only if clearly directed at developer action.
- “Not worth the price” identifies a value concern (F1); general purchase regret alone is F0.
- A rhetorical question alone is not an explicit request. Read surrounding sentences before deciding.
- If the boundary remains ambiguous, flag it and record a short reason. Use UNCLEAR when no F level can be assigned defensibly. Exclude only empty, unintelligible or predominantly non-English reviews; log exclusions and use the preselected reserve from that period.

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

Choose the most specific issue described. Use these labels to count the broader families. AI decisions and difficulty bonuses are distinct. For example, a broken launcher can receive both P and T, but a dislike of the launcher alone is P. Missing mod tools or broken mod support is T; criticism of a gameplay rule is G. Do not assign O simply because a review is vague. A review may have no issue codes.

## 3. Framing (multiple flags)

| Flag | When to assign |
|---|---|
| previous_game_comparison | Explicitly compares Civ VI with an earlier Civilization game, including a preference for the earlier game |
| release_readiness | Describes the game as unfinished, not ready, or needing updates, or advises waiting for fixes |
| purchase_advice | Recommends buying, avoiding, refunding, or waiting for a sale |
| prior_experience | Explicitly states previous Civilization play or ownership |

Assign a comparison flag when the author actually compares the games. Assign prior_experience only for self-reported play or ownership. Record mixed praise and criticism in the note and count the criticized issues.

## 4. Review context

Keep the review creation/edit dates, edit flag and playtime at review separate from the December 2026 snapshot of lifetime Civ VI hours, public review count and helpful votes. These later values are not historical values. The API does not establish Civ V playtime, ownership of expansions, reviewer demographics or the truth of a claim.

## 5. Coding and checking

1. Refine these rules using the 12 existing human annotations.
2. Apply the same guide to all 200 original reviews with AI assistance. Record F level, issue labels, framing flags, a short paraphrased reason and any uncertainty.
3. Independently check a new small sample (planned: 10, two per period) without showing AI labels. Compare and discuss differences, correct affected labels, and report the actual check size.

Use the 12 earlier annotations to refine the guide. Report the agreement and disagreements in the 10-review check separately. Keep the original human judgments private.

**Current status:** Revised guide prepared for the next coding pass. The existing 200 labels and topic mappings are still provisional and have not yet been recoded under this guide.

Use project sample IDs in the public dataset. Include review text, metadata, codes and short paraphrased reasons. Keep source review IDs, account IDs and private human worksheets out of the repository.
