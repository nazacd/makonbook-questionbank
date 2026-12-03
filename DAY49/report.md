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

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **Math M1 #2 (csv 2058)** (yellow, redrawn, high): The question is correct as written (r and s are vertical angles); I only redrew the figure because the original screenshot also contains the note and the question text, which the stem repeats below it.
- **Math M1 #16 (csv 2651)** (red, restored, high): Restored the cut-off end of the stem as "undefined?", the only completion consistent with the key A (x = 4), and removed the explanation's guess about the truncation.
- **Math M1 #22 (csv 2077)** (yellow, corrected, restored, high): Restored the missing question line, fixed the dropped "T" in choice A, the missing period in C and the stray spaces before commas in D, and set the district data as a list with spaces and commas.
- **Math M2 #8 (csv 2085)** (red, invented, medium): No choice fit the plotted data (all slopes were -1 or -0.1, while the points fall about 10 per unit), so I changed choice D to y = 90 - 10x, as the review proposed; the figure is clear and kept.
- **Math M2 #11 (csv 2088)** (red, corrected, high): Replaced the bank answer 24, which lies in the 15 to 24 interval and cannot be the median, with accepted answers 25 through 34 (30 listed first as the key) and rewrote the explanation; the table matches the original screenshot.
- **Math M2 #14 (csv 2091)** (red, corrected, high): The bank's key D was wrong: the expression, I and II all simplify to x^(11/3)y^(2/3)/5, so the key is C; the text matches the screenshot and the explanation already shows C.
- **R&W M1 #18 (csv 2711)** (yellow, no change, high): No change needed: one solver picked the comma, but 'it boils at around 202°F' and 'As ... López-Alt points out, lower boiling points ... can wreak all sorts of havoc' are independent clauses, so the key D is right and the question is clear.
- **R&W M1 #22 (csv 2715)** (yellow, no change, high): No change needed: the solvers were only moderately sure, but 'There' clearly refers back to the park in France and no other transition fits, so the key C is right.
- **R&W M1 #27 (csv 2720)** (red, corrected, high): The bank's key A was wrong because it pairs a dockless disadvantage with docked advantages; C is the only choice comparing a disadvantage of each, and the text matches the screenshot.
- **R&W M2 #7 (csv 2727)** (yellow, no change, high): No change needed: the text matches the screenshot, and both authors say the current focus limits the picture of modernist fiction, so the key B is right.
- **R&W M2 #9 (csv 2729)** (red, corrected, high): Set the key to D: the bank key B misstates the July male wing size (the table, which matches the screenshot, shows 2.02 mm, not 2.31 mm); the existing explanation already supports D; wrote the explanation for the new key into changes.
- **R&W M2 #10 (csv 2730)** (yellow, corrected, high): Only made choice A's quotation marks match the other choices; the question is clear and key B is right.
- **R&W M2 #13 (csv 2733)** (yellow, corrected, high): Fixed the ungrammatical sentence ("The family has many words in the Mayan languages ... are" to "Many words in the Mayan languages ... are"), removed the stray quotation marks around the passage, and lowercased the choices that complete the sentence.
- **R&W M2 #16 (csv 2736)** (red, corrected, high): Set the key to C (a single comma before the essential title is an error), removed the stray quotation marks around the passage, italicized the exhibition title, and made the blank six underscores; wrote the explanation for the new key into changes.
- **R&W M2 #19 (csv 2739)** (yellow, no change, high): No change needed: one solver disagreed, but the question is clear and key B is right, as the existing explanation shows.
- **R&W M2 #20 (csv 2740)** (yellow, no change, high): No change needed: one solver disagreed, but the question is clear and key B is the only choice that avoids a comma splice.
- **R&W M2 #27 (csv 2748)** (red, restored, high): Restored the missing opening word "A" in choice A; the key is already D, which the review confirmed, and the notes match the original screenshot.
