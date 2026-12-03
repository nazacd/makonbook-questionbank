# DAY46 AI review

Test ids DAY46: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 39 | 9 | 6 | 54 |
| Math | 41 | 2 | 1 | 44 |
| **Total** | **80** | **11** | **7** | **98** |

Verdicts: key_correct 91, broken 4, key_wrong 2, ambiguous 1. Adjudicated: 23.

## Red: a teacher decides before publishing

- **Math M2 #13 (csv 2233)**: broken. The figure clearly shows line k through (-2, 2) and (2, -3) (slope -5/4), so the perpendicular line through (19, 23) has y-intercept 39/5, which is not among the choices; the figure and choices do not belong together, so the item is broken.
- **R&W M1 #3 (csv 2540)**: key_wrong. Key C → A. The ethicists assume character means behavior without exception, and the lay view expects frequent, not unfailing, helpfulness, so A is the only logical completion and the bank key C (an attitude word unsupported by the text) is wrong.
- **R&W M1 #24 (csv 2560)**: broken. Broken: the bank stem (a goal about Kenorland) belongs to another question and matches none of the Morning Haiku notes; with the goal restored to contrasting the poems' lengths, as the bank explanation implies, key B would be correct.
- **R&W M2 #8 (csv 2580)**: key_wrong. Key C → D. Key wrong: C's timing evidence is equally consistent with alarm calls to conspecifics, while D (solitary caterpillars making sounds when tested alone) directly undercuts the communication claim, so the key should be D.
- **R&W M2 #10 (csv 2582)**: broken. Broken: the passage is cut off in the bank's own image before the example to be completed, and the graph shows only model-participant correlations (P4: about 0.25 abstract vs 0.36 cubist), not P4's ratings, so no choice can be verified; the two duplicate missing_info issues were merged into one.
- **R&W M2 #24 (csv 2596)**: ambiguous. Ambiguous: the second sentence is an example consistent with the first, so the keyed "However" is doubtful (the bank explanation justifies it only by the contrast inside the sentence), but the solvers split between C and D and no single choice can be proven correct.
- **R&W M2 #25 (csv 2597)**: broken. Broken as printed: the semicolon after "feldspar" makes the keyed C ungrammatical and both A and B grammatical; changing it to a comma (likely the original) makes C the only correct answer.

## Yellow

- solver medium: 9
- solver disagrees with the key: 3
- transcription medium: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 7, with the final key on 5; confidence high 91, medium 4, low 3.
- solve_b (sonnet): disagrees with the bank key on 9, with the final key on 8; confidence high 86, medium 10, low 2.
- Both disagree with the bank key: 6 (Math M2 #13 (csv 2233); R&W M1 #3 (csv 2540); R&W M1 #24 (csv 2560); R&W M2 #8 (csv 2580); R&W M2 #24 (csv 2596); R&W M2 #25 (csv 2597)).
- The two solvers disagree with each other: 7.

## Transcription

- Confidence: high 96, medium 1, low 1.
- Question and choice images: 126; kept as figures 5 (graph 3, geometry 1, chart 1), the rest turned into text.
- Upscaled for the models: 126.

## Explanations

- Bank explanation: usable 76, minor_issue 6, wrong 8, mismatch 1, missing 7.
- Final: drafted 52, kept from the bank 46.

## Usage

| Step | Model | Agents | Tokens | Est. API cost |
|---|---|---:|---:|---:|
| transcribe | sonnet | 10 | 819,324 | $2.29 |
| solve_a | opus | 10 | 736,980 | $4.13 |
| solve_b | sonnet | 10 | 735,225 | $2.06 |
| explain | sonnet | 10 | 873,273 | $2.45 |
| adjudicate | opus | 3 | 251,600 | $1.41 |
| **Subagents** | | 43 | **3,416,402** | **$12.33** |

Per question ≈ 34,861 tokens, ≈ $0.126 at API list prices (90/10 input/output split assumed; the main session is not included).
