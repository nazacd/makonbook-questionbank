# DAY29 AI review

Test ids DAY29: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 36 | 10 | 8 | 54 |
| Math | 43 | 1 | 0 | 44 |
| **Total** | **79** | **11** | **8** | **98** |

Verdicts: key_correct 90, key_wrong 5, broken 3. Adjudicated: 21.

## Red: a teacher decides before publishing

- **R&W M1 #12 (csv 2284)**: key_wrong. Key D → B. The hypothesis compares wide-headed with narrow-headed fish, and D has no comparison group while B shows exactly the predicted difference, so the key should be B; the two missing-article issues are merged into one.
- **R&W M1 #14 (csv 1563)**: key_wrong. Key B → D. The passage says the 200 series (dishwashers) has less nickel and more manganese than the 300 series (aerospace), so B contradicts the text and D follows directly; the key should be D.
- **R&W M1 #18 (csv 1567)**: broken. B is the correct restrictive, comma-free form, but choices C and D are identical in both the bank and our copy, so the question is defective; I merged the three duplicate reports into one and proposed no fix because the original wording of C or D cannot be recovered with confidence.
- **R&W M2 #6 (csv 1582)**: broken. Broken as printed because the underline is missing in both the bank and the transcription; key B fits if "more than 7,000 in all" is underlined (the bank explanation also points to the attendance count), so the fix adds that underline.
- **R&W M2 #15 (csv 1646)**: broken. Broken: the keyed choice B says "negatively correlated", which contradicts the passage (more vertebrate hosts went with more decline). The bank's own explanation describes a positive relationship, so the choice was likely corrupted from "positively". C overreaches, so it is no clean replacement.
- **R&W M2 #16 (csv 1647)**: key_wrong. Key B → A. Key wrong: B attaches the opening phrase "Knowing that..." to "the researchers' theory", a dangling modifier. A is the only choice whose subject is "the researchers".
- **R&W M2 #24 (csv 1657)**: key_wrong. Key A → C. Key changed from A to C: A never mentions the sculpture or its dimensions, while C alone gives its size (roughly 2 feet wide and 9 feet tall); the duplicate cosmetic issue about choice D was merged into one.
- **R&W M2 #25 (csv 1658)**: key_wrong. Key B → A. Key changed from B to A: the goal is to identify the painting and only A names Portrait of Mme. Picasso, while B names no painting; the duplicate cosmetic issue about choice C was merged into one.

## Yellow

- solver medium: 7
- solver disagrees with the key: 4
- transcription medium: 2
- content: missing_info: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 6, with the final key on 1; confidence high 95, medium 3, low 0.
- solve_b (sonnet): disagrees with the bank key on 9, with the final key on 4; confidence high 92, medium 6, low 0.
- Both disagree with the bank key: 5 (R&W M1 #12 (csv 2284); R&W M1 #14 (csv 1563); R&W M2 #16 (csv 1647); R&W M2 #24 (csv 1657); R&W M2 #25 (csv 1658)).
- The two solvers disagree with each other: 5.

## Transcription

- Confidence: high 96, medium 2, low 0.
- Question and choice images: 62; kept as figures 9 (graph 5, geometry 2, scatterplot 1, chart 1), the rest turned into text.
- Upscaled for the models: 58.

## Explanations

- Bank explanation: usable 57, minor_issue 26, wrong 13, mismatch 0, missing 2.
- Final: drafted 54, kept from the bank 44.

## Usage

| Step | Model | Agents | Tokens | Est. API cost |
|---|---|---:|---:|---:|
| transcribe | sonnet | 10 | 804,887 | $2.25 |
| solve_a | opus | 10 | 726,252 | $4.07 |
| solve_b | sonnet | 10 | 727,427 | $2.04 |
| explain | sonnet | 10 | 861,703 | $2.41 |
| adjudicate | opus | 4 | 330,129 | $1.85 |
| **Subagents** | | 44 | **3,450,398** | **$12.62** |

Per question ≈ 35,208 tokens, ≈ $0.129 at API list prices (90/10 input/output split assumed; the main session is not included).

## Notes from the session

Source row issue: english-m1-18 has two identical choices in the bank (duplicate choice text 'towns, that dot the island of puerto rico').

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **Math M2 #16 (csv 1368)** (yellow, no change, high): No change needed: the transcription matches the screenshot and the key and explanation are correct.
- **R&W M1 #7 (csv 1558)** (yellow, corrected, high): Restored the missing article "A" in B and D, added the final period in C, and replaced the incomplete explanation.
- **R&W M1 #12 (csv 2284)** (red, corrected, high): Key and explanation already show B (the review's key); restored the missing article "A" at the start of every choice.
- **R&W M1 #14 (csv 1563)** (red, corrected, high): Key and explanation already show D (the review's key); fixed the garbled "steel at a higher concentration of iron" to "steel and a higher concentration of iron".
- **R&W M1 #18 (csv 1567)** (red, invented, high): Choices C and D were identical, so C was rewritten as a new distractor (no comma before 'that' but a comma after 'Puerto Rico'), and the explanation was rewritten to cover all four choices.
- **R&W M1 #23 (csv 1572)** (yellow, restored, high): Inserted the missing blank before "the World Cup included only 16 teams" and rewrote the explanation to end with the answer line.
- **R&W M2 #3 (csv 1579)** (yellow, corrected, high): Added the missing closing period to the passage.
- **R&W M2 #6 (csv 1582)** (red, restored, corrected, medium): Underlined "more than 7,000 in all", the portion the key and explanation refer to, since the stem's underline was lost; added the missing period to choice D.
- **R&W M2 #8 (csv 1584)** (yellow, corrected, high): Restored the missing "B" in choice D ("y claiming") and added the missing period to choice B.
- **R&W M2 #12 (csv 1642)** (yellow, corrected, high): Italicized the titles Pedro Páramo and My Name Is Red (underline already correct) and rewrote the explanation to end with the answer line.
- **R&W M2 #15 (csv 1646)** (red, corrected, high): Choice B said "negatively correlated," contradicting the passage; changed to "positively" (and added the missing article "a") so the keyed B is correct, and rewrote the explanation, which wrongly argued for C.
- **R&W M2 #16 (csv 1647)** (red, corrected, high): Key is already A (the review's corrected key) with a matching explanation; added end periods to A, C and D so all choices match B's formatting.
- **R&W M2 #18 (csv 1649)** (yellow, corrected, high): Italicized the painting title Butterfly and rewrote the explanation to cover the wrong choices and end with the answer line; the question and key were already right.
- **R&W M2 #19 (csv 1650)** (yellow, corrected, high): Shortened the blank to six underscores and rewrote the explanation to cover the wrong choices and end with the answer line.
- **R&W M2 #20 (csv 1653)** (yellow, corrected, high): Shortened the blank to six underscores; the question, key and explanation are otherwise correct.
- **R&W M2 #21 (csv 1652)** (yellow, corrected, high): Shortened the blank to six underscores; the question, key and explanation are otherwise correct.
- **R&W M2 #24 (csv 1657)** (red, corrected, high): Key is already C (the review's corrected key) with a matching explanation; added the missing period to D and italicized the sculpture title in B and C as in the notes.
- **R&W M2 #25 (csv 1658)** (red, corrected, high): Key is already A (the review's corrected key) with a matching explanation; added the missing period to C and italicized the painting title in A as in the notes.
- **R&W M2 #27 (csv 1660)** (yellow, corrected, high): Added the missing final periods to choices A and C; the passage matches the screenshot and key B is correct.
