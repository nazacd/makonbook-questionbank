# DAY48 AI review

Test ids DAY48: 98 questions. Models: transcribe sonnet, solve_a opus, solve_b sonnet, explain sonnet, adjudicate opus, fix opus.

## Counts

| Subject | green | yellow | red | total |
|---|---:|---:|---:|---:|
| R&W | 39 | 9 | 6 | 54 |
| Math | 38 | 4 | 2 | 44 |
| **Total** | **77** | **13** | **8** | **98** |

Verdicts: key_correct 90, key_wrong 4, broken 4. Adjudicated: 26.

## Red: a teacher decides before publishing

- **Math M1 #9 (csv 2107)**: key_wrong. Key D → C. Key D is wrong: its parabola opens downward while the graph's opens upward through (4, 7); only C (y = 7/16 x^2, y = 7/4 x) fits, as both solvers found.
- **Math M2 #20 (csv 2139)**: broken. Broken: with BD = 1/4 BC, similar triangles BED and CFD give CF = 24, which is not a choice; the keyed 32 would require BD = 1/4 of DC (i.e. BD = 1/5 BC), so a teacher must decide whether to change the stem or a choice.
- **R&W M1 #4 (csv 2643)**: key_wrong. Key D → B. Key D "insurmountable" contradicts the sentence's contrast with "has become nearly impossible"; only B "feasible" works, and even the bank explanation calls the past task "feasible."
- **R&W M1 #25 (csv 2684)**: broken. Broken: the keyed choice B names "Euramerica", which is absent from the notes, so as printed no choice uses the notes' information to show the order in which the supercontinents formed; changing it to Pangaea makes B the clear answer.
- **R&W M2 #7 (csv 2752)**: broken. The transcription matches the bank, but the bank's own passage and all four choices are garbled beyond reliable reading; B is the likely intended key (both solvers, low confidence) yet the question needs its text restored, so it is broken; the three issues_so_far were merged into two (duplicates dropped).
- **R&W M2 #14 (csv 2759)**: broken. As printed, the stray ".”" after the blank and the capitalized "In 2011" make D look right and the key A wrong, so the passage is defective; restoring "______ in 2011" (lowercase, no stray punctuation) makes the semicolon in A the only correct choice.
- **R&W M2 #21 (csv 2766)**: key_wrong. Key B → D. The key B is wrong: the second sentence confirms the first ("did just that"), so "Indeed" (D) is the only logical transition, as both solvers found with high confidence.
- **R&W M2 #27 (csv 2825)**: key_wrong. Key C → A. Key C is wrong because it says the formula overrepresents more populated districts, contradicting the notes; A is the only choice that accurately uses the notes to refute the claim, and the duplicate Choice D typo issues were merged into one.

## Yellow

- solver medium: 9
- transcription medium: 4
- content: typo: 4
- content: choice_formatting: 1
- content: grammar: 1

## Solvers

- solve_a (opus): disagrees with the bank key on 6, with the final key on 2; confidence high 93, medium 4, low 1.
- solve_b (sonnet): disagrees with the bank key on 7, with the final key on 3; confidence high 88, medium 9, low 1.
- Both disagree with the bank key: 6 (Math M1 #9 (csv 2107); Math M2 #20 (csv 2139); R&W M1 #4 (csv 2643); R&W M2 #14 (csv 2759); R&W M2 #21 (csv 2766); R&W M2 #27 (csv 2825)).
- The two solvers disagree with each other: 1.

## Transcription

- Confidence: high 93, medium 5, low 0.
- Question and choice images: 72; kept as figures 6 (graph 4, geometry 2), the rest turned into text.
- Upscaled for the models: 71.

## Explanations

- Bank explanation: usable 65, minor_issue 17, wrong 7, mismatch 0, missing 9.
- Final: drafted 52, kept from the bank 46.

## Usage

| Step | Model | Agents | Tokens | Est. API cost |
|---|---|---:|---:|---:|
| transcribe | sonnet | 10 | 790,103 | $2.21 |
| adjudicate | opus | 5 | 422,910 | $2.37 |
| **Subagents** | | 15 | **1,213,013** | **$4.58** |

Per question ≈ 12,377 tokens, ≈ $0.047 at API list prices (90/10 input/output split assumed; the main session is not included).

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **Math M1 #9 (csv 2107)** (red, corrected, high): Set the key to C per the review: the graph's parabola opens upward through (4, 7) and (-4, 7) and the line passes through (0, 0) and (8, 14), which only C fits; the explanation already argues for C.
- **Math M1 #12 (csv 2110)** (yellow, no change, high): No change: the text matches the original screenshot exactly and key C is correct.
- **Math M1 #19 (csv 2117)** (yellow, no change, high): No change: the choices match the original choice images and sin 18π is standard notation for sin(18π).
- **Math M1 #21 (csv 2119)** (yellow, no change, high): No change: the stem matches the original screenshot and key D is correct; choice B's unusual form (-27r/7r) is still a distinct wrong value.
- **Math M2 #14 (csv 2133)** (yellow, no change, high): No change: the stem we hold already has the I and II labels written correctly (identical to the review's proposed fix), and key D is correct.
- **Math M2 #20 (csv 2139)** (red, corrected, invented, high): With BD = 1/4 of BC the answer is 24 (not a choice), so the stem now says BD is 1/4 of DC, which makes the key 32 correct; also removed the stray 'x`', formatted DF as math, and rewrote the explanation.
- **R&W M1 #4 (csv 2643)** (red, corrected, high): The bank key D 'insurmountable' contradicts the contrast with 'has become nearly impossible', so the key is set to B 'feasible' and the explanation is written for B; the passage matches the original screenshot.
- **R&W M1 #9 (csv 2647)** (yellow, corrected, high): Restored the dropped opening article 'A' in choice B, as the bank explanation quotes it.
- **R&W M1 #22 (csv 2681)** (yellow, corrected, high): Added the missing semicolon before the blank so the transition joins two independent clauses correctly; the current explanation already describes the cause-and-effect correctly.
- **R&W M1 #24 (csv 2683)** (yellow, corrected, high): Restored the dropped opening word 'A' in choice A, as the bank explanation shows; the notes match the original screenshot.
- **R&W M1 #25 (csv 2684)** (red, corrected, restored, high): Fixed "most of all" to "most or all" in the notes and choice A, and changed "Euramerica" (absent from the notes) to "Pangaea" in key B so it uses the notes' information.
- **R&W M2 #1 (csv 2694)** (yellow, no change, high): No change needed: the solver was only moderately sure, but the text is clean and "popular" is the one word that fits the commonly used password "12345678".
- **R&W M2 #2 (csv 2702)** (yellow, restored, high): Restored the garbled "Anne Carson collects Frost" to "Anne Carson's collection *Float*" (Carson's genre-mixing book); the awkward but understandable "set in their own key forms" phrasing was left as in the bank.
- **R&W M2 #6 (csv 2751)** (yellow, corrected, high): Corrected "the vision that art presents" to "the vision that it presents" in choice A, since "it" refers to the scholarship, as in choices C and D.
- **R&W M2 #7 (csv 2752)** (red, restored, invented, medium): The bank's passage and all four choices were garbled; I restored "obedience to law" in the passage and rebuilt each choice from the passages of Aristotle's Politics (Book V) the garbled text clearly paraphrases, keeping B as the key; teachers should compare the rebuilt choices with the official source if available.
- **R&W M2 #9 (csv 2754)** (yellow, corrected, high): Changed "question" to "statement" in the stem because all four choices are statements, and corrected the hormone's name to "insulin-like growth factor 1".
- **R&W M2 #10 (csv 2755)** (yellow, no change, high): No change needed: the solver was only moderately confident, but the question is clear and key A is the only finding that ties language discrimination to amount of exposure (age).
- **R&W M2 #14 (csv 2759)** (red, corrected, high): Removed the stray ".”" and capital "In" after the blank (which made D look right) and restored the missing opening quotation mark before "through," so the semicolon in A is the only correct choice.
- **R&W M2 #21 (csv 2766)** (red, corrected, high): Changed the key from B to D per the review's key_wrong verdict and wrote a new explanation supporting D.
- **R&W M2 #26 (csv 2770)** (yellow, corrected, high): Restored the dropped "A" at the start of choice B and italicized the boat names in choice A to match the notes.
- **R&W M2 #27 (csv 2825)** (red, restored, high): Restored the dropped article "A" at the start of choice D; the key is already A (the review's corrected key), so it is unchanged, and the existing explanation already supports A.
