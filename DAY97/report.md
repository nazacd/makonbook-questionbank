# DAY97 report

Source: `621551.pdf`, 2025 March US-B (98 pages). 98 of 98 slots filled (27 + 27 Reading and Writing, 22 + 22 Math).

The source of this DAY is set in `evidence/DAY94-100/tools/sources.json`. `parallel.py` was run through `evidence/DAY94-100/tools/par94.py`, which only adds that lookup and extends the DAY range in memory; the shared script is unchanged.

| | green | yellow | red |
|---|---:|---:|---:|
| First review | 86 | 7 | 5 |
| Final | 69 | 29 | 0 |

Every yellow item carries a complete `fix` with no pending change, so it can be approved in bulk. Nothing here has been imported or approved.

## Answers

The PDF has no answer key. All 98 answers are **AI-derived, never partner-verified**: two blind solves and a separate explanation pass, with an adjudicator on every disagreement or flag.

## Damaged items replaced (1)

Their text cannot be restored from the source, so the slots hold new AI-written questions: math-m1-17.

## Source gaps

- The PDF has no answer key. All answers are AI-derived (two blind solves, explanation check and adjudication) and never partner-verified.
- Outlined choices on the screens are a test taker's marks. They were cut out of the crops for the blind solvers, not transcribed and not used as a key.
- Not in the PDF: math-m1-05 and one of math-m1-13 / math-m1-14 (one page carries no number and was placed at 13). Original questions were written for math-m1-05 and math-m1-14.
- math-m1-17: the question text and most of the choice graphs are not in the PDF; an original question was written for the slot.
- english-m1-10 and math-m1-13: the top of the graph is cut off and was restored.

## Duplicates replaced (18)

- english-m1-03 repeated DAY40/english-m1-04: Same text and question with damaged or reworded characters; other or partly different choices; the correct answer is worded or valued differently: here (support). Text match 97%.
- english-m1-05 repeated DAY80/english-m2-06: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (To present information about two institutions, including each institut). Text match 75%.
- english-m1-09 repeated DAY49/english-m1-10: Identical text and question; same answer choices; same correct answer (The narrator perceives a parallel between the shift from the urban env). Text match 100%.
- english-m1-11 repeated DAY86/english-m1-12: Identical text and question; same answer choices; same correct answer (striated rockskipper in January and April of 2001.). Text match 100%.
- english-m1-15 repeated DAY23/english-m2-21: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (they). Text match 72%.
- english-m1-19 repeated DAY80/english-m2-17: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (constitutions’ lengths,). Text match 95%.
- english-m1-21 repeated DAY58/english-m2-22: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; near-identical answer choices; the correct answer is worded or valued differently: here (Often,). Text match 93%.
- english-m1-26 repeated DAY25/english-m1-23: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; near-identical answer choices; the correct answer is worded or valued differently: here (Judeth Insel and David Davidson both lent their musical talents to alb). Text match 94%.
- english-m2-01 repeated DAY43/english-m2-01: Identical text and question; same answer choices; same correct answer (mitigate). Text match 100%.
- english-m2-06 repeated DAY7/english-m2-05: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; near-identical answer choices; same correct answer (To describe a characteristic of the Aubrey/Maturin novels and offer tw). Text match 92%.
- english-m2-11 repeated DAY40/english-m2-10: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; near-identical answer choices; the correct answer is worded or valued differently: here (P1's and P2's ratings for impressionist paintings would differ from on). Text match 88%.
- english-m2-13 repeated DAY10/english-m2-12: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; other or partly different choices; the correct answer is worded or valued differently: here (The rate of WC-NP uptake in *A. aquaticus* differs from the rate of WC). Text match 88%.
- english-m2-24 repeated DAY80/english-m2-23: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (likewise,). Text match 76%.
- english-m2-25 repeated DAY3/english-m1-26: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; near-identical answer choices; the correct answer is worded or valued differently: here (The 2002 film *Frida* is one example of Rodrigo Prieto's work as a cin). Text match 88%.
- english-m2-26 repeated DAY80/english-m1-25: Identical text and question; same answer choices; same correct answer (Bahrain uses the Bahraini dinar as its national currency.). Text match 100%.
- math-m2-11 repeated DAY31/math-m1-19: Identical problem with the same numbers; same answer choices; same correct answer (26). Text match 100%.
- math-m2-18 repeated DAY71/math-m2-14: Same problem template with other numbers; the correct answer is worded or valued differently: here (-7). Text match 43%.
- math-m2-20 repeated DAY1/math-m2-20: Near-duplicate: the same problem with other numbers. Similarity 98.58% in the independent audit; replaced in the final quality pass.

The replacements are original AI-written questions. Items that share only a passage or a problem type with an older test, with other numbers or another task, were kept, except for the pairs the independent audit rejected; `overlap.csv` lists the closest matches of every slot, and `evidence/DAY94-100/final-qa/remaining-candidates.csv` the pairs that still share a problem template.

## Figures redrawn (11 on 11 questions)

english-m1-10, english-m1-11, english-m2-11, math-m1-01, math-m1-12, math-m1-13, math-m1-21, math-m1-22, math-m2-03, math-m2-04, math-m2-16

Editable SVGs: `evidence/DAY97/svg/`.

## Checks

```
$ python3 parallel.py inventory
Kit hashes OK
exit 0

$ python3 evidence/DAY94-100/tools/par94.py screen DAY63 DAY64 DAY65 DAY66 DAY67 DAY68 DAY69 DAY70 DAY71 DAY72 DAY73 DAY74 DAY75 DAY76 DAY77 DAY78 DAY79 DAY80 DAY81 DAY82 DAY83 DAY84 DAY85 DAY86 DAY87 DAY88 DAY89 DAY90 DAY91 DAY92 DAY93 DAY94 DAY95 DAY96 DAY97
DAY97 overlap.csv ready
exit 0

$ python3 tools/review.py check DAY97
98 questions: green 69, yellow 29, red 0 | key_correct 98
check: ok (DAY97/questions.jsonl)
exit 0

$ python3 evidence/DAY94-100/tools/par94.py verify DAY97
DAY97 Counter({'green': 69, 'yellow': 29})
exit 0

makonbook-api f261c9f6378f0d97a2053ef43e06d3f3a3688f53, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY97/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY97 98 items, 29 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.027s
exit 0
```

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **R&W M1 #3 (csv 621551003)** (yellow, invented, high): Replaced: duplicated DAY40/english-m1-04.
- **R&W M1 #5 (csv 621551005)** (yellow, invented, high): Replaced: duplicated DAY80/english-m2-06.
- **R&W M1 #9 (csv 621551009)** (yellow, invented, high): Replaced: duplicated DAY49/english-m1-10.
- **R&W M1 #10 (csv 621551010)** (yellow, redrawn, restored, high): Redrew the graph; the first words of its title were cut off in the scan and were restored as “Annual Mean Forest Patch Size for Three Land Use Capability Classes.”
- **R&W M1 #11 (csv 621551011)** (yellow, invented, redrawn, high): Replaced: duplicated DAY86/english-m1-12.
- **R&W M1 #12 (csv 621551012)** (green, corrected, high): Corrected “New Caledonia nautilids” to “New Caledonian nautilids” in choice A.
- **R&W M1 #14 (csv 621551014)** (green, corrected, high): Added the missing hyphen in “merchant-controlled.”
- **R&W M1 #15 (csv 621551015)** (yellow, invented, high): Replaced: duplicated DAY23/english-m2-21.
- **R&W M1 #19 (csv 621551019)** (yellow, invented, high): Replaced: duplicated DAY80/english-m2-17.
- **R&W M1 #21 (csv 621551021)** (yellow, invented, high): Replaced: duplicated DAY58/english-m2-22.
- **R&W M1 #26 (csv 621551026)** (yellow, invented, high): Replaced: duplicated DAY25/english-m1-23.
- **R&W M2 #1 (csv 621551028)** (yellow, invented, high): Replaced: duplicated DAY43/english-m2-01.
- **R&W M2 #6 (csv 621551033)** (yellow, invented, high): Replaced: duplicated DAY7/english-m2-05.
- **R&W M2 #8 (csv 621551035)** (yellow, no change, high): Fine as is: the text matches the scan and the key is the only supported answer.
- **R&W M2 #11 (csv 621551038)** (yellow, invented, redrawn, high): Replaced: duplicated DAY40/english-m2-10.
- **R&W M2 #12 (csv 621551039)** (yellow, no change, high): Fine as is: the text matches the scan, and the key A confirmed by the review (the source had none) is right.
- **R&W M2 #13 (csv 621551040)** (yellow, invented, high): Replaced: duplicated DAY10/english-m2-12.
- **R&W M2 #24 (csv 621551051)** (yellow, invented, high): Replaced: duplicated DAY80/english-m2-23.
- **R&W M2 #25 (csv 621551052)** (yellow, invented, high): Replaced: duplicated DAY3/english-m1-26.
- **R&W M2 #26 (csv 621551053)** (yellow, invented, high): Replaced: duplicated DAY80/english-m1-25.
- **Math M1 #1 (csv 621551055)** (yellow, redrawn, high): Redrew the triangle as a clean figure; the text is unchanged.
- **Math M1 #5 (csv 621551059)** (yellow, invented, high): The source page for this question is missing from the partner PDF, so a new question was written for this slot.
- **Math M1 #12 (csv 621551066)** (green, redrawn, high): Redrew the similar right triangles as a clean figure; the text is unchanged.
- **Math M1 #13 (csv 621551067)** (yellow, redrawn, high): Redrew the graph with a complete top edge (y-axis up to 350), because the scan is cut off just above y = 300; the marked point and the text are unchanged.
- **Math M1 #14 (csv 621551068)** (yellow, invented, high): The source page for this question is missing from the partner PDF, so a new question was written for this slot.
- **Math M1 #16 (csv 621551070)** (yellow, no change, high): No change: the text matches the scan and the key is right.
- **Math M1 #17 (csv 621551071)** (yellow, invented, high): The scan lacks the question text and most of the choices, so a new question was written for this slot with the planned skill and difficulty; key C was chosen because the source has no key.
- **Math M1 #21 (csv 621551075)** (green, redrawn, high): Redrew the ramp triangle as a clean figure; the text is unchanged.
- **Math M1 #22 (csv 621551076)** (green, redrawn, high): Redrew the exponential graph as a clean figure; the text is unchanged.
- **Math M2 #3 (csv 621551079)** (green, redrawn, high): Redrew the graph as a clean figure; the text is unchanged.
- **Math M2 #4 (csv 621551080)** (green, redrawn, high): Redrew the scatterplot and its line of best fit as a clean figure; the text is unchanged.
- **Math M2 #7 (csv 621551083)** (yellow, no change, high): No change: the text matches the scan and the key is right.
- **Math M2 #11 (csv 621551087)** (yellow, invented, high): Replaced: duplicated DAY31/math-m1-19.
- **Math M2 #12 (csv 621551088)** (yellow, no change, high): No change: the text matches the scan and the key is right.
- **Math M2 #16 (csv 621551092)** (green, corrected, redrawn, high): Redrew the pool figure and removed the second "Note: Figure not drawn to scale." from the text, since the figure already carries it.
- **Math M2 #18 (csv 621551094)** (yellow, invented, high): Replaced: duplicated DAY71/math-m2-14.
- **Math M2 #20 (csv 621551096)** (yellow, invented, high): Replaced: the question was the same as DAY1/math-m2-20 except for its numbers; the slot now holds a new AI-written question on the same skill.
