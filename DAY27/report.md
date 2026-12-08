# DAY27 AI review

Test ids DAY27: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 41 | 11 | 2 | 54 |
| Math | 38 | 4 | 2 | 44 |
| **Total** | **79** | **15** | **4** | **98** |

Verdicts: key_correct 94, broken 2, key_wrong 2. Adjudicated: 22.

## Red: a teacher decides before publishing

- **Math M1 #4 (csv 1245)**: broken. Broken: the bank's own image shows sqrt(5x)+1, so g(7)=sqrt(35)+1 matches no choice; extending the radical over the +1 makes C (6) correct; the duplicate 'ambiguous' issue was dropped and merged into one blocking typo issue.
- **Math M2 #17 (csv 1280)**: key_wrong. Key 71 → 71/73. Key wrong: since each of the 73 angles is 180p, 73(180p) = 180(71) gives p = 71/73; the bank's 71 treats 180p as the angle sum, which would make each angle 12780 degrees.
- **R&W M1 #13 (csv 1598)**: broken. Broken: the table is cropped before the 2005–06 column that key D depends on, and the visible data (Neusiedl 77 to 50) cannot support D, so the question needs the full table restored.
- **R&W M2 #16 (csv 1628)**: key_wrong. Key D → C. Key changed from D to C: with no punctuation, "for" takes "its lush greenery" as its object and leaves the free-relative "what" without a gap, so "for" must close the clause and a colon must introduce the explanatory noun phrase, as both solvers found with high confidence.

## Yellow

- solver medium: 13
- content: image_text_mismatch: 3
- transcription medium: 3
- solver low: 3
- solver disagrees with the key: 3
- content: typo: 2
- content: choice_formatting: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 5, with the final key on 3; confidence high 93, medium 1, low 4.
- solve_b (sonnet): disagrees with the bank key on 6, with the final key on 4; confidence high 83, medium 13, low 2.
- Both disagree with the bank key: 5 (Math M1 #4 (csv 1245); Math M2 #17 (csv 1280); R&W M1 #7 (csv 1592); R&W M1 #13 (csv 1598); R&W M2 #16 (csv 1628)).
- The two solvers disagree with each other: 1.

## Transcription

- Confidence: high 93, medium 4, low 1.
- Question and choice images: 84; kept as figures 7 (geometry 2, graph 2, chart 2, scatterplot 1), the rest turned into text.
- Upscaled for the models: 74.

## Explanations

- Bank explanation: usable 66, minor_issue 19, wrong 8, mismatch 5, missing 0.
- Final: drafted 51, kept from the bank 47.

## Usage

| Step | Model | Agents | Tokens | Est. API cost |
|---|---|---:|---:|---:|
| transcribe | sonnet | 10 | 809,484 | $2.27 |
| solve_a | opus | 10 | 730,256 | $4.09 |
| solve_b | sonnet | 10 | 723,536 | $2.03 |
| explain | sonnet | 10 | 854,711 | $2.39 |
| adjudicate | opus | 4 | 354,709 | $1.99 |
| **Subagents** | | 44 | **3,472,696** | **$12.76** |

Per question ≈ 35,435 tokens, ≈ $0.130 at API list prices (90/10 input/output split assumed; the main session is not included).

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **Math M1 #4 (csv 1245)** (red, corrected, high): Extended the radical over the +1 (\(\sqrt{5x+1}\)) since the printed \(\sqrt{5x}+1\) matches no choice; rewrote the explanation accordingly.
- **Math M1 #6 (csv 1247)** (yellow, corrected, redrawn, high): Redrew the text-art triangle as a to-scale SVG (BC = sqrt(107)) and removed the pasted 'Text:' block that restated the labels and the cosine definition; choices already show the fractions.
- **Math M1 #12 (csv 1253)** (yellow, redrawn, high): Redrew the graph as the line y = 0.5x + 4.8 so it actually passes through the point (1, 5.3) asked about, and removed the old screenshot's equation legend and cropped caption mentioning (0, 5.3).
- **Math M2 #4 (csv 1267)** (yellow, corrected, high): Fixed the x-rows of choices B and C from '1, 0, 1' to '-1, 0, 1'.
- **Math M2 #17 (csv 1280)** (red, no change, high): Fine as is: the stored key 71/73 and accepted forms already match the corrected answer, and a grid-in key cannot be changed here.
- **Math M2 #18 (csv 1281)** (yellow, corrected, high): Replaced period thousands separators with commas in choices A-C and removed the explanation's note about periods.
- **R&W M1 #6 (csv 1591)** (yellow, no change, high): Transcription matches the screenshot exactly and key B is correct; no change needed.
- **R&W M1 #7 (csv 1592)** (yellow, no change, high): The passage text, choices and explanation all concern 3D vision and agree; the unrelated Ojibwe screenshot is not used, so nothing needs changing.
- **R&W M1 #12 (csv 1597)** (yellow, corrected, high): Restored the missing initial "A" in choice D.
- **R&W M1 #13 (csv 1598)** (red, invented, high): The table is cropped before a 2005–06 column whose values are unknown, so choices C and D were rewritten to compare 1980–81 with 2000–01, the last visible column; D now uses Mirror Lake (122 to 141 days), which the table shows increasing.
- **R&W M1 #20 (csv 1605)** (yellow, no change, high): Question and key are correct and the explanation already explains choice A; no change needed.
- **R&W M2 #3 (csv 1615)** (yellow, corrected, high): Removed the stray space before the final period and italicized the album titles.
- **R&W M2 #8 (csv 1620)** (yellow, no change, high): No change needed: the passage, choices and key are complete and consistent; only C is supported.
- **R&W M2 #12 (csv 1624)** (yellow, no change, high): No change needed: the question is clear and key B is the only finding that implies a net CO2 increase.
- **R&W M2 #16 (csv 1628)** (red, corrected, high): Changed the key from D to C, since "for" must close the clause "what the area is well known for" and a colon introduces "its lush greenery".
- **R&W M2 #21 (csv 1633)** (yellow, corrected, high): Removed the stray comma before the blank so the filled sentence reads "all involved;".
- **R&W M2 #23 (csv 1635)** (yellow, no change, high): No change needed: the regional figures confirm the preceding claim, so "Indeed" is the only fitting transition.
- **R&W M2 #24 (csv 1636)** (yellow, no change, high): No change needed: naming the course reflects an action taken in service of Nazareth's belief, so "To that end" is the key.
- **R&W M2 #26 (csv 1638)** (yellow, restored, high): Restored the standard introductory line so the stem's reference to "the student" and the notes makes sense; the notes match the screenshot exactly.
