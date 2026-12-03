# DAY47 AI review

Test ids DAY47: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 42 | 6 | 6 | 54 |
| Math | 41 | 2 | 1 | 44 |
| **Total** | **83** | **8** | **7** | **98** |

Verdicts: key_correct 92, broken 3, key_wrong 3. Adjudicated: 24.

## Red: a teacher decides before publishing

- **Math M2 #15 (csv 2056)**: broken. Broken: the bank's own first inequality is garbled ("y <- 5x-21"), and as printed no table satisfies the system. Only D passes y > -3x - 8, so D is clearly the intended key, but the correct first inequality (for example y < -5x + 21 or y > -5x - 21) cannot be recovered with confidence, so a teacher should restore it from the source; the typo issue is kept and the duplicate ambiguous issue is merged into it.
- **R&W M1 #21 (csv 2627)**: key_wrong. Key C → A. Key wrong: "consist" is the main verb, so the blank must be the participle "classified" (A); C's "are classified" adds a second finite verb with no connector, as both solvers and the explanation check found.
- **R&W M1 #23 (csv 2629)**: key_wrong. Key B → A. Key B is wrong: the sage-leaf stamping is an additional anti-counterfeiting step, not a specification of the threads and muscovite, so the additive "Moreover" (A) is the answer, as both solvers found.
- **R&W M2 #7 (csv 2649)**: key_correct. Key B is correct: Text 1 says scholarship overrepresents fragmented works and neglects coherent ones, and Text 2 says the focus on fragmentation versus coherence inhibits other inquiry, so both see the current focus as unnecessarily limiting; the cropped last line does not affect the answer, so the two duplicate missing_info issues were merged and downgraded from blocking to content.
- **R&W M2 #12 (csv 2655)**: broken. Broken as printed: the word "among" is missing before the blank, and once it is restored the pronoun must refer to the museum's collection, so the answer is A (its), not the bank's B.
- **R&W M2 #16 (csv 2660)**: broken. Broken as printed: the stray '."' and the capital 'In' after the blank make the choices produce doubled punctuation, which led solver 2 to choose C; with the passage restored, two independent clauses need the semicolon, so key A stands.
- **R&W M2 #27 (csv 2677)**: key_wrong. Key D → A. Key D is wrong because it says the formula overrepresents "more populated districts," contradicting the notes; A is the only choice that refutes the claim accurately, and the duplicate choice B reports are merged into one cosmetic typo.

## Yellow

- solver medium: 3
- solver disagrees with the key: 3
- content: choice_formatting: 2
- transcription medium: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 6, with the final key on 3; confidence high 96, medium 1, low 1.
- solve_b (sonnet): disagrees with the bank key on 8, with the final key on 5; confidence high 92, medium 5, low 1.
- Both disagree with the bank key: 6 (Math M2 #15 (csv 2056); R&W M1 #21 (csv 2627); R&W M1 #23 (csv 2629); R&W M2 #12 (csv 2655); R&W M2 #20 (csv 2666); R&W M2 #27 (csv 2677)).
- The two solvers disagree with each other: 3.

## Transcription

- Confidence: high 95, medium 2, low 1.
- Question and choice images: 117; kept as figures 6 (graph 2, geometry 2, chart 2), the rest turned into text.
- Upscaled for the models: 117.

## Explanations

- Bank explanation: usable 67, minor_issue 12, wrong 15, mismatch 1, missing 3.
- Final: drafted 58, kept from the bank 40.

## Usage

| Step | Model | Agents | Tokens | Est. API cost |
|---|---|---:|---:|---:|
| transcribe | sonnet | 10 | 809,657 | $2.27 |
| solve_a | opus | 10 | 737,448 | $4.13 |
| solve_b | sonnet | 10 | 734,114 | $2.06 |
| explain | sonnet | 10 | 857,347 | $2.40 |
| adjudicate | opus | 3 | 259,745 | $1.45 |
| **Subagents** | | 43 | **3,398,311** | **$12.31** |

Per question ≈ 34,676 tokens, ≈ $0.126 at API list prices (90/10 input/output split assumed; the main session is not included).

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **Math M1 #22 (csv 2033)** (yellow, no change, high): No change needed: the stem and all four choices match the original screenshots, and key D is correct.
- **Math M2 #11 (csv 2044)** (yellow, no change, high): No change needed: the solver was unsure, but the histogram is readable (3, 6, 2, 1, 2 salmon), the text matches the original, and key B is correct.
- **Math M2 #15 (csv 2056)** (red, invented, medium): The first inequality was garbled ("y <- 5x-21") and as printed no table satisfies the system; rewrote it as y < -5x + 21 (one sign changed), which D satisfies, and tidied the spacing of both inequalities. **A person must:** If the original source is available, confirm the first inequality: the bank's "y <- 5x-21" is garbled and was reconstructed as y < -5x + 21.
- **R&W M1 #19 (csv 2621)** (yellow, no change, high): No change needed: the solver was unsure, but the sentence is clear and key B (a comma before the absolute phrase) is the only standard choice; the explanation already labels the phrase correctly.
- **R&W M1 #21 (csv 2627)** (red, corrected, high): Changed the key from C to A per the key_wrong verdict ("consist" is the main verb, so the blank needs the participle "classified") and wrote a new explanation for the new key.
- **R&W M1 #23 (csv 2629)** (red, corrected, high): The key is already A (Moreover), matching the review's key_wrong fix, and the explanation already supports A; I only added the trailing commas the transitions need before "he stamped," as on the SAT.
- **R&W M1 #24 (csv 2630)** (yellow, restored, high): Restored the missing opening word "A" in choice A; the notes match the original screenshot and the key is right.
- **R&W M1 #25 (csv 2631)** (yellow, restored, high): Restored the missing opening word "A" in choice A; the notes match the original screenshot and the key is right.
- **R&W M2 #1 (csv 2634)** (yellow, no change, high): No change needed: a solver was only moderately confident, but the question is clear and "popular" is the only word that fits "Nonetheless" and the "fifth most commonly used password" example.
- **R&W M2 #7 (csv 2649)** (red, restored, high): Restored the cropped last words of Text 2 ("modernist era."), whose tops are visible in the screenshot, so the sentence is complete; the key B is unaffected.
- **R&W M2 #12 (csv 2655)** (red, restored, corrected, high): Restored the missing word "among" before the blank, set the key to A (its), since the collection belongs to the singular museum, and rewrote the explanation for the new text and key.
- **R&W M2 #16 (csv 2660)** (red, corrected, high): Removed the stray closing quote, period and capital "In" after the blank (a transcription slip that let the passage end the sentence itself) and rewrote the explanation, which had answered C.
- **R&W M2 #19 (csv 2664)** (yellow, no change, medium): No change: one solver chose B, but the question is clear and key A is right, and the existing explanation already addresses B.
- **R&W M2 #20 (csv 2666)** (yellow, no change, medium): No change: both solvers disagreed with the key, but the question is grammatical as written, key C is the only choice without a comma splice, and the explanation is correct.
- **R&W M2 #27 (csv 2677)** (red, restored, high): Restored the missing opening "A" in choice B; the stored key is already A (the review's key_wrong refers to the bank's D), and the notes match the original screenshot.
