# DAY48 AI review

Test ids DAY48: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 39 | 9 | 6 | 54 |
| Math | 38 | 4 | 2 | 44 |
| **Total** | **77** | **13** | **8** | **98** |

Verdicts: key_correct 90, key_wrong 4, broken 4. Adjudicated: 26.

## Red: a teacher decides before publishing

- **Math M1 #9 (csv 2107)**: key_wrong. Key D → C. Key D is wrong: its parabola opens downward while the graph's opens upward through (4, 7); only C (y = 7/16 x^2, y = 7/4 x) fits, as both solvers found.
- **Math M2 #20 (csv 2139)**: broken. Broken: with BD = 1/4 BC, similar triangles BED and CFD give CF = 24, which is not a choice; the keyed 32 would require BD = 1/4 of DC (i.e. BD = 1/5 BC), so a teacher must decide whether to change the stem or a choice.
- **R&W M1 #4 (csv 2643)**: key_wrong. Key D → B. Key D "insurmountable" contradicts the sentence's contrast with "has become nearly impossible"; only B "feasible" works, and even the bank explanation calls the past task "feasible."
- **R&W M1 #25 (csv 2684)**: broken. Broken: the keyed choice B names "Euramerica", which is absent from the notes, so as printed no choice uses the notes' information to show the order in which the supercontinents formed; changing it to Pangaea makes B the clear answer.
- **R&W M2 #7 (csv 2752)**: broken. The transcription matches the bank, but the bank's own passage and all four choices are garbled beyond reliable reading; B is the likely intended key (both solvers, low confidence) yet the question needs its text restored, so it is broken; the three issues_so_far were merged into two (duplicates dropped).
- **R&W M2 #14 (csv 2759)**: broken. As printed, the stray ".”" after the blank and the capitalized "In 2011" make D look right and the key A wrong, so the passage is defective; restoring "______ in 2011" (lowercase, no stray punctuation) makes the semicolon in A the only correct choice.
- **R&W M2 #21 (csv 2766)**: key_wrong. Key B → D. The key B is wrong: the second sentence confirms the first ("did just that"), so "Indeed" (D) is the only logical transition, as both solvers found with high confidence.
- **R&W M2 #27 (csv 2825)**: key_wrong. Key C → A. Key C is wrong because it says the formula overrepresents more populated districts, contradicting the notes; A is the only choice that accurately uses the notes to refute the claim, and the duplicate Choice D typo issues were merged into one.

## Yellow

- solver medium: 9
- transcription medium: 4
- content: typo: 4
- content: choice_formatting: 1
- content: grammar: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 6, with the final key on 2; confidence high 93, medium 4, low 1.
- solve_b (sonnet): disagrees with the bank key on 7, with the final key on 3; confidence high 88, medium 9, low 1.
- Both disagree with the bank key: 6 (Math M1 #9 (csv 2107); Math M2 #20 (csv 2139); R&W M1 #4 (csv 2643); R&W M2 #14 (csv 2759); R&W M2 #21 (csv 2766); R&W M2 #27 (csv 2825)).
- The two solvers disagree with each other: 1.

## Transcription

- Confidence: high 93, medium 5, low 0.
- Question and choice images: 72; kept as figures 6 (graph 4, geometry 2), the rest turned into text.
- Upscaled for the models: 71.

## Explanations

- Bank explanation: usable 65, minor_issue 17, wrong 7, mismatch 0, missing 9.
- Final: drafted 52, kept from the bank 46.

## Usage

| Step | Model | Agents | Tokens | Est. API cost |
|---|---|---:|---:|---:|
| transcribe | sonnet | 10 | 790,103 | $2.21 |
| adjudicate | opus | 5 | 422,910 | $2.37 |
| **Subagents** | | 15 | **1,213,013** | **$4.58** |

Per question ≈ 12,377 tokens, ≈ $0.047 at API list prices (90/10 input/output split assumed; the main session is not included).
