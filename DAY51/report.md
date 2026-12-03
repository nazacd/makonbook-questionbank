# DAY51 AI review

Test ids DAY51: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 32 | 19 | 3 | 54 |
| Math | 40 | 2 | 2 | 44 |
| **Total** | **72** | **21** | **5** | **98** |

Verdicts: key_correct 93, key_wrong 2, broken 2, ambiguous 1. Adjudicated: 27.

## Red: a teacher decides before publishing

- **Math M1 #6 (csv 2659)**: key_wrong. Key C → A. Key C (68) leaves remainder 8 on division by 12, so it fails; 53 (A) satisfies both conditions and is the smallest such integer, so the key should be A.
- **Math M2 #10 (csv 2660)**: broken. As printed the equation is linear with one solution, so a and b do not exist; with the intended x + 36/x = 15 the roots are 12 and 3 and key B (153) works, so the stem needs the fix (dropped the duplicate 'ambiguous' issue).
- **R&W M1 #19 (csv 2903)**: broken. Broken: no punctuation belongs between the subject "Her portrait of novelist Zadie Smith" and its verb, but the correct "Smith" appears as both A and C; replacing A with a wrong option such as "Smith;" makes key C unique.
- **R&W M2 #9 (csv 2920)**: ambiguous. Ambiguous: the solvers split at medium confidence; B is directly supported by the narrator's aside that the story is worth telling for its own sake but credits Hans for its being his, while key C rests on an unstated link between the story's age and its importance, so a teacher should decide between B and C.
- **R&W M2 #21 (csv 2932)**: key_wrong. Key D → B. Key changed from D to B: the sentence's main verb is "analyzed", so the blank must be the nonfinite participle "hoping"; any finite choice creates two main verbs without a conjunction, as both solvers found with high confidence.

## Yellow

- transcription medium: 13
- solver medium: 7
- solver disagrees with the key: 3

## Solvers

- solve_a (opus): disagrees with the bank key on 5, with the final key on 3; confidence high 94, medium 2, low 2.
- solve_b (sonnet): disagrees with the bank key on 7, with the final key on 5; confidence high 90, medium 7, low 1.
- Both disagree with the bank key: 4 (Math M1 #6 (csv 2659); Math M2 #10 (csv 2660); R&W M1 #19 (csv 2903); R&W M2 #21 (csv 2932)).
- The two solvers disagree with each other: 4.

## Transcription

- Confidence: high 85, medium 13, low 0.
- Question and choice images: 88; kept as figures 8 (geometry 4, graph 2, scatterplot 1, chart 1), the rest turned into text.
- Upscaled for the models: 88.

## Explanations

- Bank explanation: usable 60, minor_issue 19, wrong 9, mismatch 4, missing 6.
- Final: drafted 48, kept from the bank 50.

## Usage

| Step | Model | Agents | Tokens | Est. API cost |
|---|---|---:|---:|---:|
| transcribe | sonnet | 10 | 809,010 | $2.27 |
| adjudicate | opus | 5 | 423,763 | $2.37 |
| **Subagents** | | 15 | **1,232,773** | **$4.64** |

Per question ≈ 12,579 tokens, ≈ $0.047 at API list prices (90/10 input/output split assumed; the main session is not included).
