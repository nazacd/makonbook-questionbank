# DAY17 AI review

Test ids DAY17: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 33 | 19 | 2 | 54 |
| Math | 43 | 1 | 0 | 44 |
| **Total** | **76** | **20** | **2** | **98** |

Verdicts: key_correct 96, broken 2. Adjudicated: 24.

## Red: a teacher decides before publishing

- **R&W M1 #7 (csv 849)**: broken. Broken as printed because the underline the stem relies on is missing; with the 'Given that ...' clause underlined, key B (it identifies the proximity relationship the conclusion rests on) is correct, so the underline is proposed as the fix.
- **R&W M1 #8 (csv 850)**: broken. Broken: the passage (Francie's reading plan) and the choices and bank explanation (a narrator in the countryside) come from different questions, so no choice states the passage's main idea; the duplicate issues are merged.

## Yellow

- solver medium: 14
- transcription medium: 6
- content: typo: 5
- solver disagrees with the key: 2
- content: choice_formatting: 1
- content: other: 1
- solver low: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 1, with the final key on 1; confidence high 93, medium 3, low 2.
- solve_b (sonnet): disagrees with the bank key on 3, with the final key on 3; confidence high 85, medium 13, low 0.
- Both disagree with the bank key: 1 (R&W M1 #8 (csv 850)).
- The two solvers disagree with each other: 2.

## Transcription

- Confidence: high 91, medium 7, low 0.
- Question and choice images: 65; kept as figures 6 (geometry 2, graph 2, scatterplot 1, chart 1), the rest turned into text.
- Upscaled for the models: 28.

## Explanations

- Bank explanation: usable 53, minor_issue 35, wrong 7, mismatch 1, missing 2.
- Final: drafted 52, kept from the bank 46.

## Usage

| Step | Model | Agents | Tokens | Est. API cost |
|---|---|---:|---:|---:|
| transcribe | sonnet | 10 | 604,900 | $1.69 |
| solve_a | opus | 10 | 528,057 | $2.96 |
| solve_b | sonnet | 10 | 525,479 | $1.47 |
| explain | sonnet | 10 | 615,656 | $1.72 |
| adjudicate | opus | 4 | 258,414 | $1.45 |
| **Subagents** | | 44 | **2,532,506** | **$9.29** |

Per question ≈ 25,841 tokens, ≈ $0.095 at API list prices (90/10 input/output split assumed; the main session is not included).

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **Math M2 #22 (csv 705)** (yellow, redrawn, high): The bank image was a screenshot that also repeated the note and the question text, so the figure is redrawn alone with the same lines and angle positions, and the explanation is rewritten with the actual angle values.
- **R&W M1 #5 (csv 847)** (yellow, corrected, high): Removed the stray scan fragments "hew" and "ng servi" (and the line breaks) from the passage.
- **R&W M1 #7 (csv 849)** (red, restored, high): Restored the missing underline on the "Given that ..." clause, which the stem refers to.
- **R&W M1 #8 (csv 850)** (red, invented, corrected, high): The four choices belonged to a different passage (a narrator in the countryside), so new choices about Francie's reading plan are written with the key kept at D; a double space in the stem is also removed.
- **R&W M1 #13 (csv 886)** (yellow, corrected, high): Fixed the garbled name "John Po rIng Bowman" to "John P. Bowman".
- **R&W M1 #18 (csv 899)** (yellow, no change, high): The question is clear and complete and key B is right; the explanation already gives the correct formula for ethanol.
- **R&W M1 #22 (csv 906)** (yellow, corrected, high): The hyphens around the definition of cognate replacement are restored to em dashes, and a space is added between the period and the blank.
- **R&W M1 #25 (csv 909)** (yellow, corrected, high): Fixed "mos" in the stem, added the missing article in B, and repaired the garbled wording and punctuation in D.
- **R&W M1 #26 (csv 910)** (yellow, corrected, high): Completed the stem's missing words, fixed "USES" to "USFS" in A, and fixed the missing "A" and "difters" in B.
- **R&W M1 #27 (csv 911)** (yellow, corrected, high): Fixed the stem typos ("students", "ICCA", missing "goal?"), the capitalized "Origin", the missing accent in Ramírez, and missing end periods.
- **R&W M2 #2 (csv 913)** (yellow, no change, high): The question is clear and key A is right: Butcher's place in memory is contrasted with Wanderwell, who "will always be remembered."
- **R&W M2 #3 (csv 914)** (yellow, corrected, high): Question matches the screenshot and the key is right; only the explanation was rewritten to cover the distractors and end with the answer line.
- **R&W M2 #4 (csv 915)** (yellow, no change, high): No change needed: the text is clear, the key is right, and the explanation was already replaced with a correct one.
- **R&W M2 #6 (csv 917)** (yellow, no change, high): No change needed: the transcription matches the screenshot, the key is right, and the explanation was already corrected.
- **R&W M2 #11 (csv 922)** (yellow, corrected, redrawn, high): Fixed "prediction" to "predation" in B and redrew the chart exactly from the screenshot's bar values, since the old image also repeated the passage text.
- **R&W M2 #13 (csv 938)** (yellow, corrected, high): Fixed capitalization of "Text" and "Toads" and added the missing period in A.
- **R&W M2 #16 (csv 940)** (yellow, corrected, high): Added the stem's question mark, a space in B, italics for the exhibition title, and replaced the bank's chatty, non-grammatical explanation.
- **R&W M2 #19 (csv 1115)** (yellow, invented, high): "For example" illogically introduced the second clause, so it was moved into the first clause (where the gallery show is the example) and the choices now test joining two clauses with "there"; the key stays D.
- **R&W M2 #20 (csv 942)** (yellow, corrected, high): Added the space before the blank and removed the stray line break.
- **R&W M2 #21 (csv 943)** (yellow, corrected, high): Fixed 'Phantom Il' to 'Phantom II', joined the stray line break, and added the space after the blank and the final period.
- **R&W M2 #23 (csv 1108)** (yellow, corrected, high): Question matches the screenshot and the key is right; only the explanation was rewritten to cover the distractors and end with the answer line.
- **R&W M2 #24 (csv 1109)** (yellow, no change, high): No change needed: the passage is complete and the key is right.
