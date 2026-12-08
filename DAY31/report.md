# DAY31 AI review

Test ids DAY31: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 43 | 9 | 2 | 54 |
| Math | 40 | 3 | 1 | 44 |
| **Total** | **83** | **12** | **3** | **98** |

Verdicts: key_correct 95, broken 1, ambiguous 1, key_wrong 1. Adjudicated: 24.

## Red: a teacher decides before publishing

- **Math M1 #10 (csv 1384)**: broken. The original image itself prints y = 13 at x = 1, which contradicts y = 4(x^2) + 5 (it should be 9), so the printed data is defective; the intended answer is still D (41), and the fix changes 13 to 9.
- **R&W M2 #14 (csv 1735)**: ambiguous. Key B looks wrong (raising the trade threshold would worsen, not relieve, a crisis caused by coins under 80% silver, while A raises silver percentage at no extra silver cost), but the solvers split at medium confidence, so it goes to a teacher with a proposed key change to A.
- **R&W M2 #27 (csv 1748)**: key_wrong. Key D → C. Key D is wrong because it only describes the scale ordering three named minerals; C is the only choice that generalizes (any mineral at 8 can scratch any at 5), and both solvers independently chose C.

## Yellow

- solver medium: 8
- solver disagrees with the key: 4
- transcription medium: 1
- content: typo: 1
- content: grammar: 1
- content: missing_info: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 4, with the final key on 3; confidence high 94, medium 4, low 0.
- solve_b (sonnet): disagrees with the bank key on 3, with the final key on 2; confidence high 90, medium 8, low 0.
- Both disagree with the bank key: 2 (R&W M2 #19 (csv 1740); R&W M2 #27 (csv 1748)).
- The two solvers disagree with each other: 3.

## Transcription

- Confidence: high 97, medium 1, low 0.
- Question and choice images: 84; kept as figures 8 (graph 6, geometry 1, chart 1), the rest turned into text.
- Upscaled for the models: 82.

## Explanations

- Bank explanation: usable 68, minor_issue 17, wrong 5, mismatch 3, missing 5.
- Final: drafted 51, kept from the bank 47.

## Usage

| Step | Model | Agents | Tokens | Est. API cost |
|---|---|---:|---:|---:|
| transcribe | sonnet | 10 | 787,967 | $2.21 |
| solve_a | opus | 10 | 723,278 | $4.05 |
| solve_b | sonnet | 10 | 721,278 | $2.02 |
| explain | sonnet | 10 | 830,542 | $2.33 |
| adjudicate | opus | 4 | 345,727 | $1.94 |
| **Subagents** | | 44 | **3,408,792** | **$12.54** |

Per question ≈ 34,783 tokens, ≈ $0.128 at API list prices (90/10 input/output split assumed; the main session is not included).

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **Math M1 #10 (csv 1384)** (red, corrected, high): Changed the x = 1 table value from 13 (misprinted in the original) to 9 so the table agrees with y = 4(x^2) + 5.
- **Math M1 #13 (csv 1387)** (yellow, no change, high): No change needed: the transcription matches the screenshot and the key 12 is correct.
- **Math M2 #8 (csv 1404)** (yellow, no change, high): No change needed: the four choice graphs are slightly blurry but legible, and only graph A crosses the x-axis at both -5 and 7.
- **Math M2 #17 (csv 1413)** (yellow, corrected, high): Fixed the typos f(z) and "increase of a" to f(x) and "increase of x", and removed stray spaces before commas.
- **R&W M1 #4 (csv 1694)** (yellow, corrected, high): Added "a" to choices A and B so grammar no longer eliminates them, italicized the film title, smoothed the illogical "photographed them to invent" clause, and rewrote the explanation.
- **R&W M1 #12 (csv 1706)** (yellow, corrected, high): The stem referred to a nonexistent "journalist’s claim"; it now points to the claim in the text (UN estimates can be significantly higher than city-proper populations). Table matches the screenshot.
- **R&W M1 #13 (csv 1707)** (yellow, corrected, high): Fixed "as evident by the" to "as evidenced by the ______" so the completion is clear, and replaced the unfinished explanation; the graph screenshot is clear and kept.
- **R&W M1 #21 (csv 1715)** (yellow, corrected, high): Changed the five-underscore blank to the standard six, italicized the ship name, and rewrote the explanation (it misspelled the ship as "Pinoia" and lacked the answer line).
- **R&W M2 #8 (csv 1729)** (yellow, corrected, high): Italicized the story and collection titles and replaced the explanation, which had no answer line; the question itself is clear and key C is supported.
- **R&W M2 #10 (csv 1731)** (yellow, corrected, high): Italicized the exhibition titles in choices A and D to match the passage; the question and key B are otherwise correct and match the screenshot.
- **R&W M2 #14 (csv 1735)** (red, corrected, invented, high): Changed the key from B to A (raising the trade threshold would worsen the crisis) and rewrote choices A and D as mirror options so only A raises the coins' silver percentage: the old D (heavier coins, same proportion) let solvers argue for it; also lowercased the choices and made apostrophes consistent.
- **R&W M2 #18 (csv 1739)** (yellow, no change, high): No change needed: the solvers disagreed, but 'for instance' belongs with Macchia's clause as an example of the variety of topics, so A is the only logical, correctly punctuated choice.
- **R&W M2 #19 (csv 1740)** (yellow, corrected, high): Removed the stray quotation marks around the whole passage, changed the single quotes around krummholz to double quotes, and italicized the book title; the key A and explanation are correct.
- **R&W M2 #26 (csv 1747)** (yellow, no change, high): No change needed: the transcription matches the screenshot and A is the only choice that states Einstein's argument and places it in historical context.
- **R&W M2 #27 (csv 1748)** (red, no change, high): Our version already has key C, the review's corrected key, and the explanation already supports C, so no change is needed.
