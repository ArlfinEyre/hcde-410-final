# Coding guide

This study analyzes one Steam review at a time. The review's negative recommendation determines eligibility; the codes describe **what the written comment says**. Coding does not establish whether a complaint is correct.

## Feedback specificity

Assign one highest-supported level per usable review.

| Code | Rule | Example (invented) |
|---|---|---|
| **F0** | General dissatisfaction with no identifiable problem | “I regret buying this.” |
| **F1** | Identifiable problem, but no explicit requested change | “The AI repeatedly declares pointless wars.” |
| **F2** | Explicit improvement request without a specific implementation | “The developers need to improve the AI.” |
| **F3** | A concrete remedy, new option, or proposed rule | “Add an option to turn off leader animations.” |

A detailed complaint remains F1 unless the author asks for a change. “Wait for a patch before buying” is advice to buyers, not automatically F2. A vague “fix the game” is F2 only when the text clearly requests developer action. Mark **UNCLEAR** rather than forcing an ambiguous F1/F2 choice. Exclude empty, unintelligible, or predominantly non-English text, log the reason, and use the next preselected reserve from the same period.

## Issue families

Issue labels are **multi-label** and must be justified by the text. Use only as much detail as the review supports.

| Family | What it covers | Examples of more specific focus |
|---|---|---|
| **G · Game systems** | Rules and strategic play | AI opponents, difficulty/balance, diplomacy, combat, city management, pacing, religion, maps |
| **U · Interface & presentation** | User-facing experience | UI, tutorials, accessibility, localization, visual style |
| **T · Technical & online** | Software or connection problems | Crashes, performance, updates/mods, multiplayer |
| **C · Content & pricing** | Scope and value | Missing content, DLC, price, expansions |
| **P · Platform & policy** | Access and terms | Launcher, sign-in, privacy or EULA |
| **O · Other** | A specific issue not covered above | Explain in a short note |

Keep **AI decision-making** distinct from **difficulty bonuses or balance**, even when both are mentioned. Do not use O for an unspecific complaint with no identifiable issue.

### Framing, not issue categories

Record a separate note or flag when the original comment explicitly contains any of these:

- **Earlier-game comparison:** compares *Civilization VI* with *Civilization V* or other previous entries.
- **Update or release-readiness expectations:** calls the game unfinished, asks for fixes, or suggests waiting for improvements. Distinguish buyers' advice from developer requests.
- **Price or purchase advice:** warns against buying, suggests waiting for discounts, or refers to refunds.
- **Self-reported experience:** states previous series experience. This is the author's statement, not verified history.

A literal mention of *Civilization V* is only a **screening candidate**, not proof of a substantive comparison or past ownership.

## Time and reviewer context

Report the review's **creation date, last edit date, edited flag, and playtime at review**, when available. The December 2026 follow-up query also provides current lifetime *Civ VI* playtime, publicly posted review count and helpful votes. These later fields **did not necessarily have those values when the review was written**. The API does not establish a person's demographics, *Civ V* playtime, or ownership of an expansion.

Review-creation windows are sampling strata, not dates when players acquired DLC. Text edited after creation may describe much later experiences.

## Review and validation procedure

1. Agree on the coding rules using the 12 human-annotated pilot reviews and discuss disagreements.
2. Apply the agreed guide to all 200 original reviews with AI assistance. Record one F level, relevant issue tags, framing flags, and a short reason; flag uncertain cases.
3. Independently code a small additional sample without seeing the AI labels. Compare the judgments, discuss disagreements, and correct the coding rules and affected labels if needed.

Report the number of human-checked reviews and any remaining uncertainty. The full dataset is AI-assisted, not individually human-verified; the spot-check does not establish independent human inter-coder reliability.

**Current status:** The first-pass labels and topic mappings remain provisional. The coding guide is being refined before the full recoding.

Original review text, reviewer IDs and the student's private worksheet must not be committed publicly. The public dataset uses pseudonymous review IDs and paraphrased notes.
