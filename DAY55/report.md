# DAY55 AI review

Test ids DAY 55: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 42 | 7 | 5 | 54 |
| Math | 37 | 0 | 7 | 44 |
| **Total** | **79** | **7** | **12** | **98** |

Verdicts: key_correct 87, broken 11. Adjudicated: 19.

## Red: a teacher decides before publishing

- **Math M1 #2 (csv 2868)**: broken. Broken: the figure giving the angle measures is unreadable and no original image exists, so key B cannot be checked; the duplicate sonnet missing_image issue was merged.
- **Math M1 #3 (csv 2869)**: broken. Broken: the scatterplot and line of best fit are unreadable and no original image exists, so key 110 cannot be checked; the duplicate sonnet missing_image issue was merged.
- **Math M1 #4 (csv 2870)**: broken. Broken: the mass/extension data table is unreadable and no original image exists, so key D cannot be checked; the duplicate sonnet missing_image issue was merged.
- **Math M1 #13 (csv 2879)**: broken. Broken: the triangle QRS figure is unreadable and no original image exists, so which side is opposite angle y (key C) cannot be checked; the duplicate sonnet missing_image issue was merged.
- **Math M1 #15 (csv 2881)**: broken. Broken: the c/p table is unreadable and no original image exists, so the intercept and key D cannot be checked; the duplicate sonnet missing_image issue was merged.
- **Math M2 #5 (csv 2893)**: broken. Broken: all four answer-choice tables are blank and their images unreadable, so key B cannot be checked; the four per-choice sonnet missing_choice issues were merged into one.
- **Math M2 #11 (csv 2899)**: broken. Broken: all four answer choices are frequency tables whose images cannot be opened and whose text is blank, so the key A cannot be checked; the duplicate per-choice issues were merged into one missing_image and one missing_choice issue.
- **R&W M1 #11 (csv 3598)**: broken. Broken: the table is missing, and A (Belgium 13 fungus species) and D (Belgium 4) contradict each other, so the data are needed to rule out D; C is the likely answer once the table is restored, and the three duplicate missing-image issues were merged.
- **R&W M1 #13 (csv 3600)**: broken. Broken: the required table is missing, so the choices cannot be checked against data; key A fits the passage's logic and is likely right once the table is restored, and the three duplicate missing-image issues were merged.
- **R&W M2 #8 (csv 3622)**: broken. Broken: the graph is missing, so the text only rules out B and C (50 is below the lows of 80) and nothing decides between A (120, Class VIII) and key D (140, Class VI); the three duplicate missing_image issues are merged into one.
- **R&W M2 #9 (csv 3623)**: key_correct. Key C stands on the logic alone: it is the only choice that says the preference-based predictions were farther from the measured values than the density-based ones, which is what the conclusion needs, while A contradicts it and B and D make no closer-fit comparison; the graph is still missing (three duplicate issues merged into one).
- **R&W M2 #10 (csv 3624)**: broken. Broken: without the table, nothing shows which study used which method or reported the lower maximum, so A (helicopter surveying underestimates) and key B (regular camera trapping underestimates) cannot be told apart; the three duplicate missing_image issues are merged into one.

## Yellow

- transcription medium: 4
- solver disagrees with the key: 2
- solver medium: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 9, with the final key on 9; confidence high 86, medium 3, low 9.
- solve_b (sonnet): disagrees with the bank key on 10, with the final key on 10; confidence high 87, medium 3, low 8.
- Both disagree with the bank key: 8 (Math M1 #2 (csv 2868); Math M1 #3 (csv 2869); Math M1 #4 (csv 2870); Math M1 #13 (csv 2879); Math M1 #15 (csv 2881); Math M2 #5 (csv 2893); Math M2 #11 (csv 2899); R&W M2 #8 (csv 3622)).
- The two solvers disagree with each other: 4.

## Transcription

- Confidence: high 82, medium 4, low 12.
- Question and choice images: 18; kept as figures 0 (none), the rest turned into text.
- Upscaled for the models: 0.

## Explanations

- Bank explanation: usable 0, minor_issue 0, wrong 0, mismatch 0, missing 98.
- Final: drafted 98, kept from the bank 0.

## Usage

| Step | Model | Agents | Tokens | Est. API cost |
|---|---|---:|---:|---:|
| transcribe | sonnet | 10 | 890,193 | $2.49 |
| solve_a | opus | 10 | 728,355 | $4.08 |
| solve_b | sonnet | 10 | 725,810 | $2.03 |
| explain | sonnet | 10 | 853,636 | $2.39 |
| adjudicate | opus | 4 | 322,443 | $1.81 |
| **Subagents** | | 44 | **3,520,437** | **$12.80** |

Per question ≈ 35,922 tokens, ≈ $0.131 at API list prices (90/10 input/output split assumed; the main session is not included).
