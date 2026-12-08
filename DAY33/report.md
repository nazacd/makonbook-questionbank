# DAY33 AI review

Test ids DAY33: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 37 | 14 | 3 | 54 |
| Math | 37 | 5 | 2 | 44 |
| **Total** | **74** | **19** | **5** | **98** |

Verdicts: key_correct 93, broken 2, key_wrong 2, ambiguous 1. Adjudicated: 27.

## Red: a teacher decides before publishing

- **Math M2 #14 (csv 1506)**: broken. Broken because choices C and D are blank; the math supports A (removing the maximum 78.2 lowers the mean, but the 5th and 6th values both lie in the 50-55 bin so the median need not drop), and the standard missing choices are proposed.
- **Math M2 #18 (csv 1510)**: key_wrong. Key A → C. Key A gives only the upper bound; x = 1 satisfies it but cannot form a triangle with 8 and 13, so the correct answer is C (5 < x < 21).
- **R&W M1 #10 (csv 1812)**: key_wrong. Key A → C. Key A is an unsupported inference about how many categories individuals choose, while C is directly confirmed by the table (58 > 53, 56 < 63), so the key should be C.
- **R&W M1 #23 (csv 1825)**: ambiguous. Marked ambiguous: the second sentence restates the first (the two functions become 'bifunctional'), so 'That is,' is very likely the intended answer, but 'Moreover' does not strictly contradict the text, so a key change to C is proposed for a teacher to approve.
- **R&W M2 #17 (csv 1846)**: broken. Broken: the printed passage already contains the period and closing quotation mark after the blank, which makes key C impossible and turns D into the only fit, so the passage was evidently corrupted from the version the key was written for; a teacher should restore the original sentence boundary.

## Yellow

- solver medium: 15
- solver disagrees with the key: 4
- content: image_text_mismatch: 1
- content: choice_formatting: 1
- transcription medium: 1
- content: typo: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 5, with the final key on 3; confidence high 92, medium 6, low 0.
- solve_b (sonnet): disagrees with the bank key on 7, with the final key on 5; confidence high 86, medium 12, low 0.
- Both disagree with the bank key: 4 (Math M2 #18 (csv 1510); R&W M1 #10 (csv 1812); R&W M1 #23 (csv 1825); R&W M2 #17 (csv 1846)).
- The two solvers disagree with each other: 4.

## Transcription

- Confidence: high 96, medium 2, low 0.
- Question and choice images: 79; kept as figures 8 (geometry 3, graph 2, chart 2, scatterplot 1), the rest turned into text.
- Upscaled for the models: 71.

## Explanations

- Bank explanation: usable 58, minor_issue 18, wrong 15, mismatch 3, missing 4.
- Final: drafted 56, kept from the bank 42.

## Usage

| Step | Model | Agents | Tokens | Est. API cost |
|---|---|---:|---:|---:|
| transcribe | sonnet | 10 | 785,548 | $2.20 |
| solve_a | opus | 10 | 723,755 | $4.05 |
| solve_b | sonnet | 10 | 720,325 | $2.02 |
| explain | sonnet | 10 | 844,221 | $2.36 |
| adjudicate | opus | 5 | 424,295 | $2.38 |
| **Subagents** | | 45 | **3,498,144** | **$13.01** |

Per question ≈ 35,695 tokens, ≈ $0.133 at API list prices (90/10 input/output split assumed; the main session is not included).

## Notes from the session

Source row issue: math-m2-14 has empty choices C and D in the bank export (blocking missing_choice flagged at prep).

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **Math M1 #5 (csv 1476)** (yellow, corrected, redrawn, high): Redrew the figure with the angle below n right of k labeled t (the original mislabeled it a second r) so choice D refers to a labeled angle; explanation updated.
- **Math M1 #10 (csv 1481)** (yellow, corrected, redrawn, high): Added the missing minus sign to choice B (-0.79) and redrew the watermarked scatterplot with the same points and line (y = 11 - 0.79x); explanation updated.
- **Math M2 #3 (csv 1496)** (yellow, no change, high): No change needed: the transcription matches the screenshot and f(0)=8 is the distance between the station and the border, key A.
- **Math M2 #6 (csv 1499)** (yellow, corrected, redrawn, high): Removed stray quotation marks from choice A and redrew the graph exactly as y = 33 - x so it meets the x-axis at (33, 0) and is not cropped.
- **Math M2 #9 (csv 1501)** (yellow, corrected, high): Fixed the stem typos ("y." to "y,", "z seconds" to "x seconds") and the inequality formatting; the clear graph is kept.
- **Math M2 #14 (csv 1506)** (red, restored, redrawn, high): Restored blank choices C and D with the standard Roman-numeral options and redrew the watermarked screenshot (which also repeated the question text) as a clean SVG histogram with bars 1, 2, 3, 3, 1, 0, 0, 1.
- **Math M2 #18 (csv 1510)** (red, corrected, high): Changed the key from A to C, since the third side must satisfy 5 < x < 21, and wrote a full explanation for C.
- **R&W M1 #4 (csv 1806)** (yellow, no change, high): No change needed: the text is complete and clear, and the key D is right.
- **R&W M1 #10 (csv 1812)** (red, no change, high): Key is already C (the review's fix) and the explanation already supports C; the table matches the screenshot, so nothing needs changing.
- **R&W M1 #13 (csv 1815)** (yellow, corrected, high): Italicized film titles in the choices (as in the table) and rewrote the explanation to cover all choices and end with the answer line; key B unchanged.
- **R&W M1 #18 (csv 1820)** (yellow, corrected, high): Removed the stray space in choice C ("models— which" to "models—which") and rewrote the explanation; key C unchanged.
- **R&W M1 #19 (csv 1821)** (yellow, no change, high): The question is clear and key B is right; the solver split was resolved because "For one" cannot introduce the Serna decision, which the text calls "another such event."
- **R&W M1 #21 (csv 1823)** (yellow, no change, high): The question is clear and key D is right: seats are awarded in accordance with the tabulated votes.
- **R&W M1 #22 (csv 1824)** (yellow, no change, high): No change needed: the text is complete and 'Often,' is the only transition that fits the general claim illustrated by molybdenum.
- **R&W M1 #23 (csv 1825)** (red, invented, high): Replaced with a new transitions question written from scratch: in the old text the second sentence followed from the first, so a causal transition fit but none was offered, leaving In fact and Moreover both partly plausible.
- **R&W M2 #3 (csv 1832)** (yellow, corrected, high): Fixed the blank to six underscores and 'from 1910–1920' to 'from 1910 to 1920', and replaced Laura Esquivel (who began publishing in 1989) with Mariano Azuela, a novelist of the Revolution years, so the example is factually correct.
- **R&W M2 #6 (csv 1835)** (yellow, corrected, high): Restored the missing 'A' at the start of choice D and replaced the hyphen with a dash after '(CMN)' and added the missing dash before 'a crucial step'.
- **R&W M2 #13 (csv 1842)** (yellow, corrected, high): Question is fine as is; rewrote the explanation so it follows the text's moisture-loss-to-oil reasoning and ends with the answer line.
- **R&W M2 #17 (csv 1846)** (red, restored, corrected, high): Removed the stray period and closing quotation mark after the blank and lowercased "in 1947" so the blank is the boundary between two independent clauses (as the choices and key require); made the choices' quotation marks curly to match the passage.
- **R&W M2 #19 (csv 1848)** (yellow, no change, high): No change needed: the text is complete and key C is the only answer that correctly separates the two independent clauses.
- **R&W M2 #21 (csv 1850)** (yellow, no change, high): No change needed: the question is clear and the key and explanation are correct.
- **R&W M2 #22 (csv 1851)** (yellow, corrected, high): Added the missing comma to choice B so it is formatted like the other transitions.
- **R&W M2 #23 (csv 1852)** (yellow, no change, high): No change needed: the question is clear and key A and the explanation are correct.
- **R&W M2 #27 (csv 1855)** (yellow, no change, high): No change needed: the notes match the original screenshot, the choices are clear, and B is the only choice that introduces Arnold without re-explaining the MBC project to an audience that already knows it.
