# Civilization VI review coding guide — revised December 2026

**Study:** *Beyond Thumbs Down* · **Status:** Proposed **v2 coding scheme**, not yet applied to the full 200-case results. The [AI first-pass labels](data/ai_first_pass_200_codes.csv) used an evolving older taxonomy and remain provisional. [Previous codebook](archive/CODEBOOK_pre_dec2026.md) is retained for auditability.

**Unit of analysis:** one **review** (not one sentence, issue, player, or independent feature request). Each selected review has a pseudonymous sample ID and an original-text record kept privately. Steam's API negative recommendation is the sampling criterion; **F0–F3 measure specificity, not how negative or valuable the review is**.

## 1. Feedback specificity — exactly one per usable review

| Level | Assign when | Do not confuse with |
|---|---|---|
| **F0 — Overall reaction** | Dislikes the game, recommends another game, or regrets purchase **without identifying a concrete problem** | A strong insult alone does not describe a defect |
| **F1 — Identified problem** | Explains an identifiable mechanic, interface, pricing, technical or policy issue **without explicitly requesting a change** | Listing missing features is not automatically F2 |
| **F2 — Requested improvement** | Explicitly wants a changed state: *fix, improve, rebalance, add/restore*, etc., **without specifying a particular implementation** | "Don't buy it" or "wait for updates" addressed to buyers is not a developer request |
| **F3 — Concrete remedy** | Clearly proposes a specific design/policy action, option, rule change or mechanism | "Fix the AI" is F2, not F3 |
| **UNCLEAR / EXCLUDED** | Ambiguous meaning / empty, non-substantive or predominately non-English text | Record reason; replace exclusions using the preset reserve order |

Assign the **highest explicitly supported** level. If a review raises several issues, the highest **actual** change request governs F. A review that says "*AI is bad; the game needs fixing*" is **F2** if "fixing" is an explicit request; a review that says "*AI is bad; don't buy yet*" is **F1**. The latter is **buyer advice**, not a design proposal. Missing options alone are F1; "*add a mute option for leader dialogue*" is F3. Note doubtful cases; do **not** silently infer what a frustrated reviewer meant.

**Human review protocol:** The student supplies **only one F level (or UNCLEAR) and free-text interpretation**. The student does **not** need to choose topic tags. Preserve their words verbatim; don't reinterpret them as a new coding standard. `F1~F2` is a valuable unresolved note but **not an admissible final level**; keep the original and resolve it during adjudication.

## 2. What is criticized? — six compact issue families

Analyst-assigned labels, **zero or more per review**. Add a family only when a concrete complaint is present. A general F0 reaction may have none.

| Family | Covers | Optional focus for the analysis |
|---|---|---|
| **G — Game systems** | Rules, strategy, opponents, systems, gameplay difficulty | **AI opponents**, balance/difficulty, diplomacy/combat, cities/economy, pacing/progression, other specific system (religion, map, etc.) |
| **U — Usability & presentation** | UI readability, tutorials, feedback, localization, art direction | UI/onboarding, visuals/localization |
| **T — Technical & online** | Bugs, crashes, slow performance, patches/mod compatibility, online connectivity | stability/performance, updates/mods, multiplayer/network |
| **C — Content & value** | Missing/locked content, expansion expectations, DLC and base-game pricing | missing/developing content, DLC/pricing |
| **P — Platform & policy** | Launcher/account access, EULA/privacy/tracking claims | launcher/account, policy/privacy |
| **O — Other concrete concerns** | Historical/cultural representation or a distinct issue not captured above | write a short note |

For **G**, record one or more optional gameplay foci so "AI opponents" remains measurable. Don't merge bad AI decisions with numerical difficulty bonuses unless both are mentioned. `O` needs an explanation; avoid making it a dumping ground. Subjective player claims about privacy, performance or history are **coded as claims**, not verified facts. Multi-topic cases may receive multiple families and foci.

## 3. How does the author frame the complaint? — separate from topics

Record these **only if explicitly supported by the text**, never simply because a review was created in 2017 or 2018:

- **Civ V comparison:** praises/criticizes VI against V, discusses absent earlier mechanics or recommends V. Comparative *framing*, not a defect by itself.
- **Needs updates / not ready:** refers to fixes, patches, an unfinished release, or waiting for the game to mature. Distinguish a **developer request** (relevant to F2) from **buyer advice** ("wait to buy").
- **Buying/value advice:** refund, buy on sale, wait for discounts, or warning against purchase.
- **Self-described player experience:** *only* if the reviewer themselves claims to have played V/III/series, played casually, spent X hours in an earlier game, etc. Record a short paraphrase and mark **self-report**, not API-verified history.

A comparison may have a concrete mechanical complaint (F1 or higher) or only express a general preference (F0). A reference to a future DLC is not proof of ownership.

## 4. Contextual metadata — factual and separate from interpretation

**Fields already present in the November 2026 snapshot (available for all 200):**
`sample_id`, **full UTC creation timestamp**, **full UTC last-edit timestamp**, edited flag, **Civ VI playtime at review** (hours, when supplied), period, and selection/replacement role. Do **not** treat last-edited text as proven to reflect the original creation year. *Review-creation date* is not the date a person played, acquired DLC or first encountered a bug.

**Now retrieved in a second API snapshot (Dec 2, 2026):** reviewer's **Civ VI lifetime playtime at retrieval**, two-week playtime, number of public reviews, last-played time, helpful/funny votes, comment count, received-free/refund flags and Steam Deck indicators (when returned). All **200 selected reviews were matched by private review ID**; the new snapshot contained 3,190 accessible reviews rather than the earlier 3,191. [Public pseudonymous 200-case metadata](data/reviewer_context_200_public.csv) and [availability manifest](data/reviewer_metadata_availability.json) contain only nonidentifying data; the [full metadata archive](data_encrypted/steam_reviewer_metadata_encrypted.json) is encrypted. **The new statistics represent Dec 2, not 2017–2020 at review time.** [Official field definitions](https://partner.steampowered.com/doc/webapi/IUserReviewsService).

**Not available from this API:** age, gender, nationality, overall gaming skill, Civ V hours, actual ownership of expansions, or verified "veteran" status. Do not infer demographics or personal identity from account names or review text.

**Privacy:** SteamID, account URLs, direct profile information, raw original text, and full reviewer identifiers stay out of public tables. Review IDs used for matching are held **only in private/encrypted working files**. Public data use pseudonymous sample IDs and measured, non-identifying attributes.

## 5. Coding, quality control and reporting

1. Keep the **original submitted human F and natural-language notes untouched**, including ambiguous entries. Copy any later adjudicated F to a **separate field** with a rationale.
2. Use the six families and optional gameplay focus **only in a new v2 analyst coding pass**. Never relabel legacy topics as if they were originally coded under v2; mark any deterministic crosswalk as an approximation.
3. Report at least a **sample-level frequency** by family, a separate **named gameplay-focus** chart (especially AI), and an **explicit framing** comparison across the five periods. Multiple labels can overlap.
4. Verify contradictions and ambiguous cases against original texts; conduct a delayed, independent within-coder recode if reporting consistency. Comparing ChatGPT labels with a human is a **human–AI disagreement analysis**, not two independent human coders.
5. The study is restricted to English-labeled Steam **negative** reviews from five equally sampled periods. Findings are descriptive, not a population-weighted estimate or proof that particular DLC/patch changes caused complaints.

**Provenance:** Initial 50-case [Pilot](data/pilot_50_manual_codes.csv), 200-case [AI first pass](data/ai_first_pass_200_codes.csv), [full sample manifest](data/stratified_collection_manifest.json), and [AI use disclosure](HCDE410_A4_Proposal.ipynb). User's ongoing human review is private and should not be published without permission.
