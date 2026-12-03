# DAY49 AI review

Test ids DAY49: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 43 | 7 | 4 | 54 |
| Math | 38 | 2 | 4 | 44 |
| **Total** | **81** | **9** | **8** | **98** |

Verdicts: key_correct 90, key_wrong 6, broken 2. Adjudicated: 24.

## Red: a teacher decides before publishing

- **Math M1 #16 (csv 2651)**: broken. The bank's own text is truncated before the condition on x, so different readings give A (undefined) or B (equal to 10); the question is broken as printed (the two duplicate missing_info issues were merged into one).
- **Math M2 #8 (csv 2085)**: broken. The data's least-squares fit is about y = 89 - 10x, yet all four choices have slope -1 or -0.1, so no choice models the data; D was most likely meant to read y = 90 - 10x.
- **Math M2 #11 (csv 2088)**: key_wrong. Key 24 → 30. The 16th of 31 values lies in the 25 to 34 interval, so 24 is impossible; the key becomes 30 with accepted answers 25 through 34.
- **Math M2 #14 (csv 2091)**: key_wrong. Key D → C. The expression, I and II all simplify to x^(11/3) y^(2/3)/5, so the key is C, not D; the bank explanation misapplies exponent rules.
- **R&W M1 #27 (csv 2720)**: key_wrong. Key A → C. Key A is wrong because it cites docked programs' advantages rather than a disadvantage; C is the only choice naming a drawback of each type (resource cost vs. disorganization), as both solvers found.
- **R&W M2 #9 (csv 2729)**: key_wrong. Key B → D. Key B misstates the July male wing size (table: 2.02 mm, not 2.31 mm), while D (female 2.27 mm in cooler May vs 2.31 mm in June) is the only choice that accurately supports the claim, so the key should be D.
- **R&W M2 #16 (csv 2736)**: key_wrong. Key D → C. Key D is wrong: a single unbalanced comma before the essential title “The Freeloaders” is an error under any reading, and both solvers correctly chose C.
- **R&W M2 #27 (csv 2748)**: key_wrong. Key C → D. Key C is wrong because it claims more populated districts are overrepresented, contradicting the notes; D is the only choice that accurately refutes the claim (the duplicate typo issue for choice A was merged into one).

## Yellow

- solver medium: 7
- solver disagrees with the key: 3
- content: missing_info: 1
- content: grammar: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 7, with the final key on 2; confidence high 92, medium 4, low 2.
- solve_b (sonnet): disagrees with the bank key on 10, with the final key on 5; confidence high 93, medium 4, low 1.
- Both disagree with the bank key: 7 (Math M1 #16 (csv 2651); Math M2 #8 (csv 2085); Math M2 #14 (csv 2091); R&W M1 #27 (csv 2720); R&W M2 #9 (csv 2729); R&W M2 #16 (csv 2736); R&W M2 #27 (csv 2748)).
- The two solvers disagree with each other: 3.

## Transcription

- Confidence: high 96, medium 2, low 0.
- Question and choice images: 115; kept as figures 5 (graph 3, geometry 1, scatterplot 1), the rest turned into text.
- Upscaled for the models: 115.

## Explanations

- Bank explanation: usable 65, minor_issue 8, wrong 15, mismatch 0, missing 10.
- Final: drafted 57, kept from the bank 41.

## Usage

| Step | Model | Agents | Tokens | Est. API cost |
|---|---|---:|---:|---:|
| transcribe | sonnet | 10 | 812,244 | $2.27 |
| adjudicate | opus | 4 | 353,239 | $1.98 |
| **Subagents** | | 14 | **1,165,483** | **$4.25** |

Per question ≈ 11,892 tokens, ≈ $0.043 at API list prices (90/10 input/output split assumed; the main session is not included).
