# DAY92 report

Source: `621501.pdf`, 2025 Dec Int-B (98 pages). 98 of 98 slots filled (27 + 27 Reading and Writing, 22 + 22 Math).

This PDF is listed as DAY69 in `catalog.csv`. DAY69 already holds an original practice test, so this set was made as DAY92. `parallel.py` was run through `evidence/DAY92/tools/par.py`, which only extends its DAY range; the shared script is unchanged.

| | green | yellow | red |
|---|---:|---:|---:|
| First review | 73 | 11 | 14 |
| Final | 59 | 39 | 0 |

Every yellow item carries a complete `fix` with no pending change, so it can be approved in bulk. Nothing here has been imported or approved.

## Answers

The PDF has no answer key. All 98 answers are **AI-derived, never partner-verified**: two blind solves and a separate explanation pass, with an adjudicator on every disagreement or flag.

## Damaged items replaced (5)

Their text cannot be restored from the source, so the slots hold new AI-written questions: english-m1-11, english-m1-12, english-m2-06, english-m2-14, math-m2-16.

## Source gaps

- The PDF has no answer key. All 98 answers are AI-derived (two blind solves, explanation check and adjudication) and never partner-verified.
- The filled choices and typed values on the screenshots are a test taker's marks. They were not transcribed, not shown to the solvers and not used as a key.
- Only one version of Reading and Writing module 2 (the easier one) is in the PDF.
- Cut off at the edge of the screen: english-m1-11, -12 and english-m2-14 (end of the text), english-m1-14, english-m2-06, math-m1-05, math-m1-21 (choices), math-m1-05 (top of the scatterplot). Faded beyond reading: parts of english-m1-17, math-m1-01, math-m2-16 and math-m2-19.
- Choices of math-m1-14, math-m1-18 and math-m2-10 are badly faded. They were read again on the enlarged scan; the unreadable parts, all in wrong choices except the exponent of math-m1-18 choice C, are reconstructions.

## Duplicates replaced (15)

- english-m1-01 repeated DAY27/english-m1-02: Identical text and question; partly different distractors; same correct answer (Examined). Text match 100%.
- english-m1-06 repeated DAY91/english-m1-14: Same text and question with damaged or reworded characters; same answer choices; same correct answer (They illustrate the changeable nature of the fishing grounds where Ah ). Text match 98%.
- english-m1-18 repeated DAY89/english-m1-17: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (her favorite book was.). Text match 84%.
- english-m1-24 repeated DAY31/english-m2-23: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; near-identical answer choices; same correct answer (Far from boring, slow TV programs can provide a “visceral kind of armc). Text match 91%.
- english-m1-25 repeated DAY89/english-m2-26: Same text and question with damaged or reworded characters; near-identical answer choices; same correct answer (*Ephydra cinerea* and *Nodularia* are different types of organisms: *E). Text match 96%.
- english-m2-02 repeated DAY89/english-m1-02: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (convened). Text match 86%.
- english-m2-08 repeated DAY90/english-m2-09: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; near-identical answer choices; same correct answer (Contrary to long-held beliefs, primates aren’t the only animals to use). Text match 77%.
- english-m2-11 repeated DAY89/english-m1-05: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (Most museums don’t allow visitors to get very close to the works of ar). Text match 88%.
- english-m2-17 repeated DAY89/english-m2-16: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (is). Text match 88%.
- english-m2-18 repeated DAY57/english-m2-16: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; partly different distractors; same correct answer (comes). Text match 95%.
- english-m2-19 repeated DAY89/english-m1-20: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (it). Text match 92%.
- english-m2-20 repeated DAY92/english-m1-19: Same text and question with damaged or reworded characters; same answer choices; same correct answer (vary). Text match 95%.
- english-m2-21 repeated DAY85/english-m2-20: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (that is,). Text match 90%.
- english-m2-22 repeated DAY89/english-m2-20: Identical text and question; same answer choices; same correct answer (Still,). Text match 99%.
- english-m2-24 repeated DAY89/english-m2-24: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; partly different distractors; same correct answer (The Vistula River in Europe is 1,213 kilometers long.). Text match 90%.

The replacements are original AI-written questions. Items that share only a passage or a problem type with an older test, with other numbers or another task, were kept; `overlap.csv` lists the closest matches of every slot.

## Figures redrawn (1 on 1 questions)

math-m1-05

Editable SVGs: `evidence/DAY92/svg/`.

## Checks

```
$ python3 parallel.py inventory
Kit hashes OK
exit 0

$ python3 evidence/DAY92/tools/par.py screen DAY63 DAY64 DAY65 DAY66 DAY67 DAY68 DAY69 DAY70 DAY71 DAY72 DAY73 DAY74 DAY75 DAY76 DAY77 DAY78 DAY79 DAY80 DAY81 DAY82 DAY83 DAY84 DAY85 DAY86 DAY87 DAY88 DAY89 DAY90 DAY91 DAY92
DAY92 overlap.csv ready
exit 0

$ python3 tools/review.py check DAY92
98 questions: green 59, yellow 39, red 0 | key_correct 98
check: ok (DAY92/questions.jsonl)
exit 0

$ python3 evidence/DAY92/tools/par.py verify DAY92
DAY92 Counter({'green': 59, 'yellow': 39})
exit 0

makonbook-api bulk dry run (bulk_test.go.txt): PENDING FOR INTEGRATION, no authorized makonbook-api checkout in this session.
```

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **R&W M1 #1 (csv 621501001)** (yellow, invented, high): Replaced: duplicated DAY27/english-m1-02. New text and choices written for the same skill and difficulty.
- **R&W M1 #6 (csv 621501006)** (yellow, invented, high): Replaced: duplicated DAY91/english-m1-14. New text and choices written for the same skill and difficulty.
- **R&W M1 #10 (csv 621501010)** (yellow, no change, high): No change needed: the half-cut first line is legible and is transcribed in full, and the question is complete.
- **R&W M1 #11 (csv 621501011)** (yellow, invented, high): Replaced: the source item is damaged (the end of the passage and the blank are cut off). New text and choices written for the same skill and difficulty.
- **R&W M1 #12 (csv 621501012)** (yellow, invented, high): Replaced: the source item is damaged (the end of the passage with the statement to complete is cut off, and there is no key). New text and choices written for the same skill and difficulty.
- **R&W M1 #14 (csv 621501014)** (yellow, invented, high): Choice D was reconstructed because the source cuts it off; the passage, stem and choices A to C are as printed.
- **R&W M1 #17 (csv 621501017)** (yellow, corrected, high): The punctuation marks in choices A, C and D were reconstructed because they are smudged in the source.
- **R&W M1 #18 (csv 621501018)** (yellow, invented, high): Replaced: duplicated DAY89/english-m1-17. New text and choices written for the same skill and difficulty.
- **R&W M1 #20 (csv 621501020)** (yellow, corrected, high): The letter b in “bvii6” was replaced by the flat sign it stands for; the faded period in choice D is already restored. Changed “replace … for” to the standard “substitute … for”, matching the wording of the sentence before it.
- **R&W M1 #24 (csv 621501024)** (yellow, invented, high): Replaced: duplicated DAY31/english-m2-23. New text and choices written for the same skill and difficulty.
- **R&W M1 #25 (csv 621501025)** (yellow, invented, high): Replaced: duplicated DAY89/english-m2-26. New text and choices written for the same skill and difficulty.
- **R&W M2 #2 (csv 621501029)** (yellow, invented, high): Replaced: duplicated DAY89/english-m1-02. New text and choices written for the same skill and difficulty.
- **R&W M2 #6 (csv 621501033)** (yellow, invented, high): Replaced: the source item is damaged (the end of Text 2 and all of choice D are cut off, and there is no key). New text and choices written for the same skill and difficulty.
- **R&W M2 #8 (csv 621501035)** (yellow, invented, high): Replaced: duplicated DAY90/english-m2-09. New text and choices written for the same skill and difficulty.
- **R&W M2 #10 (csv 621501037)** (green, corrected, high): Added the missing final period to choice B.
- **R&W M2 #11 (csv 621501038)** (yellow, invented, high): Replaced: duplicated DAY89/english-m1-05. New text and choices written for the same skill and difficulty.
- **R&W M2 #14 (csv 621501041)** (yellow, invented, high): Replaced: the source item is damaged (the end of the passage with the blank is cut off, and there is no key). New text and choices written for the same skill and difficulty.
- **R&W M2 #17 (csv 621501044)** (yellow, invented, high): Replaced: duplicated DAY89/english-m2-16. New text and choices written for the same skill and difficulty.
- **R&W M2 #18 (csv 621501045)** (yellow, invented, high): Replaced: duplicated DAY57/english-m2-16. New text and choices written for the same skill and difficulty.
- **R&W M2 #19 (csv 621501046)** (yellow, invented, high): Replaced: duplicated DAY89/english-m1-20. New text and choices written for the same skill and difficulty.
- **R&W M2 #20 (csv 621501047)** (yellow, invented, high): Replaced: duplicated DAY92/english-m1-19. New text on how a sail works, testing a possessive pronoun.
- **R&W M2 #21 (csv 621501048)** (yellow, invented, high): Replaced: duplicated DAY85/english-m2-20. New text on eel reproduction with a cause-and-effect transition.
- **R&W M2 #22 (csv 621501049)** (yellow, invented, high): Replaced: duplicated DAY89/english-m2-20. New text contrasting two orders of building a wooden ship.
- **R&W M2 #24 (csv 621501051)** (yellow, invented, high): Replaced: duplicated DAY89/english-m2-24. New notes on a sail loft in an invented town, with a different goal.
- **Math M1 #1 (csv 621501055)** (yellow, corrected, medium): The numerator, almost invisible in the scan, was reconstructed as 8 from its remaining fragments and the working answer 4 (a grid-in has no choices to compare); the faded x in the denominator was also restored.
- **Math M1 #5 (csv 621501059)** (yellow, invented, redrawn, high): Reconstructed: the cut-off top of the scatterplot, redrawn from the six data points listed in the scan (y-axis extended to 300), and the missing choices C and D, which are new wrong answers of the same form.
- **Math M1 #7 (csv 621501061)** (yellow, no change, high): No change needed: only the degree symbols were faded in the scan, and our version already has them.
- **Math M1 #14 (csv 621501068)** (yellow, restored, high): No change needed: the enlarged scan agrees with our reading of the faded choices, and all four are different and well typeset. The choices are faded in the source. A second reading of the enlarged scan gives these four fractions; the root 33 in B and D and their denominators are reconstructed from fragments.
- **Math M1 #18 (csv 621501072)** (yellow, restored, high): No change needed: the enlarged scan agrees with our reading of the faded exponents, and all four choices are different and well typeset. The exponents of the choices are faded in the source. A second reading of the enlarged scan gives x/3, −x, x/3 and 3x; the first three are reconstructed from fragments.
- **Math M1 #20 (csv 621501074)** (yellow, no change, high): No change needed: the faded parts are read correctly, as the product matches exactly.
- **Math M1 #21 (csv 621501075)** (yellow, invented, high): Choice D, cut off in the source, was reconstructed as a new wrong table whose y-values are all too large.
- **Math M1 #22 (csv 621501076)** (yellow, no change, high): No change needed: the faded characters are read correctly.
- **Math M2 #4 (csv 621501080)** (yellow, no change, high): No change needed: the faded denominators π are already restored.
- **Math M2 #10 (csv 621501086)** (yellow, restored, high): No change needed: the enlarged scan agrees with our reading of the faded choices, and all four are different and well typeset. The choices are faded in the source. A second reading of the enlarged scan supports B, C and D; choice A, a wrong answer, is reconstructed as (x − 9)/3.
- **Math M2 #12 (csv 621501088)** (yellow, no change, high): No change needed: the faded exponent is x, as in our version.
- **Math M2 #13 (csv 621501089)** (yellow, no change, high): No change needed: the text and choices are complete and clear.
- **Math M2 #16 (csv 621501092)** (yellow, invented, high): Replaced: the source item is damaged (the exponent that decides the answer is almost completely faded). New quadratic question about snow caught by an avalanche fence.
- **Math M2 #19 (csv 621501095)** (yellow, corrected, high): Choice D, blank in the scan, was reconstructed as 4/3, the value of tan Z; the explanation was updated.
- **Math M2 #21 (csv 621501097)** (yellow, no change, high): No change needed: the faded minus sign in choice A is already restored.
- **Math M2 #22 (csv 621501098)** (yellow, corrected, high): Added the missing segment bar over BD, to match the other segments.
