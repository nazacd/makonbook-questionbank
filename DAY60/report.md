# DAY60 AI review

Test ids DAY 60: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 46 | 4 | 4 | 54 |
| Math | 35 | 0 | 9 | 44 |
| **Total** | **81** | **4** | **13** | **98** |

Verdicts: key_correct 85, broken 8, key_wrong 2, unsolvable 2, ambiguous 1. Adjudicated: 17.

## Red: a teacher decides before publishing

- **Math M1 #2 (csv 2780)**: broken. Broken: the stem depends on the figure of lines r, s and t, whose image file cannot be opened, so the angle measures needed to check key A are not available. Dropped the third missing_image issue as a duplicate of the second.
- **Math M1 #3 (csv 2781)**: broken. Broken: the scatterplot and line of best fit are in an image that cannot be opened, so the predicted length (key 100) cannot be read or verified. Dropped the third missing_image issue as a duplicate of the second.
- **Math M1 #4 (csv 2782)**: broken. Broken: the table of masses and spring extensions is in an image that cannot be opened, so the rate and the key D value of 17.5 cannot be verified. Dropped the third missing_image issue as a duplicate of the second.
- **Math M1 #13 (csv 2791)**: broken. Broken: the figure of triangle QRS with angle y and its side lengths is in an image that cannot be opened, so tan y (key B) cannot be determined. Dropped the third missing_image issue as a duplicate of the second.
- **Math M1 #15 (csv 2793)**: broken. Broken: the table of c and p values is in an image that cannot be opened, and without it p = 48c + 6 (D) cannot be distinguished from p = 48c - 6 (B). Dropped the third missing_image issue as a duplicate of the second.
- **Math M1 #22 (csv 2800)**: key_wrong. Key -16 → 2. Key wrong: the y-intercept gives b = -22 and the point (2, 26) gives a = 24, so a + b = 2, not -16; the drafted explanation already states 2.
- **Math M2 #4 (csv 2804)**: broken. Broken: all four answer choices are tables whose SVG images cannot be read and the choice text is blank, so key A cannot be checked; duplicate sonnet missing_image issues were merged into the script and missing_choice entries.
- **Math M2 #7 (csv 2807)**: key_wrong. Key 15 → 15000. Key wrong: 300 years is 4 doublings, so the 1657 population is 240,000/16 = 15000; the bank key "15"/"000" is 15,000 split at the comma.
- **Math M2 #11 (csv 2811)**: broken. Broken: the four frequency-table choices are unreadable SVGs with blank choice text, so key C cannot be checked; duplicate sonnet missing_image issues were merged.
- **R&W M1 #11 (csv 3490)**: broken. Broken: the table the stem relies on is an unreadable SVG, so the years cannot be checked; D is the only choice giving two pre-2000 examples and is very likely right once the image is restored, and the two sonnet issues duplicate the script's.
- **R&W M2 #6 (csv 3512)**: ambiguous. Ambiguous: Text 1 states neither sample size nor control group, so C and D both target an unaddressed Text 2 flaw, and D's 'successful entrepreneurs' comparison is not a true control, so both solvers chose C; a teacher should decide or reword D.
- **R&W M2 #8 (csv 3514)**: unsolvable. Unsolvable as provided: the graph SVG could not be read, and choosing between A (140, Class VII) and B (160, Class I-IV) for the 1986 high requires it; the duplicate sonnet missing_image issue was dropped.
- **R&W M2 #9 (csv 3515)**: unsolvable. Unsolvable as provided: the table SVG could not be read, and B and C are mirror images that can only be separated by knowing which study used which method and reported the lower maximum density; the duplicate sonnet missing_image issue was dropped.

## Yellow

- solver medium: 4
- content: typo: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 12, with the final key on 10; confidence high 85, medium 4, low 9.
- solve_b (sonnet): disagrees with the bank key on 11, with the final key on 9; confidence high 85, medium 3, low 10.
- Both disagree with the bank key: 11 (Math M1 #2 (csv 2780); Math M1 #3 (csv 2781); Math M1 #4 (csv 2782); Math M1 #13 (csv 2791); Math M1 #15 (csv 2793); Math M1 #22 (csv 2800); Math M2 #4 (csv 2804); Math M2 #7 (csv 2807); Math M2 #11 (csv 2811); R&W M2 #6 (csv 3512); R&W M2 #9 (csv 3515)).
- The two solvers disagree with each other: 3.

## Transcription

- Confidence: high 88, medium 0, low 10.
- Question and choice images: 16; kept as figures 0 (none), the rest turned into text.
- Upscaled for the models: 0.

## Explanations

- Bank explanation: usable 0, minor_issue 0, wrong 0, mismatch 0, missing 98.
- Final: drafted 98, kept from the bank 0.

## Usage

Not logged.

## Notes from the session

SVG question images unreadable by tooling; affected questions replaced in fix step.
