# DAY58 AI review

Test ids DAY 58: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 45 | 6 | 3 | 54 |
| Math | 37 | 0 | 7 | 44 |
| **Total** | **82** | **6** | **10** | **98** |

Verdicts: key_correct 89, broken 9. Adjudicated: 16.

## Red: a teacher decides before publishing

- **Math M1 #2 (csv 2912)**: broken. Broken: the figure with the angle measures is unreadable, so x cannot be found and key C cannot be checked; the three missing-image issues are merged into one.
- **Math M1 #4 (csv 2914)**: broken. Broken: the scatterplot is unreadable, so neither the direction nor the 40 vs 190 rate can be checked against key D; duplicate missing-image issues merged.
- **Math M1 #5 (csv 2915)**: broken. Broken: the graph of f is unreadable, so the initial deposit (the y-intercept) cannot be read and key 15 cannot be verified; duplicate issues merged.
- **Math M1 #9 (csv 2919)**: broken. Broken: the graph of f is unreadable, so f(7) cannot be determined and key C cannot be checked; duplicate issues merged.
- **Math M1 #13 (csv 2923)**: broken. Broken: without the triangle figure it is unknown which angle is y, whether the triangle is right, or any side length, so key 31 is only a guess (it fits if the hypotenuse is 32 and KL is adjacent to y); duplicate issues merged.
- **Math M2 #4 (csv 2936)**: broken. Broken: all four answer tables are blank and their images unreadable, so key C cannot be checked; the four per-choice image issues and the duplicate missing-choice issue are merged.
- **Math M2 #10 (csv 2942)**: broken. Broken: all four choices are blank and the choice-table images cannot be opened, so the key B cannot be checked; the duplicate sonnet missing_image/missing_choice issues were merged into the script image issues plus one missing_choice issue.
- **R&W M1 #12 (csv 3653)**: broken. Broken: the table image cannot be read, and without its numbers B cannot be told apart from D, which makes the same Italy-versus-others comparison; key B is likely right but cannot be checked (the duplicate sonnet figure issue was dropped).
- **R&W M1 #14 (csv 3655)**: broken. Broken: the question asks students to use data from a table whose image cannot be read; the study's logic points to key D, but which way the responses went is only in the missing data (the duplicate sonnet figure issue was dropped).
- **R&W M2 #11 (csv 3679)**: key_correct. Key A stands: the claim that broken-wing display is exclusive to shorebirds is weakened only by non-shorebirds (great horned owl, ringed teal) performing it, and B, C and D involve shorebirds performing it or birds not performing it; the three missing_image issues are merged into one because the bank's SVG table could not be read and still needs to be restored.

## Yellow

- solver medium: 6
- solver disagrees with the key: 2

## Solvers

- solve_a (opus): disagrees with the bank key on 7, with the final key on 7; confidence high 86, medium 5, low 7.
- solve_b (sonnet): disagrees with the bank key on 9, with the final key on 9; confidence high 84, medium 7, low 7.
- Both disagree with the bank key: 7 (Math M1 #2 (csv 2912); Math M1 #4 (csv 2914); Math M1 #5 (csv 2915); Math M1 #9 (csv 2919); Math M1 #13 (csv 2923); Math M2 #4 (csv 2936); Math M2 #10 (csv 2942)).
- The two solvers disagree with each other: 4.

## Transcription

- Confidence: high 88, medium 0, low 10.
- Question and choice images: 17; kept as figures 1 (chart 1), the rest turned into text.
- Upscaled for the models: 0.

## Explanations

- Bank explanation: usable 0, minor_issue 0, wrong 0, mismatch 0, missing 98.
- Final: drafted 98, kept from the bank 0.

## Usage

Not logged.

## Notes from the session

SVG question images unreadable by tooling; affected questions replaced in fix step.
