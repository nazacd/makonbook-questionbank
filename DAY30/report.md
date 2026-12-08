# DAY30 AI review

Test ids DAY30: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 40 | 13 | 1 | 54 |
| Math | 42 | 1 | 1 | 44 |
| **Total** | **82** | **14** | **2** | **98** |

Verdicts: key_correct 96, broken 1, key_wrong 1. Adjudicated: 20.

## Red: a teacher decides before publishing

- **Math M1 #7 (csv 1115)**: broken. Broken: the original image prints j/4 = k + 13m, giving j = 4(k + 13m), which matches no choice; changing the 4 to 7 (and dropping the stray "The question is:") makes key B correct; the duplicate 'other' issue was merged into the typo issue.
- **R&W M2 #14 (csv 1538)**: key_wrong. Key D → B. Key changed from D to B: the premise that surroundings affect sparrow hormones predicts a captive-versus-wild difference, which only B states, while D describes within-group individual variation; both solvers and the checker agree.

## Yellow

- solver medium: 14
- solver disagrees with the key: 2
- transcription medium: 1
- content: typo: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 2, with the final key on 1; confidence high 93, medium 4, low 1.
- solve_b (sonnet): disagrees with the bank key on 4, with the final key on 3; confidence high 87, medium 11, low 0.
- Both disagree with the bank key: 2 (Math M1 #7 (csv 1115); R&W M2 #14 (csv 1538)).
- The two solvers disagree with each other: 2.

## Transcription

- Confidence: high 97, medium 1, low 0.
- Question and choice images: 104; kept as figures 4 (geometry 2, scatterplot 1, chart 1), the rest turned into text.
- Upscaled for the models: 81.

## Explanations

- Bank explanation: usable 72, minor_issue 18, wrong 6, mismatch 1, missing 1.
- Final: drafted 50, kept from the bank 48.

## Usage

| Step | Model | Agents | Tokens | Est. API cost |
|---|---|---:|---:|---:|
| transcribe | sonnet | 10 | 799,623 | $2.24 |
| solve_a | opus | 10 | 716,380 | $4.01 |
| solve_b | sonnet | 10 | 716,982 | $2.01 |
| explain | sonnet | 10 | 833,313 | $2.33 |
| adjudicate | opus | 4 | 329,374 | $1.84 |
| **Subagents** | | 44 | **3,395,672** | **$12.44** |

Per question ≈ 34,649 tokens, ≈ $0.127 at API list prices (90/10 input/output split assumed; the main session is not included).

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **Math M1 #7 (csv 1115)** (red, corrected, high): Changed the denominator from 4 to 7 so that the equation matches the choices (with 4, no choice was correct), removed the stray "The question is:" text, and rewrote the explanation.
- **Math M2 #16 (csv 1146)** (yellow, no change, high): No change needed: the transcription matches the original, and the key and explanation are correct.
- **R&W M1 #7 (csv 1468)** (yellow, corrected, high): Restored the ogonek in "Hoocąk" in choices A, B and D to match the passage, and rewrote the explanation, which misspelled paraparač.
- **R&W M1 #8 (csv 1475)** (yellow, no change, high): No change needed: the transcription matches the original image, and the key is correct.
- **R&W M1 #12 (csv 1481)** (yellow, corrected, high): Removed the stray line break in choice A and made the slash spacing consistent in choices A, B and D; the wording is unchanged.
- **R&W M1 #23 (csv 1492)** (yellow, corrected, high): Replaced the ungrammatical stem (an imperative ending in a question mark) with the standard SAT transition stem and wrote a fuller explanation.
- **R&W M1 #27 (csv 1496)** (yellow, no change, high): No change needed: the notes match the original screenshot, the key is right, and the explanation already states why B is best.
- **R&W M2 #2 (csv 1526)** (yellow, corrected, high): Question text and key are correct as is; only the thin explanation was rewritten to address each choice.
- **R&W M2 #4 (csv 1528)** (yellow, corrected, high): Question text and key are correct as is; the explanation was expanded to address each distractor.
- **R&W M2 #5 (csv 1529)** (yellow, no change, high): No change needed: the text is clear, the key D is correct, and the explanation already lays out the concession logic and each distractor.
- **R&W M2 #7 (csv 1531)** (yellow, no change, high): The passage, stem and choices match the original screenshot and key A is right; the explanation already states correctly that both authors would answer no, so nothing needs changing.
- **R&W M2 #14 (csv 1538)** (red, corrected, high): Changed the key from D to B, as the review found: only B gives the captive-versus-wild hormone difference that the premise about surroundings predicts; wrote a full explanation for the new key.
- **R&W M2 #15 (csv 1539)** (yellow, corrected, high): Replaced the semicolon after "grandmother" with a comma, since an introductory participial phrase cannot be followed by a semicolon; this makes choice A fully correct.
- **R&W M2 #20 (csv 1544)** (yellow, corrected, high): The question and key are right; the one-line bank explanation did not explain why A, B and C create a comma splice, so it was rewritten.
- **R&W M2 #22 (csv 1546)** (yellow, corrected, high): The question and key are right; the bank explanation misdescribed the passage, so it was rewritten to explain the concession and each wrong choice.
- **R&W M2 #25 (csv 1549)** (yellow, no change, high): No change needed: the text is complete and the plurality rule makes a sub-50% win a direct consequence, so the key C is right.
