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
