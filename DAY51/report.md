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

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **Math M1 #6 (csv 2659)** (red, corrected, high): Set the key to A (53), as the review found: the bank key C (68) leaves remainder 8, not 5, on division by 12; the explanation is rewritten to end with the new key and to rule out every distractor.
- **Math M2 #9 (csv 2274)** (yellow, redrawn, high): Redrew the figure because the original screenshot also contains a duplicate note and a cropped copy of the question text; the stem, choices and key are unchanged.
- **Math M2 #10 (csv 2660)** (red, restored, high): Restored the garbled equation to \(x+\frac{36}{x}=15\) (as printed it was linear with one solution, contradicting the stem) and rewrote the explanation to drop the note about the misprint.
- **Math M2 #13 (csv 2277)** (yellow, no change, high): No change needed: the transcription matches the screenshot (fifth root of x^m rewritten as the seventh root of x), and the key 5/7 with its accepted forms is right.
- **R&W M1 #3 (csv 2887)** (yellow, corrected, high): Fixed the transcription typo "lowa and lllinois" to "Iowa and Illinois"; nothing else changes.
- **R&W M1 #4 (csv 2888)** (yellow, corrected, high): Fixed "World War ll" to "World War II", italicized the three titles, and matched the closing curly quote; wording otherwise unchanged.
- **R&W M1 #6 (csv 2890)** (yellow, corrected, high): Added the missing final period to the passage.
- **R&W M1 #9 (csv 2893)** (yellow, corrected, high): Added the missing final periods to choices B and C so all choices match.
- **R&W M1 #12 (csv 2896)** (yellow, corrected, high): Fixed "lnnocence" to "Innocence" in the passage and "lilies-of the-valley" to "lilies-of-the-valley" in choice B; added the missing answer line to the explanation.
- **R&W M1 #13 (csv 2897)** (yellow, corrected, high): Corrected the garbled names (Yanagitsuru, James C. Liao), restored the missing article "A" at the start of every choice and "a" in choice A, and added the missing answer line to the explanation.
- **R&W M1 #16 (csv 2900)** (yellow, corrected, high): Added the missing space in "Alyssa B. Stewart"; the question and the current explanation are otherwise correct.
- **R&W M1 #19 (csv 2903)** (red, invented, high): Choices A and C were both "Smith"; replaced A with the wrong option "Smith;" so key C is the only correct answer, and rewrote the explanation.
- **R&W M1 #23 (csv 2907)** (yellow, no change, high): No change needed: the second solver misread "Granted" as setting up a contrast, but the lack of realism causes the need for post-modeling, so key D is clear and the current explanation already supports it.
- **R&W M2 #3 (csv 2914)** (yellow, no change, high): No change needed: the solver was only moderately sure, but the text stresses that public understanding of economics is central, so "critical" is clearly the one right word.
- **R&W M2 #5 (csv 2916)** (yellow, corrected, high): Replaced the " --- " transcription of the em dash with a real em dash; the accents were already fixed and the key is right.
- **R&W M2 #9 (csv 2920)** (red, invented, corrected, medium): Rewrote distractor B so it contradicts the narrator's aside crediting Hans Castorp (removing the B/C ambiguity), added missing final periods to A and B, and rewrote the explanation.
- **R&W M2 #12 (csv 2923)** (yellow, corrected, high): Removed the two stray commas after "CO2" in the passage; the key D is right.
- **R&W M2 #14 (csv 2925)** (yellow, corrected, high): Fixed "T.Bhatt et al," to "T. Bhatt et al." and added the missing final period to choice C.
- **R&W M2 #15 (csv 2926)** (yellow, corrected, high): Added the missing period in "Gonocerca sp." and the missing final period on choice A; the question and key C are otherwise sound.
- **R&W M2 #16 (csv 2927)** (yellow, no change, high): No change needed: the solver was only medium-confident, but the fronted appositive must be followed directly by the noun it renames, Proto-Oto-Manguean, so A is the only correct choice.
- **R&W M2 #19 (csv 2930)** (yellow, corrected, high): Fixed the transcription slip "about256.000 km2" to "about 256,000 km²" (space, comma separator, superscript exponent).
- **R&W M2 #21 (csv 2932)** (red, corrected, high): Changed the key from D to B per the key_wrong verdict and wrote the explanation for B; the sentence's main verb is "analyzed", so the blank must be the participle "hoping".
- **R&W M2 #22 (csv 2933)** (yellow, corrected, high): Added the missing space in "23minutes"; the hyphen in "near-Earth" is already correct in our text.
- **R&W M2 #23 (csv 2934)** (yellow, corrected, high): Made the closing quotation marks curly to match the opening ones in “Walking,” and “a light both brilliant and unseen”.
- **R&W M2 #25 (csv 2936)** (yellow, corrected, high): Replaced the comma splice in distractor C ("public domain, however,") with a semicolon so the choice is grammatical; it still emphasizes a difference.
- **R&W M2 #26 (csv 2937)** (yellow, corrected, high): Corrected the transcription slip "lt" (lowercase L) to "It" at the start of the third note; nothing else needed changing.
