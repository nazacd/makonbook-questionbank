# DAY59 AI review

Test ids DAY 59: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 46 | 7 | 1 | 54 |
| Math | 35 | 7 | 2 | 44 |
| **Total** | **81** | **14** | **3** | **98** |

Verdicts: key_correct 95, key_wrong 1, ambiguous 1, broken 1. Adjudicated: 17.

## Red: a teacher decides before publishing

- **Math M2 #2 (csv 2631)**: key_wrong. Key D → A. Key D is provably wrong: replacing 38 with 33 lowers the mean (23 to about 22.4) and leaves the median at 24, so A is the unique correct answer.
- **Math M2 #18 (csv 2634)**: ambiguous. Both B (SAS: 30/90 = 35/105 with the equal included 52° angles) and the key C (AA) prove similarity, so the question has two correct answers; changing B to PQ=60 would leave C unique.
- **R&W M1 #19 (csv 3361)**: broken. The bank passage itself has a stray comma after the blank, so no choice yields a grammatical sentence as printed; with the comma removed the intended key D (comma after the introductory phrase) is clearly correct.

## Yellow

- solver medium: 14
- content: typo: 5
- transcription medium: 4
- content: image_text_mismatch: 1
- content: missing_info: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 2, with the final key on 1; confidence high 93, medium 4, low 1.
- solve_b (sonnet): disagrees with the bank key on 2, with the final key on 1; confidence high 86, medium 11, low 1.
- Both disagree with the bank key: 2 (Math M2 #2 (csv 2631); Math M2 #18 (csv 2634)).
- The two solvers disagree with each other: 0.

## Transcription

- Confidence: high 94, medium 4, low 0.
- Question and choice images: 14; kept as figures 11 (graph 6, chart 3, geometry 1, scatterplot 1), the rest turned into text.
- Upscaled for the models: 2.

## Explanations

- Bank explanation: usable 0, minor_issue 0, wrong 0, mismatch 0, missing 98.
- Final: drafted 98, kept from the bank 0.

## Usage

Not logged.

## Notes from the session

SVG question images unreadable by tooling; affected questions replaced in fix step.

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **Math M1 #17 (csv 2616)** (yellow, corrected, high): Repaired the garbled equation in the stem to \(10x+26{,}255=26{,}956\) and set x in math format.
- **Math M1 #19 (csv 2620)** (yellow, corrected, high): Fixed the stray variable p in choice A to y.
- **Math M2 #2 (csv 2631)** (red, corrected, high): Set the key to A (the bank's D is wrong: X's mean is greater and the medians are equal), wrote a matching explanation, and tidied the data-set formatting.
- **Math M2 #7 (csv 2646)** (yellow, invented, high): Changed the inequality from 4x + 5y < 9 to 4x + 4y < 8 so its boundary passes exactly through (2, 0) and (0, 2) as drawn in the choice graphs, and rewrote the explanation.
- **Math M2 #9 (csv 2643)** (yellow, corrected, high): Fixed the OCR error 8IT/13 to 8π/13 in the stem, wrote π as \pi in choices C and D, and dropped the explanation's note about the typo.
- **Math M2 #11 (csv 2645)** (yellow, restored, corrected, high): Restored the missing \(x\) in "The ratio \(x\) to \(y\)", removed the stray space before the comma, and dropped the explanation's remark about the missing letter.
- **Math M2 #13 (csv 2649)** (yellow, corrected, high): Corrected the decimal comma in 1,40 to 1.40 and braced the exponent; removed the explanation's note about reading the base.
- **Math M2 #18 (csv 2634)** (red, corrected, invented, high): Fixed the typo POR to PQR and changed choice B's PQ from 90 to 60 so it no longer proves similarity by SAS, leaving C as the only correct answer.
- **Math M2 #19 (csv 2633)** (yellow, restored, corrected, high): Restored the minus sign missing in the second factor (x - sqrt(4k+9)), removed stray spacing, and capitalized "What".
- **R&W M1 #4 (csv 3346)** (yellow, no change, high): No change needed: the solver was only moderately sure, but the text is complete and untrained participants easily following a complex beat clearly points to an instinctive ability.
- **R&W M1 #9 (csv 3351)** (yellow, corrected, high): Replaced the hyphens around 'mostly from beach cobbles' with em dashes; the question and key are otherwise sound.
- **R&W M1 #19 (csv 3361)** (red, corrected, high): Removed the stray comma after the blank (placing the blank after the italic title fragment) and capitalized the stem so each choice reads cleanly in the sentence.
- **R&W M2 #4 (csv 3374)** (yellow, no change, high): No change needed: the solver was unsure, but the passage is complete and the key is right.
- **R&W M2 #14 (csv 3384)** (yellow, no change, high): No change needed: the question is clear, complete, and the key is correct.
- **R&W M2 #16 (csv 3386)** (yellow, corrected, high): Replaced the hyphens around the 'including ... Mexico' aside with em dashes; the question and key are otherwise sound.
- **R&W M2 #25 (csv 3395)** (yellow, no change, high): No change needed: the solver was only moderately confident, but the passage, choices and key are clear and complete, and only B fits the logic.
- **R&W M2 #27 (csv 3397)** (yellow, corrected, high): Restored the em dashes around "as Stoecker et al. note" in choice A, which had a missing opening dash and a hyphen in place of the closing one.
