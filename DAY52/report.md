# DAY52 AI review

Test ids DAY52: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 27 | 11 | 16 | 54 |
| Math | 39 | 3 | 2 | 44 |
| **Total** | **66** | **14** | **18** | **98** |

Verdicts: key_correct 80, broken 15, key_wrong 3. Adjudicated: 33.

## Red: a teacher decides before publishing

- **Math M1 #16 (csv 2300)**: broken. Key C (20/80 = 1/4) is correct, but the bank's choice D is blank, so the question is defective as printed; the three duplicate missing_choice issues are merged into one.
- **Math M2 #2 (csv 2308)**: broken. Key A (-1, 4) is the intersection point and is correct, but the bank has no choice D, so the question is defective as printed; the duplicate missing_choice issues are merged into one.
- **R&W M1 #8 (csv 2966)**: broken. Key B is clearly supported (Tía Ana keeps checking whether the guests have left because the parlor is her classroom), but the bank's choices C and D are duplicates, so the question is defective as printed; the three duplicate issues are merged into one.
- **R&W M1 #9 (csv 2967)**: broken. Key A is clearly right (the text links rising renewable competitiveness to falling petroleum demand), but the bank prints identical choices B and C, so the question is defective until a teacher restores the original C; the three duplicate_choice entries were merged into one.
- **R&W M1 #13 (csv 2971)**: broken. Key C is the expected answer (the wide-headed toadfish bumped into obstructions more often than the intermediate-headed chimaera), but choice D is truncated in the bank itself, so the question is broken; the missing_info entry duplicated missing_choice and was dropped, and the article issue was downgraded to cosmetic.
- **R&W M1 #16 (csv 2974)**: broken. A is the only plausible choice, but the bank's own text lacks the comma after "oleic acid" that would close the nonessential phrase A opens, so no choice yields a fully standard sentence as printed; restoring that comma (proposed) makes A correct, and the issue was reclassified from ambiguous to missing_info.
- **R&W M1 #17 (csv 2975)**: broken. As printed the passage already has a semicolon after the blank, so no choice fits; if that semicolon is removed, B (a period) is the standard answer and key D ("; but") looks wrong, but the original wording is uncertain, so a teacher must restore the text and confirm the key.
- **R&W M1 #18 (csv 2976)**: broken. Broken: every choice puts punctuation between the subject "Her portrait of novelist Zadie Smith" and its verb "is displayed", so the correct unpunctuated "Smith" is missing and the key C ("Smith?") is wrong; the likely fix is to make C read "Smith".
- **R&W M1 #19 (csv 2977)**: broken. Broken: C ("it’s") is the only choice that supplies the singular subject and verb, but its trailing comma ("it’s, 102nd") separates the verb from its complement, so no choice is correct as printed; removing the stray commas restores C as the key.
- **R&W M1 #20 (csv 2978)**: broken. Broken: a semicolon (A, B, C) or period (D) must be followed by an independent clause, but the text after the blank is only a "since" clause, so no choice is correct; the script's duplicate_choice is false (A and B differ in capitalization) and was dropped, and the likely intended answer is "surface, however,".
- **R&W M1 #24 (csv 2982)**: broken. Broken: key B contradicts the notes by reversing cause and effect, but the student's goal is missing from the stem, so the correct choice cannot be proven; D is the only choice that combines the notes into the rings' proposed origin and is the likely intended key once the goal is restored.
- **R&W M1 #25 (csv 2983)**: key_wrong. Key A → D. Key A names only one paper and invents a founder, so it cannot emphasize a geographic similarity; D is the only choice stating both papers were based in New York (duplicate missing_info issue dropped).
- **R&W M2 #2 (csv 2987)**: key_wrong. Key C → B. "Such ______" refers back to the critics' praise, which is acclaim (B); impartiality contradicts the text, so the key C is wrong.
- **R&W M2 #6 (csv 2991)**: key_wrong. Key D → A. Both texts state the barriers separated the root systems (A), while D contradicts both texts' point that the barrier must let fungal strands through, so the key D is wrong (duplicate grammar/typo issue merged).
- **R&W M2 #9 (csv 2994)**: broken. The table is cropped to two of at least four studies and the student's claim is absent, so the question cannot be answered as printed (third issue dropped as a duplicate of the other two).
- **R&W M2 #10 (csv 2995)**: broken. Broken: the keyed choice A states an elevation (7,742 m) that contradicts the table (7,495 m), the passage has no blank to complete, and the stem and other choices are garbled; the intended answer is A once its number is corrected. Duplicate issues were merged.
- **R&W M2 #13 (csv 2998)**: broken. Broken: the passage holding the statement to complete is missing, and the key C ("equal") contradicts the graph's P1 values (about 0.58 vs 0.14), so no answer can be chosen as printed; the bank explanation belongs to a different question. The duplicate content-level missing_info issue was dropped.
- **R&W M2 #21 (csv 3006)**: broken. Broken: the correct form "nation Portugal." (restrictive appositive, no punctuation) appears as both B and D, so the question has two identical right answers; the original text of one choice is unknown. The three duplicate_choice issues were merged into one.

## Yellow

- transcription medium: 7
- solver medium: 7
- content: missing_info: 2
- content: typo: 1
- solver disagrees with the key: 1
- solver low: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 10, with the final key on 7; confidence high 86, medium 4, low 8.
- solve_b (sonnet): disagrees with the bank key on 11, with the final key on 8; confidence high 82, medium 11, low 5.
- Both disagree with the bank key: 9 (R&W M1 #17 (csv 2975); R&W M1 #18 (csv 2976); R&W M1 #24 (csv 2982); R&W M1 #25 (csv 2983); R&W M2 #2 (csv 2987); R&W M2 #6 (csv 2991); R&W M2 #10 (csv 2995); R&W M2 #13 (csv 2998); R&W M2 #21 (csv 3006)).
- The two solvers disagree with each other: 3.

## Transcription

- Confidence: high 86, medium 10, low 2.
- Question and choice images: 123; kept as figures 8 (geometry 3, graph 3, scatterplot 1, chart 1), the rest turned into text.
- Upscaled for the models: 123.

## Explanations

- Bank explanation: usable 64, minor_issue 18, wrong 10, mismatch 4, missing 2.
- Final: drafted 56, kept from the bank 42.

## Usage

| Step | Model | Agents | Tokens | Est. API cost |
|---|---|---:|---:|---:|
| transcribe | sonnet | 10 | 812,371 | $2.27 |
| adjudicate | opus | 6 | 520,092 | $2.91 |
| **Subagents** | | 16 | **1,332,463** | **$5.19** |

Per question ≈ 13,596 tokens, ≈ $0.053 at API list prices (90/10 input/output split assumed; the main session is not included).
