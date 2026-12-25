# DAY82 report

Source: `621561.pdf`, 2025 June US-C (72 pages). 98 of 98 slots filled (27 + 27 Reading and Writing, 22 + 22 Math).

| | green | yellow | red |
|---|---:|---:|---:|
| First review | 91 | 2 | 5 |
| Final | 71 | 27 | 0 |

Every yellow item carries a complete `fix` with no pending change, so it can be approved in bulk. Nothing here has been imported or approved.

## Answers

Partner key confirmed on 40 items.
No usable printed key, answer AI-derived and never partner-verified: english-m1-03, english-m1-04, english-m1-05, english-m1-06, english-m1-07, english-m1-08, english-m1-09, english-m1-10, english-m1-11, english-m1-13, english-m1-15, english-m1-16, english-m1-18, english-m1-19, english-m1-20, english-m1-21, english-m1-22, english-m1-26, english-m2-01, english-m2-03, english-m2-04, english-m2-05, english-m2-06, english-m2-09, english-m2-10, english-m2-11, english-m2-12, english-m2-13, english-m2-15, english-m2-19, english-m2-20, english-m2-21, english-m2-24, english-m2-25, english-m2-26, english-m2-27.

Partner key rejected (printed → final):

- math-m1-17: A → B. Key A comes from a sign error (81 - 7 instead of 81 + 7); the correct expression is B.
- math-m2-19: D → C. Key D is wrong because the table lists every value; both medians are 5, so C is correct.
- math-m2-20: C → D. Key C is the length of leg EF; the question asks for hypotenuse DE, which is 106, choice D.

## Source gaps

- The key page has Math only for this test (US-C); the Reading and Writing part is blank. All 54 Reading and Writing answers are AI-derived and never partner-verified.
- The choices of Reading and Writing and of Math module 1 are printed without letters; they were lettered A to D from top to bottom.
- math-m2-15: the key prints the value 54; the question has four choices, and 54 is choice A.

## Duplicates replaced (19)

- english-m1-01 repeated DAY35/english-m2-01: Identical text and question; near-identical answer choices; same correct answer (Regard). Text match 100%..
- english-m1-02 repeated DAY57/english-m2-02: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (subdued). Text match 94%..
- english-m1-12 repeated DAY46/english-m1-14: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; equivalent correct answer (In *The Sound and the Fury*, which is widely recognized as a literary ). Text match 92%..
- english-m1-14 repeated DAY25/english-m2-15: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; equivalent correct answer (a person’s mode of living likely doesn’t have a large influence on tha). Text match 89%..
- english-m1-17 repeated DAY35/english-m1-15: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; equivalent correct answer (lawmakers designated the state’s). Text match 69%..
- english-m1-23 repeated DAY1/english-m2-23: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; partly different distractors; equivalent correct answer (The dinosaur fossil specimens Jane and Big Mike are both members of th). Text match 86%..
- english-m1-24 repeated DAY61/english-m1-24: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; partly different distractors; same correct answer (An epistolary novel is a novel written primarily as a series of fictio). Text match 87%..
- english-m1-25 repeated DAY35/english-m1-25: Same text and question with damaged or reworded characters; near-identical answer choices; equivalent correct answer (In an exploration of various skeptics’ takes on the concept of nostalg). Text match 96%..
- english-m1-27 repeated DAY62/english-m2-26: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; partly different distractors; equivalent correct answer (Magnesium’s emission spectrum includes the 517.2 nm wavelength, which ). Text match 94%..
- english-m2-02 repeated DAY11/english-m1-04: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (heterogeneous). Text match 87%..
- english-m2-07 repeated DAY54/english-m1-07: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; near-identical answer choices; equivalent correct answer (It presents some specific words in Tunica, describes the general lingu). Text match 85%..
- english-m2-08 repeated DAY40/english-m2-04: Same text and question with damaged or reworded characters; near-identical answer choices; same correct answer (It describes a characteristic of the Aubrey/Maturin novels and summari). Text match 97%..
- english-m2-14 repeated DAY37/english-m2-14: Same text and question with damaged or reworded characters; near-identical answer choices; equivalent correct answer (participants favored the dogs in images 3 and 8, which they rated as l). Text match 97%..
- english-m2-16 repeated DAY40/english-m2-13: Same text and question with damaged or reworded characters; near-identical answer choices; same correct answer (dependency on only a single host species may confer on parasites some ). Text match 95%..
- english-m2-17 repeated DAY48/english-m1-18: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (are). Text match 91%..
- english-m2-18 repeated DAY48/english-m1-21: Same text and question with damaged or reworded characters; same answer choices; same correct answer (classified). Text match 96%..
- english-m2-22 repeated DAY62/english-m2-25: Same text and question with damaged or reworded characters; same answer choices; same correct answer (Thus,). Text match 96%..
- english-m2-23 repeated DAY37/english-m1-24: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; equivalent correct answer (admittedly,). Text match 97%..
- math-m2-21 repeated DAY43/math-m2-19: Identical problem with the same numbers; same correct answer (9216). Text match 100%..

The replacements are original AI-written questions. Items that share only a passage or a problem type with an older test, with other numbers or another task, were kept; `overlap.csv` lists the closest matches of every slot.

## Figures redrawn (4 on 4 questions)

math-m1-05, math-m1-09, math-m1-12, math-m1-14

Editable SVGs: `evidence/DAY82/svg/`.

## Checks

```
$ python3 parallel.py inventory
Kit hashes OK
exit 0

$ python3 parallel.py screen DAY63 DAY64 DAY65 DAY66 DAY67 DAY68 DAY69 DAY70 DAY71 DAY72 DAY73 DAY74 DAY75 DAY76 DAY77 DAY78 DAY79 DAY80 DAY81 DAY82
DAY63 overlap.csv ready
DAY64 overlap.csv ready
DAY65 overlap.csv ready
DAY66 overlap.csv ready
DAY67 overlap.csv ready
DAY68 overlap.csv ready
DAY69 overlap.csv ready
DAY70 overlap.csv ready
DAY71 overlap.csv ready
DAY72 overlap.csv ready
DAY73 overlap.csv ready
DAY74 overlap.csv ready
DAY75 overlap.csv ready
DAY76 overlap.csv ready
DAY77 overlap.csv ready
DAY78 overlap.csv ready
DAY79 overlap.csv ready
DAY80 overlap.csv ready
DAY81 overlap.csv ready
DAY82 overlap.csv ready
exit 0

$ python3 tools/review.py check DAY82
98 questions: green 71, yellow 27, red 0 | key_correct 98
check: ok (DAY82/questions.jsonl)
exit 0

$ python3 parallel.py verify DAY82
DAY82 Counter({'green': 71, 'yellow': 27})
exit 0

makonbook-api bulk dry run (bulk_test.go.txt): PENDING FOR INTEGRATION, no authorized makonbook-api checkout in this session.
```

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **R&W M1 #1 (csv 621561001)** (yellow, invented, high): Replaced: duplicated DAY35/english-m2-01. New question on a whistle maker (original fiction).
- **R&W M1 #2 (csv 621561002)** (yellow, invented, high): Replaced: duplicated DAY57/english-m2-02. New question on pocket atlases.
- **R&W M1 #5 (csv 621561005)** (yellow, corrected, high): Completed the cut-off words "narrator" in choice A and "respect" in choice B.
- **R&W M1 #12 (csv 621561012)** (yellow, invented, high): Replaced: duplicated DAY46/english-m1-14. The new question is an evidence item on a botanical hall.
- **R&W M1 #14 (csv 621561014)** (yellow, invented, high): Replaced: duplicated DAY25/english-m2-15. The new question is an inference item on leaf drop in a shrub.
- **R&W M1 #16 (csv 621561016)** (green, corrected, high): Completed the cut-off word "with" in choice A.
- **R&W M1 #17 (csv 621561017)** (yellow, invented, high): Replaced: duplicated DAY35/english-m1-15. The new question is plural and possessive nouns.
- **R&W M1 #23 (csv 621561023)** (yellow, invented, high): Replaced: duplicated DAY1/english-m2-23. New question on two pangolin species.
- **R&W M1 #24 (csv 621561024)** (yellow, invented, high): Replaced: duplicated DAY61/english-m1-24. New question on film sound effects.
- **R&W M1 #25 (csv 621561025)** (yellow, invented, high): Replaced: duplicated DAY35/english-m1-25. New question on balconies in Georgia (the country).
- **R&W M1 #27 (csv 621561027)** (yellow, invented, high): Replaced: duplicated DAY62/english-m2-26. New question on the Great Salt Lake.
- **R&W M2 #1 (csv 621561028)** (yellow, no change, high): The question is clear as printed; the bank had no key, and the review's key A (hamper) is right.
- **R&W M2 #2 (csv 621561029)** (yellow, invented, high): Replaced: duplicated DAY11/english-m1-04. New question on shadows in photography.
- **R&W M2 #7 (csv 621561034)** (yellow, invented, high): Replaced: duplicated DAY54/english-m1-07. New question on how whistles trill.
- **R&W M2 #8 (csv 621561035)** (yellow, invented, high): Replaced: duplicated DAY40/english-m2-04. New question on fill flash and shadows.
- **R&W M2 #14 (csv 621561041)** (yellow, invented, high): Replaced: duplicated DAY37/english-m2-14. New question on brine shrimp in salt ponds (generic invented data).
- **R&W M2 #15 (csv 621561042)** (green, no change, high): Kept as printed: "reed buntings" is only an example of birds in choice A and does not affect the answer.
- **R&W M2 #16 (csv 621561043)** (yellow, invented, high): Replaced: duplicated DAY40/english-m2-13. New question on pangolin surveys (generic invented data).
- **R&W M2 #17 (csv 621561044)** (yellow, invented, high): Replaced: duplicated DAY48/english-m1-18.
- **R&W M2 #18 (csv 621561045)** (yellow, invented, high): Replaced: duplicated DAY48/english-m1-21.
- **R&W M2 #20 (csv 621561047)** (yellow, corrected, high): Corrected the reversed science: blueshifts indicate shorter wavelengths and redshifts longer ones.
- **R&W M2 #22 (csv 621561049)** (yellow, invented, high): Replaced: duplicated DAY62/english-m2-25.
- **R&W M2 #23 (csv 621561050)** (yellow, corrected, invented, high): Replaced: duplicated DAY37/english-m1-24. The new question is a transition of concession. Choice D was changed from “as a result,” to “similarly,” because the first version was also defensible.
- **R&W M2 #24 (csv 621561051)** (yellow, no change, high): No change needed: the text matches the scan and the key set by the review, B, is supported.
- **R&W M2 #26 (csv 621561053)** (green, corrected, high): Restored the missing accent in the title "¡Será toda nuestra!" in the notes and in choice C.
- **Math M1 #4 (csv 621561058)** (yellow, restored, high): Restored the parentheses that choice B had lost.
- **Math M1 #5 (csv 621561059)** (green, redrawn, high): Redrew the triangle as a clean SVG; the text is unchanged.
- **Math M1 #9 (csv 621561063)** (green, redrawn, high): Redrew the parallel-lines figure as a clean SVG; the text is unchanged.
- **Math M1 #12 (csv 621561066)** (green, redrawn, high): Redrew the graph as a clean SVG; the text is unchanged.
- **Math M1 #14 (csv 621561068)** (green, redrawn, high): Redrew the scatterplot as a clean SVG; the text is unchanged.
- **Math M1 #17 (csv 621561071)** (yellow, no change, high): No change needed: the text matches the scan and the key corrected by the review, B, is right.
- **Math M2 #19 (csv 621561095)** (yellow, no change, high): No change needed: the text matches the scan and the key corrected by the review, C, is right.
- **Math M2 #20 (csv 621561096)** (yellow, no change, high): No change needed: the text matches the scan and the key corrected by the review, D, is right.
- **Math M2 #21 (csv 621561097)** (yellow, invented, high): Replaced: duplicated DAY43/math-m2-19.
