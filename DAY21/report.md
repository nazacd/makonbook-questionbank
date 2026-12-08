# DAY21 AI review

Test ids DAY21: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 37 | 13 | 4 | 54 |
| Math | 43 | 0 | 1 | 44 |
| **Total** | **80** | **13** | **5** | **98** |

Verdicts: key_correct 93, broken 2, key_wrong 2, ambiguous 1. Adjudicated: 25.

## Red: a teacher decides before publishing

- **Math M2 #5 (csv 1002)**: broken. Broken: the stem defines x as cups sold, which makes a slope of -3 meaningless and contradicts every choice, while intended key A speaks of cups per hour; redefining x as hours makes A correct.
- **R&W M1 #3 (csv 1141)**: key_wrong. Key A → D. Key wrong: with "followed" the arrival of humans would come after the decrease, contradicting the text's claim that humans caused the extinctions, so the answer is D (triggered); duplicate missing-period issue merged into one.
- **R&W M1 #19 (csv 1157)**: broken. Broken: the semicolon-separated list needs "App, in 2016; a digital platform," and no choice gives it (key C most likely lost its semicolon); the earlier 2016/2018 ambiguity issue is dropped as false since 2016 dates the app and 2018 the Cosmos Network.
- **R&W M2 #26 (csv 1191)**: key_wrong. Key B → A. Key B is wrong because it only credits Morse and never addresses the telegraph's importance or its evolution; A, which links the telegraph to the telephone, radio, and internet, is correct, as both solvers and the bank's own explanation agree.
- **R&W M2 #27 (csv 1192)**: ambiguous. Key B fails the goal because it mentions only the smile and the sitter and nothing about enduring appeal, but A and C both convey lasting appeal (solvers split A/C at medium confidence), so a teacher must choose the key.

## Yellow

- solver medium: 16
- content: typo: 1
- content: other: 1
- solver disagrees with the key: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 4, with the final key on 2; confidence high 87, medium 10, low 1.
- solve_b (sonnet): disagrees with the bank key on 5, with the final key on 3; confidence high 86, medium 11, low 1.
- Both disagree with the bank key: 4 (R&W M1 #3 (csv 1141); R&W M1 #19 (csv 1157); R&W M2 #26 (csv 1191); R&W M2 #27 (csv 1192)).
- The two solvers disagree with each other: 3.

## Transcription

- Confidence: high 98, medium 0, low 0.
- Question and choice images: 81; kept as figures 5 (graph 2, geometry 1, chart 1, map 1), the rest turned into text.
- Upscaled for the models: 53.

## Explanations

- Bank explanation: usable 65, minor_issue 20, wrong 13, mismatch 0, missing 0.
- Final: drafted 54, kept from the bank 44.

## Usage

Not logged.

## Notes from the session

english-m1-a transcription was blocked by content filtering in an earlier session; it succeeded on re-run.
