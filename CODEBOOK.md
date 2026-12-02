# Coding guide

The unit of analysis is one negative Steam review. Code what the review says, not whether the claim is true. Read the original text in full rather than relying on keyword matches or paraphrases.

## 1. Feedback specificity (one code)

| Code | Rule | Example (invented) |
|---|---|---|
| F0 | General dissatisfaction, preference or buyer advice without an identifiable issue | “Civ V is better.” |
| F1 | Identifies at least one problem, but does not clearly request a change | “The AI keeps declaring pointless wars.” |
| F2 | Explicitly requests a change or states a desired improvement, without proposing a specific remedy | “The AI needs to make better decisions.” |
| F3 | Proposes a particular feature, rule, option, or alternative design | “Add an option to disable leader animations.” |

Assign the highest level supported by the negative feedback in the review. Length, emotion, hours played and helpful votes do not determine F level.

- General dislike of the game or its mechanics is F0; criticism of an identifiable system (e.g., AI or diplomacy) is at least F1.
- A concrete complaint remains F1 even if it describes a missing feature, unless the author clearly asks for its addition or return. A wish for a particular existing mechanic to return can qualify as F3.
- “Wait for a patch before buying” or “needs work before it is worth buying” is not by itself a developer request. “Fix the frequent crashes” is F2. A general instruction to fix the game is F2 only if clearly directed at developer action.
- “Not worth the price” identifies a value concern (F1); general purchase regret alone is F0.
- A rhetorical question alone is not an explicit request. Read surrounding sentences before deciding.
- If the boundary remains ambiguous, flag it with a short reason rather than inventing a request. Use UNCLEAR when no F level can be assigned defensibly. Exclude only empty, unintelligible or predominantly non-English reviews; log exclusions and use the preselected reserve from that period.

## 2. Issue categories (multiple codes)

Code only issues the reviewer criticizes, not features mentioned positively or neutrally.

| Code | Family | More specific focus |
|---|---|---|
| G | Game systems | AI opponents; balance/difficulty; diplomacy; combat; city management/economy; pacing/progression; religion; map/terrain; other named mechanics |
| U | Interface & presentation | UI/controls; tutorials/accessibility; visual style; audio; localization |
| T | Technical & online | Crashes; performance; compatibility; online/multiplayer failure; broken updates or mod support |
| C | Content & pricing | Missing content; DLC/expansions; price/value; paid-content model |
| P | Platform & policy | Launcher; accounts/access; privacy/EULA; customer support |
| O | Other | A specific issue outside these families; explain briefly |

Use the most specific supported focus; derive family counts from those labels. AI decisions and difficulty bonuses are distinct. For example, a broken launcher can receive both P and T, but a dislike of the launcher alone is P. Missing mod tools or broken mod support is T; criticism of a gameplay rule is G. Do not assign O simply because a review is vague. A review may have no issue codes.

## 3. Framing (multiple flags)

| Flag | When to assign |
|---|---|
| previous_game_comparison | Explicitly compares Civ VI with an earlier Civilization game, including a preference for the earlier game |
| release_readiness | Describes the game as unfinished, not ready, or needing updates, or advises waiting for fixes |
| purchase_advice | Recommends buying, avoiding, refunding, or waiting for a sale |
| prior_experience | Explicitly states previous Civilization play or ownership |

A mention of Civ V alone is not necessarily a comparison. A comparison is not proof of previous play. Stated experience is self-reported, not verified. These flags describe framing, not factual accuracy or issue categories. Mixed praise and criticism can occur in a negative review; preserve both in the interpretation, but count only criticized issues.

## 4. Review context

Keep the review creation/edit dates, edit flag and playtime at review separate from the December 2026 snapshot of lifetime Civ VI hours, public review count and helpful votes. These later values are not historical values. The API does not establish Civ V playtime, ownership of expansions, reviewer demographics or the truth of a claim.

## 5. Coding and checking

1. Refine these rules using the 12 existing human annotations.
2. Apply the same guide to all 200 original reviews with AI assistance. Record F level, issue labels, framing flags, a short paraphrased reason and any uncertainty.
3. Independently check a new small sample (planned: 10, two per period) without showing AI labels. Compare and discuss differences, correct affected labels, and report the actual check size.

The 12 earlier annotations are used for calibration, not an independent test of the revised guide. The small later check does not establish inter-coder reliability or validate every AI label. Preserve original human judgments privately and report disagreements honestly.

**Current status:** Revised guide prepared for the next coding pass. The existing 200 labels and topic mappings are still provisional and have not yet been recoded under this guide.

Keep original review text and identifying review IDs private. The public dataset uses pseudonymous IDs, codes and short paraphrased reasons.
