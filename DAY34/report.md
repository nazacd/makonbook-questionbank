# DAY34 AI review

Test ids DAY34: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 42 | 11 | 1 | 54 |
| Math | 38 | 4 | 2 | 44 |
| **Total** | **80** | **15** | **3** | **98** |

Verdicts: key_correct 95, broken 3. Adjudicated: 21.

## Red: a teacher decides before publishing

- **Math M1 #15 (csv 1529)**: broken. As printed (and matching the bank CSV), y = x^2 and y = 8x + 16 give x = 4 ± 4√2, so no choice is correct and key C fails; the intended equation is unclear (x^2 + y + 3 = 3 would give B, not C), so a teacher must fix the question.
- **Math M2 #6 (csv 1542)**: broken. The original images confirm the stem has +3t while choice B has -3t, so the difference 4t^4 + 4t^3 - 9t^2 + 3t matches no choice; changing the stem's +3t to -3t makes B correct and keeps choice A's -3t distractor consistent.
- **R&W M2 #16 (csv 1898)**: broken. The bank's own passage has a semicolon after the blank, so key C yields ";;" and only A fits as printed; the semicolon is almost certainly an error, and removing it restores the intended key C (comma before the parenthetical "for example", semicolon joining the two independent clauses).

## Yellow

- solver medium: 9
- transcription medium: 4
- solver disagrees with the key: 2
- solver low: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 2, with the final key on 2; confidence high 93, medium 3, low 2.
- solve_b (sonnet): disagrees with the bank key on 5, with the final key on 5; confidence high 91, medium 6, low 1.
- Both disagree with the bank key: 2 (Math M1 #15 (csv 1529); Math M2 #6 (csv 1542)).
- The two solvers disagree with each other: 3.

## Transcription

- Confidence: high 94, medium 4, low 0.
- Question and choice images: 129; kept as figures 10 (graph 6, geometry 3, scatterplot 1), the rest turned into text.
- Upscaled for the models: 125.

## Explanations

- Bank explanation: usable 64, minor_issue 15, wrong 8, mismatch 5, missing 6.
- Final: drafted 49, kept from the bank 49.

## Usage

Not logged.

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **Math M1 #2 (csv 1516)** (yellow, redrawn, high): Redrew the heavily watermarked figure exactly (same lines, labels and angle positions); text and key unchanged.
- **Math M1 #5 (csv 1519)** (yellow, redrawn, high): Redrew the heavily watermarked graph exactly (solid boundary at y = 33, shading above) with gridlines aligned to the tick labels and the x-axis on a gridline; text, choices and key unchanged.
- **Math M1 #13 (csv 1527)** (yellow, redrawn, corrected, high): Redrew the watermarked graph exactly (line through (0, 2) and (3, 0)) and wrote choice A as a LaTeX fraction; key unchanged.
- **Math M1 #15 (csv 1529)** (red, invented, high): As transcribed the system gave x = 4 ± 4√2 (no choice correct); changed the second equation to 4x - 4 - y = 0 so the system has the single solution (2, 4), matching key C.
- **Math M1 #18 (csv 1532)** (yellow, no change, high): No change needed: the figure (right angle at S, hypotenuse RT = 79) is legible, the stem matches the original, and the key 78/79 with decimal forms .9873 and 0.987 is correct.
- **Math M2 #6 (csv 1542)** (red, invented, high): The original stem's +3t made no choice correct; changed it to -3t so the difference matches key B, and rewrote the explanation.
- **R&W M1 #15 (csv 1870)** (yellow, corrected, high): Lowercased the first word of each choice, since each completes the sentence mid-text; the key A is correct.
- **R&W M1 #19 (csv 1874)** (yellow, no change, high): No change needed: the question is clear and key B is correct; the explanation already states B.
- **R&W M1 #23 (csv 1878)** (yellow, no change, high): No change needed: the question is clear and key D is correct.
- **R&W M2 #6 (csv 1888)** (yellow, corrected, high): Restored the missing opening article "A" in choice A; passage matches the screenshot.
- **R&W M2 #12 (csv 1894)** (yellow, no change, high): No change needed: the question is complete and key A is correct.
- **R&W M2 #13 (csv 1895)** (yellow, no change, high): No change needed: the question is clear and key C is correct.
- **R&W M2 #16 (csv 1898)** (red, corrected, high): Removed the stray semicolon after the blank, which made key C produce a double semicolon, and rewrote the explanation (it had been changed to argue for A).
- **R&W M2 #17 (csv 1899)** (yellow, no change, high): No change needed: the question is clear and key D is correct.
- **R&W M2 #18 (csv 1900)** (yellow, corrected, high): Italicized the album title and replaced the explanation, which wrongly described the period as separating thoughts "within a single sentence."
- **R&W M2 #20 (csv 1902)** (yellow, no change, high): No change needed: the question matches the review, the key is right, and the explanation already gives the correct restrictive-appositive reasoning.
- **R&W M2 #23 (csv 1905)** (yellow, no change, high): No change needed: the text is clear and the key is right.
- **R&W M2 #27 (csv 1909)** (yellow, no change, high): No change needed: the notes match the screenshot exactly and the key is right.
