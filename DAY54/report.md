# DAY54 AI review

Test ids DAY 54: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 34 | 14 | 6 | 54 |
| Math | 30 | 3 | 11 | 44 |
| **Total** | **64** | **17** | **17** | **98** |

Verdicts: key_correct 81, key_wrong 10, broken 7. Adjudicated: 39.

## Red: a teacher decides before publishing

- **Math M1 #8 (csv 2336)**: key_wrong. Key  → B. Blank key set to B: as printed no choice is correct because the stem's 5x^2 is a typo for 5x (the bank's own explanation names B), so the key becomes B and a stem fix is proposed for a teacher to approve.
- **Math M1 #9 (csv 2337)**: key_wrong. Key  → C. Blank key replaced by C: dilation preserves angles and angle X corresponds to the 60-degree angle A; dropped the duplicate missing_key issue.
- **Math M1 #11 (csv 2339)**: key_wrong. Key  → C. Blank key replaced by C: 220 = (1/2)(10)h gives h = 44; dropped the duplicate missing_key issue.
- **Math M1 #12 (csv 2340)**: key_wrong. Key 1 or 8 or 11 → 1. The intercepts 1, 8 and 11 are all correct, but the key string "1 or 8 or 11" is not enterable, so the key becomes 1 with all three values accepted.
- **Math M1 #14 (csv 2342)**: key_wrong. Key  → D. Blank key replaced by D: two pairs of equal angles give AA similarity, so no additional information is needed; dropped the duplicate missing_key issue.
- **Math M1 #22 (csv 2350)**: broken. Broken: all four choices are blank with no image, so although the length is 38 x 0.25/4 = 2.375 inches, key C cannot be checked; the three duplicate missing_choice issues are merged into one.
- **Math M2 #1 (csv 2351)**: key_wrong. Key  → B. The key is missing and g(3) = 15 is uniquely choice B, matching both solvers and the bank explanation, so the key should be set to B; the two duplicate missing_key issues are merged into one.
- **Math M2 #14 (csv 2364)**: broken. Broken: the correct function is 1,620 - 180w and the bank's own choice C has +180w (the transcription faithfully copies it), so no choice is correct; fixing the sign in C makes key C right, and the sonnet choice_formatting issue is replaced by a blocking typo issue.
- **Math M2 #17 (csv 2367)**: key_wrong. Key D → A. Key D is provably wrong because it is the same line as the given equation (infinitely many solutions), while A is the only parallel distinct line, so the key should be A; the drafted explanation already explains A.
- **Math M2 #19 (csv 2369)**: key_wrong. Key 152 → 888. Key 152 is provably wrong (it and its explanation come from another question); 0.84 m^3 = 840,000 cm^3 is about 887.6 quarts, so the key should be 888 with 887.6 also accepted, and the leftover "which of the following" wording is raised to a content issue.
- **Math M2 #21 (csv 2370)**: key_wrong. Key 15 → -15. Key 15 is wrong: no real solutions needs -16 < b < 16, so the least integer b is -15, as both solvers and the bank's own working show.
- **R&W M1 #6 (csv 3052)**: broken. Broken as printed because the bank has no underline for "the underlined portion"; the choices and explanation show it is the dash-set definition of convergent evolution, so underlining it makes key C correct.
- **R&W M1 #8 (csv 3054)**: key_wrong. Key B → D. Key B is wrong because Text 2 rejects erosion and tectonic deformation rather than the impact explanation; D (one cause versus two evaluated causes) is the only accurate choice, and the duplicate typo issues were merged.
- **R&W M1 #27 (csv 3073)**: broken. Broken: the bank has no student notes (passage null, no image), so the question cannot be answered as printed; also, key B does not mention the sculpture, so the key needs a teacher's check once the notes are restored. The missing_image entry and the duplicate missing_info entry were dropped as redundant.
- **R&W M2 #12 (csv 3085)**: broken. The intended answer is clearly B (Wace invented the Round Table, so Geoffrey's sources lacked it), but the keyed choice as printed has lost its negating first word, so the question is defective until choice B is restored.
- **R&W M2 #16 (csv 3089)**: broken. Broken: C and D are duplicates and every printed choice is mispunctuated (B has a lone comma, A puts a comma between subject and verb), so the likely original D with no commas was lost; the transcription matches the bank, and the script/sonnet duplicate entries were merged into one blocking issue.
- **R&W M2 #17 (csv 3090)**: broken. Broken: the correct answer "be transparent" appears twice (B and D) and the key C wrongly puts a colon between verb and complement; the three duplicate_choice entries were merged into one.

## Yellow

- solver medium: 15
- content: other: 2
- transcription medium: 2
- content: typo: 2
- solver disagrees with the key: 2
- content: missing_info: 1
- content: off_format: 1
- content: choice_formatting: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 15, with the final key on 6; confidence high 85, medium 9, low 4.
- solve_b (sonnet): disagrees with the bank key on 17, with the final key on 9; confidence high 79, medium 16, low 3.
- Both disagree with the bank key: 15 (Math M1 #8 (csv 2336); Math M1 #9 (csv 2337); Math M1 #11 (csv 2339); Math M1 #12 (csv 2340); Math M1 #14 (csv 2342); Math M1 #22 (csv 2350); Math M2 #1 (csv 2351); Math M2 #14 (csv 2364); Math M2 #17 (csv 2367); Math M2 #19 (csv 2369); Math M2 #21 (csv 2370); R&W M1 #8 (csv 3054); R&W M1 #27 (csv 3073); R&W M2 #16 (csv 3089); R&W M2 #17 (csv 3090)).
- The two solvers disagree with each other: 4.

## Transcription

- Confidence: high 93, medium 3, low 2.
- Question and choice images: 47; kept as figures 5 (geometry 3, graph 1, chart 1), the rest turned into text.
- Upscaled for the models: 46.

## Explanations

- Bank explanation: usable 52, minor_issue 11, wrong 17, mismatch 1, missing 17.
- Final: drafted 56, kept from the bank 42.

## Usage

| Step | Model | Agents | Tokens | Est. API cost |
|---|---|---:|---:|---:|
| transcribe | sonnet | 10 | 786,431 | $2.20 |
| solve_a | opus | 10 | 733,803 | $4.11 |
| solve_b | sonnet | 10 | 730,078 | $2.04 |
| explain | sonnet | 10 | 826,136 | $2.31 |
| adjudicate | opus | 7 | 605,457 | $3.39 |
| **Subagents** | | 47 | **3,681,905** | **$14.06** |

Per question ≈ 37,570 tokens, ≈ $0.143 at API list prices (90/10 input/output split assumed; the main session is not included).

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **Math M1 #4 (csv 2332)** (yellow, corrected, high): Removed the stray space before the comma in "two-hour , forty-seven" and wrote the plain numbers as plain text (LaTeX was squashing "35 mm" and spacing "1, 000"); the stray passage the review saw is already null in our version.
- **Math M1 #8 (csv 2336)** (red, corrected, invented, high): Removed the stray opening quotation mark, changed the second polynomial's 5x^2 to 5x (as printed, the original screenshot's 5x^2 makes no choice correct), set the blank key to B, and rewrote the explanation so it no longer discusses the typo.
- **Math M1 #9 (csv 2337)** (red, redrawn, high): The original image also contains the note and the full question text, so students saw everything twice; I redrew just the two labeled triangles and kept the key C that our version already holds.
- **Math M1 #11 (csv 2339)** (red, no change, high): No change needed: our version already holds key C, and the figure is clear (base AC = 10 cm, height h to the right angle) with its 'not drawn to scale' note.
- **Math M1 #12 (csv 2340)** (red, corrected, high): Removed the stray quotation marks around the question; the key 1 with accepted 1, 8 and 11 is already in place.
- **Math M1 #14 (csv 2342)** (red, corrected, high): Set the blank key to D (AA similarity) and removed the stray quotation marks at the start of the stem and end of choice D.
- **Math M1 #22 (csv 2350)** (red, invented, corrected, medium): All four choices were blank, so I wrote new ones with the correct 2.375 in C (the bank key) and common-error distractors, and removed stray spaces before commas in the stem. **A person must:** The original choices are missing from the bank; check the invented choices against the source if it can be found.
- **Math M2 #1 (csv 2351)** (red, corrected, high): Set the blank key to B, since g(3) = 18 - 3 = 15; the stem matches the original screenshot.
- **Math M2 #9 (csv 2359)** (yellow, no change, high): No change needed: the text and figure match the original screenshot and the key 80 is correct.
- **Math M2 #14 (csv 2364)** (red, corrected, high): Fixed the sign in choice C from +180w to -180w so the correct function appears, and rewrote the explanation to drop the note about the sign error.
- **Math M2 #17 (csv 2367)** (red, corrected, high): Set the key to A as the review found: the bank key D is the same line as the given equation, while A is the only parallel, distinct line; the stem matches the screenshot, and the explanation is rewritten for key A.
- **Math M2 #19 (csv 2369)** (red, corrected, invented, high): Set the answer to 888 (the bank's 152 belongs to another question) and replaced the multiple-choice wording "Which of the following is closest" with "to the nearest whole number of quarts" so the grid-in has one clear entry.
- **Math M2 #21 (csv 2370)** (red, corrected, high): Set the answer to -15 as the review found: the bank answer 15 is the greatest, not the least, integer b with no real solutions; the stem matches the screenshot, and the explanation is rewritten for -15.
- **Math M2 #22 (csv 2371)** (yellow, no change, high): No change needed: the text matches the screenshot, the question is clear, and the key 900 is right; a solver was only unsure.
- **R&W M1 #1 (csv 3047)** (yellow, corrected, high): Added the missing period and italics after the novel title in the introduction, and fixed the stem's grammar to "what do the words" for two words.
- **R&W M1 #6 (csv 3052)** (red, restored, high): Restored the missing underline on the dash-set definition of convergent evolution, which the stem, choices and explanation all point to.
- **R&W M1 #8 (csv 3054)** (red, corrected, high): Fixed the typos "40kilometer wide", "high velocity impact crater" and "elevate rim"; the key is already D, as the review's key_wrong verdict requires, and the explanation already supports D.
- **R&W M1 #13 (csv 3059)** (yellow, corrected, high): Made the hyphenation of "opposite-side" and "same-side" consistent across all four choices; the graph is readable and the key is right.
- **R&W M1 #24 (csv 3070)** (yellow, no change, high): No change needed: the transcription matches the screenshot and D is the only choice that compares the critiques of both views.
- **R&W M1 #27 (csv 3073)** (red, invented, corrected, low): The notes were missing, so I wrote notes consistent with the choices, italicized the title With Hope, and set the key to D because B never mentions the sculpture and cannot meet the goal. **A person must:** Replace the invented notes with the original student notes from the source (the bank has none and no screenshot), then confirm the key: B never mentions the sculpture, so D appears correct.
- **R&W M2 #5 (csv 3078)** (yellow, no change, high): No change needed: the review found no issues; the text, choices and key D are clear and correct, and the explanation is right.
- **R&W M2 #6 (csv 3079)** (yellow, restored, high): Restored the missing underline on the sentence "Since 2000, the number of Latino cultural institutions in the US has expanded considerably," which the stem refers to.
- **R&W M2 #8 (csv 3081)** (yellow, corrected, high): Fixed two transcription typos in choice B: "Philip I's" to "Philip II's" and "builds or" to "builds on".
- **R&W M2 #12 (csv 3085)** (red, restored, corrected, high): Restored the missing opening word "no" in keyed choice B, italicized the work titles in the passage and choices as the SAT prints them, and rewrote the explanation.
- **R&W M2 #14 (csv 3087)** (yellow, no change, high): No change needed: a solver disagreed, but the question is clear and key B is right, since "famously sketched on a napkin" is a participial phrase modifying "relationship".
- **R&W M2 #15 (csv 3088)** (yellow, no change, high): No change needed: the question is clear, the choices are distinct, and key C is right; the explanation already treats "Some of these appear as lists" correctly as a complete clause.
- **R&W M2 #16 (csv 3089)** (red, restored, invented, high): C and D were duplicates and no choice gave the correct comma-free version, so B now holds the restored correct answer (keeping the key letter) and the old B wording moves to D to replace the duplicate.
- **R&W M2 #17 (csv 3090)** (red, corrected, invented, medium): Removed the stray quotation marks and replaced duplicate D ("be transparent", same as B) with the distractor "be; transparent"; key C is actually correct, since "what ... should be" is complete and the colon introduces "transparent" (the review's wrong-key claim misreads the clause).
- **R&W M2 #18 (csv 3091)** (yellow, corrected, high): Removed the stray quotation marks around the passage and wrote the dashes as em dashes instead of "---"; the key and explanation are unchanged.
- **R&W M2 #20 (csv 3093)** (yellow, no change, high): No change needed: the solvers were unsure, but the question is clear, the choices are distinct, and key C ("however" closing the first clause, semicolon before the explanatory clause) is the only correct option.
- **R&W M2 #21 (csv 3094)** (yellow, corrected, high): Changed the stem to the standard transition wording (the choices are all transitions, and the old stem also had missing spaces) and added the closing comma to each choice so the interrupting transition is set off correctly before "found".
- **R&W M2 #24 (csv 3097)** (yellow, corrected, high): Fixed the transcription slip "directly about" to "directly abut", which the sentence clearly requires.
- **R&W M2 #25 (csv 3098)** (yellow, no change, high): No change needed: the solvers were only moderately sure, but the text is clean and Indeed correctly introduces sumo as a confirming instance of lesser-known host-country sports being showcased.
- **R&W M2 #26 (csv 3099)** (yellow, corrected, high): Fixed the typo "perfluoroolefn" and the missing period in the notes (both also in the original screenshot), corrected choice C's "a hydrocarbon" to "a hydrochlorocarbon" to match the notes, and rewrote the explanation, which quoted the old choice C.
