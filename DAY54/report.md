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
