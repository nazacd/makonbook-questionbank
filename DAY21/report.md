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

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **Math M2 #5 (csv 1002)** (red, invented, high): The original (and screenshot) defined x as cups sold, which contradicts every choice; redefined x as hours after opening so key A is correct, and rewrote the explanation.
- **R&W M1 #1 (csv 1139)** (yellow, corrected, high): Italicized the novel title, hyphenated 19th-century, and added the missing answer line to the explanation; the question and key were already correct.
- **R&W M1 #3 (csv 1141)** (red, corrected, high): Changed the key from A to D (triggered), since the text says humans caused the decrease, added the missing final period, and set the explanation for key D.
- **R&W M1 #7 (csv 1145)** (yellow, corrected, high): Added the missing "by" in choice D and rewrote the explanation, which quoted the old choice text.
- **R&W M1 #11 (csv 1149)** (yellow, no change, medium): Fine as is: the solvers were only moderately sure, but the claim about an intimate understanding of the reader is matched only by A's "your soul and body are laid bare"; the key is right.
- **R&W M1 #12 (csv 1150)** (yellow, corrected, high): Choice B wrongly said the non-lullaby was sung in Scots; corrected it to the Seri language as in the passage and rewrote the explanation that quoted it.
- **R&W M1 #19 (csv 1157)** (red, corrected, invented, high): No choice gave the needed semicolon after "2016", so key C was corrected to "App, in 2016; a digital platform,"; the untrue achievements credited to Neil deGrasse Tyson were moved to a fictional communicator, "widely-acclaimed" was corrected, and the explanation rewritten.
- **R&W M1 #22 (csv 1160)** (yellow, no change, high): Fine as is: compiling and ranking the responses follows from the survey, and the other transitions signal restatement, contrast, or illustration, so B is the only fit.
- **R&W M1 #25 (csv 1163)** (yellow, corrected, invented, high): Corrected the false note that Eiffel designed both landmarks (he designed the statue's internal framework), adjusted choice A to match, recast C to stress a similarity so B is clearly the only answer, and rewrote the explanation.
- **R&W M1 #26 (csv 1164)** (yellow, no change, medium): Fine as is: the text matches the screenshot and A, combining egg-laying with the mix of features from several animals, best highlights the platypus's uniqueness among mammals.
- **R&W M2 #9 (csv 1174)** (yellow, invented, high): Replaced the four fabricated quotations attributed to Joyce with genuine lines from the public-domain 1914 text of "Araby" and tightened the claim to match; key stays A.
- **R&W M2 #11 (csv 1176)** (yellow, no change, high): Kept as is: the solver was only moderately sure, but the hypothesis chain is clear and only C contradicts the claim that iguana damage ultimately improves baobab health.
- **R&W M2 #12 (csv 1177)** (yellow, corrected, high): Italicized the scientific species names (formatting only); the question and key are correct.
- **R&W M2 #17 (csv 1182)** (yellow, corrected, invented, high): Moved "the judges" before the blank so the pronoun has a clear plural antecedent (the original's forward reference let "it" seem possible) and corrected the fact that the 1974 prize was shared by Johnson and Martinson.
- **R&W M2 #21 (csv 1186)** (yellow, invented, high): Replaced distractor C "reshapes" (also grammatical, making the question ambiguous) with "reshape," a subject-verb agreement error, so B is the only correct choice.
- **R&W M2 #22 (csv 1187)** (yellow, no change, high): No change needed: the blank already uses six underscores, the key A is right, and the current explanation correctly rules out D.
- **R&W M2 #26 (csv 1191)** (red, corrected, high): Set the key to A as the review found (the bank's key B only credits Morse) and rewrote the explanation to match.
- **R&W M2 #27 (csv 1192)** (red, corrected, invented, medium): Key B did not meet the goal and A and C both showed lasting appeal, so the key moves to C (as the bank's explanation already argued), A is revised to drop "still attracts millions of visitors annually" so only C fits, the title is italicized, and the explanation is rewritten.
