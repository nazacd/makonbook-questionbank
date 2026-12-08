# DAY56 AI review

Test ids DAY 56: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 47 | 4 | 3 | 54 |
| Math | 36 | 1 | 7 | 44 |
| **Total** | **83** | **5** | **10** | **98** |

Verdicts: key_correct 89, broken 6, unsolvable 3. Adjudicated: 15.

## Red: a teacher decides before publishing

- **Math M1 #9 (csv 3051)**: broken. Broken: all four answer choices are tables whose images cannot be read and whose text is empty, so key C cannot be checked; the duplicate per-choice and reviewer issues are merged.
- **Math M1 #16 (csv 3058)**: broken. Broken: the slope must be read from the scatterplot, which is missing; both solvers only guessed B, so key B is plausible but unverifiable until the image is restored.
- **Math M1 #20 (csv 3062)**: broken. Broken: the hypotenuse is 349, so sin X is 180/349 (B) if X corresponds to R and 299/349 (key A) if it corresponds to the other acute angle; the solvers assumed the former, but only the missing figure decides it, so the key cannot be proven wrong.
- **Math M2 #4 (csv 3068)**: broken. Broken: the fees come from the missing table, and several choices (A, C) fit the described fee structure, so key A cannot be checked.
- **Math M2 #7 (csv 3071)**: broken. Broken: the slope must be computed from the missing table, so key C (21/4) cannot be checked.
- **Math M2 #19 (csv 3083)**: unsolvable. Unsolvable as shown: the neuron table is an unreadable SVG, so 61/65 cannot be checked; the key stands pending a teacher checking the figure (the two later sonnet missing_image entries duplicate the script's one and were merged into it).
- **Math M2 #22 (csv 3086)**: key_correct. Key 195/2 confirmed under the figure's evident setup (AC a diameter): AD+CD=197 and AD·CD=390 give the clean roots 2 and 195 (discriminant 193²), and AB<BC puts AD=2, so r=195/2; added 97.5 as an accepted form and merged the duplicate missing_image entries into one.
- **R&W M1 #11 (csv 3814)**: unsolvable. Unsolvable as shown: only B can be eliminated from the text (hours declined), and choosing among A, C and D needs the unreadable table, so key D stands pending a teacher checking the figure; duplicate missing_image entries merged.
- **R&W M1 #12 (csv 3815)**: unsolvable. Unsolvable as shown: every choice depends on the unreadable three-industry table, so key B stands pending a teacher checking the figure; duplicate missing_image entries merged.
- **R&W M2 #9 (csv 3839)**: broken. Broken: the question depends on a graph whose image file cannot be read and is missing from the question, so no choice can be checked against the data; the three duplicate missing_image issues were merged into one.

## Yellow

- solver medium: 3
- content: missing_image: 1
- transcription medium: 1
- solver disagrees with the key: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 9, with the final key on 9; confidence high 88, medium 1, low 9.
- solve_b (sonnet): disagrees with the bank key on 9, with the final key on 9; confidence high 85, medium 4, low 9.
- Both disagree with the bank key: 8 (Math M1 #9 (csv 3051); Math M1 #20 (csv 3062); Math M2 #4 (csv 3068); Math M2 #7 (csv 3071); Math M2 #19 (csv 3083); R&W M1 #11 (csv 3814); R&W M1 #12 (csv 3815); R&W M2 #9 (csv 3839)).
- The two solvers disagree with each other: 3.

## Transcription

- Confidence: high 87, medium 1, low 10.
- Question and choice images: 14; kept as figures 0 (none), the rest turned into text.
- Upscaled for the models: 0.

## Explanations

- Bank explanation: usable 0, minor_issue 0, wrong 0, mismatch 0, missing 98.
- Final: drafted 98, kept from the bank 0.

## Usage

Not logged.

## Notes from the session

Math/English SVG question images unreadable by tooling; ~14 questions missing figures/tables (see report); they get replaced in fix step.

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **Math M1 #2 (csv 3044)** (yellow, corrected, high): Changed "The triangle shown" to "A triangle" because the figure is missing and not needed; the text gives all side lengths.
- **Math M1 #9 (csv 3051)** (red, invented, high): The four choice tables were unreadable and empty, so I wrote four x/y tables (x = 0 to 3) with C correct and distractors from sign-error versions of the equation.
- **Math M1 #16 (csv 3058)** (red, invented, redrawn, high): The original scatterplot was unreadable and its data could not be recovered, so I replaced the study with a generic lake data set, drew the scatterplot, and kept the choices and key B.
- **Math M1 #20 (csv 3062)** (red, invented, high): The figure that showed which angle of RST matches angle X was unreadable, so I replaced the parallel-sides setup with a stated similarity and vertex correspondence (X to T) that makes key A the only answer.
- **Math M2 #4 (csv 3068)** (red, restored, high): Restored the unreadable table as a pipe table with the values the key fixes (2 hours: $65, 4 hours: $125) and wrote a full explanation.
- **Math M2 #7 (csv 3071)** (red, invented, high): The table image was unreadable and no original screenshot was available, so I wrote a new table (as a pipe table) whose slope is 21/4, keeping the stem, choices and key.
- **Math M2 #19 (csv 3083)** (red, invented, high): The neuron table image was unreadable and no original screenshot was available, so I wrote a new generic table (as a pipe table) that gives the key 61/65, and added the decimal forms to accepted.
- **Math M2 #22 (csv 3086)** (red, restored, high): The figure was unreadable, so I removed the reference to it and stated in the stem that AC is a diameter (the setup the key requires), making the question self-contained; the explanation no longer mentions a missing figure.
- **R&W M1 #11 (csv 3814)** (red, invented, high): The table image was unreadable and the real country data could not be checked, so I rewrote the question with the same skill and structure around a generic invented table (four plants of a company) where only D is supported.
- **R&W M1 #12 (csv 3815)** (red, invented, high): The three-industry table image was unreadable and the real Oklahoma data could not be checked, so I rewrote the question with the same skill, choices and key around a generic invented region and table.
- **R&W M1 #13 (csv 3816)** (yellow, no change, high): No change needed: the solver was only moderately sure, but the text is complete and only D shows a feature that could come from several similar substrates.
- **R&W M2 #8 (csv 3838)** (yellow, no change, high): No change needed: the question is complete and clear and key D is right.
- **R&W M2 #9 (csv 3839)** (red, invented, redrawn, high): The original graph is missing and its data cannot be recovered, so the question was replaced with a new quantitative command-of-evidence question about generic invented survey data, with a self-drawn grouped bar graph.
- **R&W M2 #13 (csv 3843)** (yellow, no change, high): No change needed: one solver chose C, but C overreaches (the text gives a tradition of reimagining myths generally, not of focusing on female characters) and key A is right.
- **R&W M2 #21 (csv 3851)** (yellow, no change, high): No change needed: the question is complete and key A is right.
