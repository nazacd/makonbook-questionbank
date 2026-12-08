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
