# DAY50 AI review

Test ids DAY50: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 37 | 5 | 12 | 54 |
| Math | 36 | 2 | 6 | 44 |
| **Total** | **73** | **7** | **18** | **98** |

Verdicts: key_correct 80, key_wrong 9, broken 8, ambiguous 1. Adjudicated: 28.

## Red: a teacher decides before publishing

- **Math M1 #11 (csv 2161)**: broken. Broken: all four choices are blank in the bank with no image, so key A cannot be verified (the equation gives x = 12); the three duplicate missing_choice issues are merged.
- **Math M1 #19 (csv 2170)**: broken. Broken: the image and CSV contain no answer choices, so the intended 6.32(0.965)^10 cannot be matched to key D; the duplicate missing_choice issues are merged.
- **Math M2 #8 (csv 2187)**: key_wrong. Key 5.56 → 450. Key wrong: the question fixes x = 50 (10% solution), giving y = 450, while the bank's 5.56 came from setting y = 50.
- **Math M2 #15 (csv 2190)**: key_wrong. Key 15 → 8. Key wrong: the graphed line through (-7, -10) and (0, -11) gives x + 7y >= -77, so r + t = 8, not the bank's 15 from misread intercepts.
- **Math M2 #18 (csv 2193)**: broken. Broken: the sum of one acute and three obtuse angles is 1760 - 14x so w = 1760, which no choice offers, and key D rests on a false 360-degree assumption; the question needs a numeric answer or rewritten choices.
- **Math M2 #22 (csv 2198)**: broken. Broken: keyed choice B is blank; the correct answer 224p/3 + 96 (confirmed by the bank's explanation image naming it Option B) should be restored as choice B, after which key B stands.
- **R&W M1 #16 (csv 2843)**: broken. Broken: the passage (about "intergeneric" forms, per the bank explanation) is missing from both the bank and images, so key D cannot be verified; the duplicate missing_info issue is merged.
- **R&W M1 #18 (csv 2845)**: broken. Broken: the passage about Darius and Babou is missing from both the bank and images, so key C cannot be verified; the duplicate missing_info issue is merged.
- **R&W M2 #4 (csv 2858)**: key_wrong. Key D → A. Key D reverses cause and effect (the fact explains the speed difference, not the reverse), so A "a consequence" is the answer; choice A also needs its article restored.
- **R&W M2 #5 (csv 2859)**: key_wrong. Key C → A. Key C is wrong: the "In short" summary must restate that history knowledge is central and needed by all citizens, which only "not superfluous" (A) does; both solvers agree.
- **R&W M2 #6 (csv 2860)**: broken. Broken: the passage is missing from both the CSV and the images, so the question cannot be answered; the duplicate missing_info issue was dropped.
- **R&W M2 #9 (csv 2863)**: key_wrong. Key B → A. Key B is wrong: the table lists Djoser at 60 meters (choice A); kept the true cosmetic issues, merged the duplicate El Castillo typo, and dropped the 'Mexico' item since a pyramid in Mexico is not an error.
- **R&W M2 #14 (csv 2868)**: key_wrong. Key B → D. Key B is wrong: the underlined claim is about juxtaposing realism with Turkish folklore, which only D describes; B supports the non-underlined claim of Latin American influence.
- **R&W M2 #17 (csv 2871)**: key_wrong. Key B → A. Key B is wrong: the dash after 'Interpol' opens an appositive that must close with a matching dash, so A is correct.
- **R&W M2 #20 (csv 2874)**: key_wrong. Key C → B. Key C leaves "that" with two finite verbs ("aims ... , emphasizes") joined only by a comma, so the key is wrong and B, which makes "aiming ... language" a comma-bound participial phrase, is the only grammatical choice.
- **R&W M2 #21 (csv 2875)**: key_wrong. Key D → A. Key D wrongly sets off the essential name "Australia" and leaves the determinerless "fellow OECD member nation" ungrammatical on its own, so A (no punctuation) is the only correct choice.
- **R&W M2 #23 (csv 2877)**: ambiguous. The key "In addition," contradicts the retirement of ticker tape, but the solvers' "Then," is only a weak fit and the logical transition (a contrast like "Instead,") appears to be missing, so a teacher should decide or fix the choices.
- **R&W M2 #25 (csv 2879)**: broken. Choice A in the bank's own version is a copy of the stem rather than an answer sentence, so the question is defective (D remains the right answer among the real choices); the second, duplicate choice_formatting issue was merged into the blocking one.

## Yellow

- solver medium: 5
- content: missing_info: 2
- content: typo: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 17, with the final key on 8; confidence high 87, medium 4, low 7.
- solve_b (sonnet): disagrees with the bank key on 16, with the final key on 9; confidence high 84, medium 10, low 4.
- Both disagree with the bank key: 16 (Math M1 #11 (csv 2161); Math M1 #19 (csv 2170); Math M2 #8 (csv 2187); Math M2 #15 (csv 2190); Math M2 #18 (csv 2193); Math M2 #22 (csv 2198); R&W M1 #16 (csv 2843); R&W M1 #18 (csv 2845); R&W M2 #4 (csv 2858); R&W M2 #5 (csv 2859); R&W M2 #6 (csv 2860); R&W M2 #9 (csv 2863); R&W M2 #14 (csv 2868); R&W M2 #17 (csv 2871); R&W M2 #21 (csv 2875); R&W M2 #23 (csv 2877)).
- The two solvers disagree with each other: 1.

## Transcription

- Confidence: high 94, medium 1, low 3.
- Question and choice images: 157; kept as figures 6 (graph 3, chart 2, geometry 1), the rest turned into text.
- Upscaled for the models: 155.

## Explanations

- Bank explanation: usable 59, minor_issue 15, wrong 16, mismatch 1, missing 7.
- Final: drafted 56, kept from the bank 42.

## Usage

| Step | Model | Agents | Tokens | Est. API cost |
|---|---|---:|---:|---:|
| transcribe | sonnet | 10 | 831,221 | $2.33 |
| adjudicate | opus | 5 | 438,355 | $2.45 |
| **Subagents** | | 15 | **1,269,576** | **$4.78** |

Per question ≈ 12,954 tokens, ≈ $0.049 at API list prices (90/10 input/output split assumed; the main session is not included).

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **Math M1 #1 (csv 2151)** (yellow, corrected, high): Restored the missing variable \(w\) in "save \(w\) weeks" and removed the stray spaces before the commas.
- **Math M1 #7 (csv 2157)** (yellow, restored, high): Set the equation as display math and restored the missing question sentence asking for the value of \(x\).
- **Math M1 #11 (csv 2161)** (red, corrected, invented, high): All four choices were blank, so I wrote new ones with the correct value 12 at key A (29 is the common value of both sides), removed a stray space before the comma, and rewrote the explanation to end with the letter. **A person must:** The original choices are blank and there is no image; the four choices were invented with the key x = 12 at A. Replace them with the bank's real choices if they can be found.
- **Math M1 #19 (csv 2170)** (red, invented, high): The choices were missing from the bank and the screenshot, so I wrote four new ones with the correct value 4.43 at key D and distractors from common errors, and rewrote the explanation. **A person must:** The original choices are missing from both the bank and the screenshot; the four choices were invented with 4.43 at key D. The review says math-m1-20 is the same question, so replace these with its choices if they match.
- **Math M2 #8 (csv 2187)** (red, corrected, high): Changed the key from the bank's 5.56 (which swapped the variables) to 450, as the review proved; the stem matches the screenshot.
- **Math M2 #15 (csv 2190)** (red, corrected, high): The bank's answer 15 was wrong (key_wrong verdict); the answer is 8, so I set the accepted answer to 8 and wrote a new explanation for it. The question text and figure already match the original.
- **Math M2 #18 (csv 2193)** (red, invented, high): The original asks for the value of w (a constant, 1,760) but the choices were expressions in x and key D (970 + 7x) was wrong, so I replaced the choices with numbers, keeping the correct value 1,760 at D.
- **Math M2 #22 (csv 2198)** (red, restored, high): Choice B was blank; restored it as 224p/3 + 96, the correct surface area that the bank's explanation identifies as choice B, and removed the explanation's remark about the missing text.
- **R&W M1 #13 (csv 2840)** (yellow, no change, high): No change needed: the text matches the original screenshot word for word, and key C is the only completion that follows from noise being perceived as louder than meaningful sound at the same volume.
- **R&W M1 #16 (csv 2843)** (red, invented, medium): The passage was missing entirely, so I wrote a short words-in-context passage about "intergeneric" works (as the explanation describes) in which only "unclassifiable" fits, keeping the choices and key D. **A person must:** The original passage is missing from the bank and there is no image; I wrote a new passage from the explanation's description of "intergeneric" works. If the original source passage can be found, replace mine with it.
- **R&W M1 #18 (csv 2845)** (red, no change, low): No change made: the whole passage is missing and cannot be recovered from the item, and writing a new literary excerpt attributed to a real novel would not be a faithful fix. **A person must:** Add the missing passage: the question asks for the main purpose of a text about Darius and his grandfather Babou (adapted from Adib Khorram's novel Darius the Great Is Not Okay), but neither the bank nor any screenshot has the passage, so it cannot be restored or verified.
- **R&W M1 #19 (csv 2846)** (yellow, no change, high): No change needed: the passage matches the screenshot word for word, and the explanation already gives the correct appositive-plus-conjunction reasoning.
- **R&W M2 #1 (csv 2855)** (yellow, no change, high): No change needed: the passage matches the screenshot and the question is clear; the solver was only unsure, and key A is right.
- **R&W M2 #2 (csv 2856)** (yellow, restored, high): Added the standard words-in-context stem, which was empty; the passage matches the screenshot and key C is unchanged.
- **R&W M2 #4 (csv 2858)** (red, corrected, high): Added the article to choices A and B so every choice fits 'is largely ______ of' grammatically, like 'an objective' and 'an explanation'; the key stays A, as the review's key_wrong verdict requires, and the explanation already matches.
- **R&W M2 #5 (csv 2859)** (red, no change, high): No change needed: the passage matches the original screenshot and the key is already A, the key the review's key_wrong verdict calls for.
- **R&W M2 #6 (csv 2860)** (red, invented, medium): Wrote a new passage built from the bank's explanation (oil shocks hit individual consumers hard but national economies only mildly, with the blank after "often quite"), so the question can be answered, and wrote a matching explanation. **A person must:** The original passage is missing from the bank and has no screenshot; a teacher should replace the written passage with the original text if it can be found.
- **R&W M2 #9 (csv 2863)** (red, corrected, high): Removed the stray question number "11." from the table title and changed El Castillo's age from "1.100 to 1.400" to "1,100 to 1,400"; the key is already A as the review's key_wrong verdict calls for.
- **R&W M2 #13 (csv 2867)** (yellow, no change, medium): No change needed: the solvers were unsure, but the passage and graph match the original, the graph is readable, and the key A is right.
- **R&W M2 #14 (csv 2868)** (red, corrected, high): Italicized the novel title *My Name Is Red* in the choices to match the passage; the passage matches the original and the key is already D as the review's key_wrong verdict calls for.
- **R&W M2 #17 (csv 2871)** (red, corrected, high): Set the key to A as the review found: the dash after "Interpol" opens an interruption that must close with a matching dash; text and choices match the original; the explanation was rewritten to support A.
- **R&W M2 #20 (csv 2874)** (red, corrected, high): Set the key to B as the review found: "emphasizes" is the verb of "that," so "aiming ... language" must be a participial phrase set off by commas; text matches the original; the explanation was rewritten to support B.
- **R&W M2 #21 (csv 2875)** (red, corrected, high): Set the key to A as the review found: "Australia" is an essential name after the article-less title "fellow OECD member nation" and takes no punctuation; text matches the original; the explanation was rewritten to support A.
- **R&W M2 #23 (csv 2877)** (red, invented, medium): None of the bank's choices expressed the replacement of retired ticker tape by shredded paper, and the key "In addition," contradicted the passage, so choice B was replaced with "Instead," (keeping the key letter) and the explanation rewritten.
- **R&W M2 #25 (csv 2879)** (red, invented, high): Choice A was a copy of the question stem, so it was replaced with a new distractor that states a similarity between the samples, and the explanation (whose letters no longer matched the choices) was rewritten.
