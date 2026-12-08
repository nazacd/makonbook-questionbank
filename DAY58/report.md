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

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **Math M1 #2 (csv 2912)** (red, invented, redrawn, high): The figure was missing and unrecoverable, so I wrote a new parallel-lines question with a drawn figure (same-side interior angles, 61 and x), keeping 119 as key C.
- **Math M1 #4 (csv 2914)** (red, invented, redrawn, high): The scatterplot was missing, so I drew a new one whose line of best fit is y = 40x + 190, which keeps the original choices and key D correct.
- **Math M1 #5 (csv 2915)** (red, invented, redrawn, high): The graph was missing, so I drew a new graph of f with y-intercept 15 (gridlines every 5 dollars), keeping the stem and key 15.
- **Math M1 #9 (csv 2919)** (red, invented, redrawn, high): The graph was missing, so I drew the polynomial f(x) = -(x+2)(x-3)(x-7)/14, which has a zero at x = 7 and makes the distractors -3 = f(0) and 2 = f(5), keeping key C.
- **Math M1 #13 (csv 2923)** (red, invented, redrawn, high): The triangle figure was missing, so I drew a right triangle (right angle at L, angle y at K, hypotenuse JK = 32) and stated it in the stem, which makes key 31 certain.
- **Math M2 #4 (csv 2936)** (red, invented, high): The four answer tables were missing, so I wrote four new three-row tables (as pipe tables) where only table C satisfies both inequalities, keeping the stem and key C.
- **Math M2 #10 (csv 2942)** (red, invented, high): The four frequency tables were missing, so I wrote four new tables (values 2, 4, 6, 8, each with total frequency 10) whose means are 4, 6, 5 and 5.4, keeping key B.
- **R&W M1 #8 (csv 3649)** (yellow, corrected, high): The question is complete and key A is right; I only italicized the titles *Stalingrad*, *Life and Fate* and *Harper’s Magazine* as the SAT prints them.
- **R&W M1 #12 (csv 3653)** (red, invented, high): The table image was unreadable and the named study's data could not be recovered (choices A and D even disagreed on Ireland's count), so I replaced it with a new command-of-evidence question about a generic study with a pipe table.
- **R&W M1 #14 (csv 3655)** (red, invented, high): The table image was unreadable and the named study's data could not be recovered, so I replaced it with a new command-of-evidence question about a generic hummingbird study with a pipe table and the same complete-the-statement format.
- **R&W M1 #22 (csv 3663)** (yellow, no change, high): No change needed: one solver was unsure, but the question is clear and B is right, since memorizing the charts is a further distinctive feature rather than a contrast.
- **R&W M2 #8 (csv 3676)** (yellow, no change, high): No change needed: the question is complete and C is the only statement both authors would accept.
- **R&W M2 #11 (csv 3679)** (red, restored, medium): Restored the missing table as a pipe table built from the bird, order, and display facts that the four choices state, so the stem's 'data from the table' is on the page.
- **R&W M2 #15 (csv 3683)** (yellow, no change, high): No change needed: the question is complete and D is the only logical completion.
- **R&W M2 #19 (csv 3687)** (yellow, no change, high): No change needed: one solver disagreed, but 'the former in... and the latter in...' is a verbless phrase attached to the main clause with a comma, so B is right.
- **R&W M2 #20 (csv 3688)** (yellow, no change, high): No change needed: the solver was only moderately sure, but the text and choices are complete and B is the only choice that follows Standard English conventions.
