# DAY57 AI review

Test ids DAY 57: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 46 | 3 | 5 | 54 |
| Math | 32 | 3 | 9 | 44 |
| **Total** | **78** | **6** | **14** | **98** |

Verdicts: key_correct 85, broken 13. Adjudicated: 20.

## Red: a teacher decides before publishing

- **Math M1 #11 (csv 3006)**: broken. Broken: the table the choices depend on is missing (unreadable SVG), so the key D cannot be checked; the two sonnet missing_image issues were merged into one as duplicates.
- **Math M1 #16 (csv 3011)**: broken. Broken: the table is missing (unreadable SVG), and without it A and B cannot be told apart, so key A cannot be verified; duplicate sonnet issues were merged.
- **Math M1 #17 (csv 3012)**: broken. Broken: the triangle figure is missing (unreadable SVG), so the key 14/29 cannot be checked; duplicate sonnet issues were merged.
- **Math M2 #1 (csv 3018)**: broken. Broken: the scatterplot is missing (unreadable SVG); key B (276 is about 40 times 6.9, same base 2.11) is very likely right, but without the plot choice D, which equals 40 times (2.11^x + 1), cannot be ruled out; duplicate sonnet issues were merged.
- **Math M2 #4 (csv 3021)**: broken. Broken: the only source of the answer is the graph, whose SVG is unreadable, so the key 10 cannot be checked; the two sonnet missing_image issues were merged into the script one as duplicates.
- **Math M2 #8 (csv 3025)**: broken. Broken: the intersection point can only be read from the graph, whose SVG is unreadable, so the key A cannot be checked; duplicate missing_image issues were merged.
- **Math M2 #10 (csv 3027)**: broken. Broken: the frequencies exist only in the bar graph, whose SVG is unreadable, so the key D cannot be checked; duplicate missing_image issues were merged.
- **Math M2 #14 (csv 3031)**: broken. Broken: the slope can only be read from the graph, whose SVG is unreadable, so the key C cannot be checked; duplicate missing_image issues were merged, and the transcription is split back into the bank's passage and stem.
- **Math M2 #17 (csv 3034)**: broken. Broken: the angle measures exist only in the figure, whose SVG is unreadable, so the key C cannot be checked; duplicate missing_image issues were merged.
- **R&W M1 #11 (csv 3760)**: broken. Broken: the table of hours worked is missing (its SVG cannot be opened), so the choices cannot be checked and key B cannot be confirmed or refuted; the three duplicate missing_image issues are merged into one.
- **R&W M1 #12 (csv 3761)**: broken. Broken: the table of Oklahoma industry data is missing (its SVG cannot be opened), so key D cannot be verified; the three duplicate missing_image issues are merged into one.
- **R&W M2 #10 (csv 3786)**: broken. Broken: the graph of nut prices is missing (its SVG cannot be opened) and the four choices differ only in the season, so key C cannot be verified; the duplicate missing_image issues are merged into one.
- **R&W M2 #11 (csv 3787)**: broken. Broken: the fish-count graph is missing, and the text only rules out A (72 exceeds 62), leaving B, C, and D indistinguishable, so key D cannot be verified; the two duplicate missing_image issues are merged into one.
- **R&W M2 #12 (csv 3788)**: key_correct. Key B is correct on logic alone: it is the only choice that compares a large-population, low-density country with a smaller-population, higher-density one, as the claim requires (A ignores density, C describes similar densities, D compares years). The missing table is kept as one content-level issue, downgraded from blocking because the question can still be answered, and the duplicate issues are merged.

## Yellow

- solver medium: 3
- content: ambiguous: 2
- transcription medium: 2
- content: choice_formatting: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 12, with the final key on 12; confidence high 83, medium 3, low 12.
- solve_b (sonnet): disagrees with the bank key on 11, with the final key on 11; confidence high 82, medium 4, low 12.
- Both disagree with the bank key: 11 (Math M1 #11 (csv 3006); Math M1 #16 (csv 3011); Math M1 #17 (csv 3012); Math M2 #4 (csv 3021); Math M2 #8 (csv 3025); Math M2 #10 (csv 3027); Math M2 #14 (csv 3031); Math M2 #17 (csv 3034); R&W M1 #11 (csv 3760); R&W M1 #12 (csv 3761); R&W M2 #11 (csv 3787)).
- The two solvers disagree with each other: 4.

## Transcription

- Confidence: high 82, medium 2, low 14.
- Question and choice images: 14; kept as figures 0 (none), the rest turned into text.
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

- **Math M1 #11 (csv 3006)** (red, invented, high): The table was missing (unreadable image), so a pipe table consistent with the bank key D (h(x)=2^x+27) was written into the stem and the explanation rewritten.
- **Math M1 #13 (csv 3008)** (yellow, no change, high): No change needed: the accepted list already contains 1, 6 and 9, which is exactly the review's proposed fix, and the question and explanation are correct.
- **Math M1 #16 (csv 3011)** (red, invented, high): The table was missing (unreadable image), so a pipe table consistent with the bank key A (p=34c+9) was written into the stem and the explanation rewritten.
- **Math M1 #17 (csv 3012)** (red, redrawn, invented, high): The triangle figure was missing (unreadable image), so a right triangle labeled with opposite side 14 and hypotenuse 29 (matching key 14/29) was drawn in SVG, and decimal forms were added to the accepted list.
- **Math M1 #19 (csv 3014)** (yellow, no change, high): No change needed: the accepted list already contains both 11 and 140, which is exactly the review's proposed fix, and the explanation is correct.
- **Math M2 #1 (csv 3018)** (red, invented, redrawn, high): The scatterplot image was unreadable, so I drew a new scatterplot of data set A with points following about 6.9(2.11)^x, which matches the existing choices and key, and updated the explanation.
- **Math M2 #4 (csv 3021)** (red, invented, redrawn, high): The graph image was unreadable, so I drew the line y = -2x + 10, whose y-intercept is (0, 10), matching the key, and put the figure before the stem.
- **Math M2 #8 (csv 3025)** (red, invented, redrawn, high): The graph image was unreadable, so I drew the line y = 5 - x/5 and the curve y = 2^(x-3), which meet only at (5, 4), matching the key, and rewrote the explanation.
- **Math M2 #10 (csv 3027)** (red, invented, redrawn, high): The bar graph image was unreadable, so I drew a new bar graph (A 8, B 14, C 10, D 6, E 18) in which only D is one-third of E, matching the key, and rewrote the explanation.
- **Math M2 #12 (csv 3029)** (yellow, corrected, high): Removed the word "shown" because the triangle figure is unreadable and the text alone gives everything needed.
- **Math M2 #14 (csv 3031)** (red, invented, redrawn, high): The original graph is unreadable, so I drew a new graph of y = x/4 + 1 through lattice points (-4, 0), (0, 1), (4, 2), (8, 3) so the slope 1/4 (key C) can be read, and rewrote the explanation to use those points.
- **Math M2 #17 (csv 3034)** (red, invented, redrawn, high): The original triangle figure is unreadable, so I drew a new triangle with angles x°, (x + 24)° and 66° (drawn to scale as 45°, 69°, 66°) so that the existing choices work with key C, and rewrote the explanation.
- **R&W M1 #11 (csv 3760)** (red, invented, high): The table of real national data is missing and cannot be recovered, so I replaced the question with a new one of the same type and skill using a clearly invented table of four fictional firms, keeping the choice structure and key B.
- **R&W M1 #12 (csv 3761)** (red, invented, high): The table of real Oklahoma tribal economic data is missing and cannot be recovered, so I replaced the passage with a new one of the same type and skill about a fictional county's tourism industry with an invented table, keeping the choices and key D.
- **R&W M2 #4 (csv 3780)** (yellow, corrected, high): The question is clear and key D is right; I only removed a stray colon after the stage direction "(Loses interest and returns to his writing.)" to match the other lines.
- **R&W M2 #10 (csv 3786)** (red, invented, high): The graph was missing and its data unrecoverable, so I rewrote the question around a self-contained table of generic invented prices (no longer attributed to the real USDA report) in which walnuts are lowest in 2018/19, keeping key C.
- **R&W M2 #11 (csv 3787)** (red, invented, high): The fish-count graph was missing and its data unrecoverable, so I rewrote the question with a self-contained table of generic invented counts (no longer attributed to named researchers) that makes key D the only match.
- **R&W M2 #12 (csv 3788)** (red, restored, invented, medium): The table image was missing, so I added it as a pipe table using the Angola figures quoted in choices A and B and 2015 figures for the other countries, and rewrote choice D, which cited 2010 populations, so every choice refers to data on the page.
- **R&W M2 #22 (csv 3798)** (yellow, no change, high): No change needed: the solvers were only moderately sure, but the passage is complete and the last sentence calls the sculpture an example, so For instance is clearly the only logical transition.
- **R&W M2 #27 (csv 3803)** (yellow, corrected, high): Removed the stray bank metadata "Section: Section 2, Module 1: Math, Regular" from the end of choice D.
