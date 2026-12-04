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

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **Math M1 #2 (csv 2868)** (red, invented, redrawn, medium): The figure was missing, so I drew a new one with a 103° angle that makes a = 77 as same-side interior angles, and rewrote the explanation to match. **A person must:** The original figure is lost; check that the redrawn figure (103° and a° as same-side interior angles) is acceptable, or replace it with the bank's original if found.
- **Math M1 #3 (csv 2869)** (red, invented, redrawn, medium): The scatterplot was missing, so I drew a new one whose line of best fit gives 110 cm at age 3; the existing explanation still fits. **A person must:** The original scatterplot is lost; check that the redrawn plot (points chosen so the line of best fit passes through 110 cm at age 3) is acceptable, or replace it with the bank's original if found.
- **Math M1 #4 (csv 2870)** (red, invented, medium): The data table was missing, so I wrote a new pipe table with extension = 0.32 × mass so that a 70-gram object gives 22.4 cm, and rewrote the explanation. **A person must:** The original table is lost; check that the new data table (extension = 0.32 × mass) is acceptable, or replace it with the bank's original values if found.
- **Math M1 #13 (csv 2879)** (red, invented, redrawn, medium): The triangle figure was missing, so I drew a right triangle whose labels make tan y = 4/10, and rewrote the explanation for it. **A person must:** The original figure is lost; check that the redrawn triangle (right angle at R, QR = 4, RS = 10, QS = c, angle y at S) is acceptable, or replace it with the bank's original if found.
- **Math M1 #15 (csv 2881)** (red, invented, medium): The table was missing, so I wrote a new pipe table following p = 34c + 7, which matches key D, and rewrote the explanation. **A person must:** The original table is lost; check that the new data table (p = 34c + 7) is acceptable, or replace it with the bank's original values if found.
- **Math M2 #5 (csv 2893)** (red, invented, medium): The four answer-choice tables were blank and their images unreadable with no original screenshots, so I wrote four new x/y tables as pipe tables in which only B satisfies both inequalities in every row.
- **Math M2 #11 (csv 2899)** (red, invented, medium): The four frequency tables were blank and their images unreadable with no original screenshots, so I wrote four new tables with the same values and total frequency in which only A has the greatest mean.
- **R&W M1 #10 (csv 3597)** (yellow, corrected, high): Removed the stray characters "-E -Ad" from the start of the passage; nothing else needed changing.
- **R&W M1 #11 (csv 3598)** (red, invented, medium): The table the stem refers to was missing, so I added it as a pipe table, using the values the choices quote (Italy 57 fungi, Denmark 33 insects, Belgium 13 fungi and 11 insects) and making D's 12 and 4 the tree-species counts so D is false. **A person must:** If the bank's original table image can be recovered, check its numbers against the table written here; I rebuilt it from the values the choices quote and made up the rest.
- **R&W M1 #13 (csv 3600)** (red, invented, medium): The table the stem refers to was missing, so I added a pipe table of participants' ratings for dogs with dark versus light irises in which dark-iris dogs are rated more positively, matching key A. **A person must:** If the bank's original table image can be recovered, check it against the table written here; I wrote the table from the study's described design and the key.
- **R&W M1 #15 (csv 3602)** (yellow, corrected, high): Removed the stray characters "F A" from the end of choice D, a transcription slip.
- **R&W M1 #16 (csv 3603)** (yellow, corrected, high): Removed the stray "A" at the start of the passage, a transcription slip.
- **R&W M1 #20 (csv 3607)** (yellow, no change, high): No change needed: one solver disagreed, but the question is clear and key B is right, since the colon after the independent clause ending in "Earth" introduces the semicolon-separated list whose items each read "at X light-years away, the [planet]".
- **R&W M2 #6 (csv 3620)** (yellow, no change, high): No change needed: one solver disagreed, but the question is clear and key D is right, since Text 2 names insufficient sample sizes and Text 1 never gives the number of participants.
- **R&W M2 #8 (csv 3622)** (red, no change, low): Left unchanged because the missing graph cannot be drawn from the text: the passage only rules out B and C (50 is below the earlier lows of 80), and nothing decides between A and key D without the graph. **A person must:** Add the graph: the stem asks for data from a graph of edge density (meters per hectare) by land use capability class over time, but no graph image exists in our version or the bank's screenshots; add the original graph and confirm that Class VI reaches about 140 in 1986 (key D) and Class VIII does not reach 120.
- **R&W M2 #9 (csv 3623)** (red, no change, medium): No text change: the wording and key are sound, but the graph the stem relies on is missing and cannot be drawn from the text, so a person must supply it. **A person must:** Add the graph from the original question: a bar graph of the measured proportions and the two model predictions (density emphasized vs. preferences emphasized) for US 2, US 3, US 4, CI 2, CI 3 and CI 4. No original image was provided and its values are not stated, so it cannot be redrawn. When adding it, also check choice D against the original: "overestimated the proportion for US 2 and overestimated that for CI 2" may be a slip for "underestimated that for CI 2".
- **R&W M2 #10 (csv 3624)** (red, invented, medium): Added a pipe table (invented values) showing each study's location, method and maximum density so the question can be answered, and rewrote the explanation to use it. **A person must:** The original table was missing and no image was provided; the table here is invented to fit the key. If the bank's original table can be found, replace this one with it.
- **R&W M2 #11 (csv 3625)** (yellow, no change, high): No change needed: the solver was only moderately sure, but the question is clear and A is the only finding that shows green space is unreliable where pollution is heaviest.
- **R&W M2 #26 (csv 3640)** (yellow, no change, high): No change needed: the transcription matches apart from bullet formatting, which is already in the correct list format, and the key is right.
