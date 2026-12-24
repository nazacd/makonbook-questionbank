# DAY83 report

Source: `621567.pdf`, 2025 Nov Int-A (72 pages). 98 of 98 slots filled (27 + 27 Reading and Writing, 22 + 22 Math).

| | green | yellow | red |
|---|---:|---:|---:|
| First review | 96 | 0 | 2 |
| Final | 81 | 17 | 0 |

Every yellow item carries a complete `fix` with no pending change, so it can be approved in bulk. Nothing here has been imported or approved.

## Answers

The PDF has no answer key. All 98 answers are **AI-derived, never partner-verified**: two blind solves and a separate explanation pass, with an adjudicator on every disagreement or flag.

## Source gaps

- The PDF prints no answer key.

## Unused alternatives

The PDF also prints an easy second module: 27 Reading and Writing and 22 Math questions. The test uses the full hard route; the easy questions are listed with their pages and scans in `evidence/DAY83/unused-alternatives/` and were not reviewed.

## Duplicates replaced (16)

- english-m1-05 repeated DAY39/english-m1-03: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (exorbitant). Text match 89%..
- english-m1-09 repeated DAY82/english-m1-07: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (A literary critic). Text match 95%..
- english-m1-11 repeated DAY71/english-m1-07: Identical text and question; partly different distractors; same correct answer (“Feeling that Peter was on his way back, the Neverland had again woke ). Text match 100%..
- english-m1-15 repeated DAY71/english-m1-14: Identical text and question; same answer choices; same correct answer (ship sounds contribute so much to the overall sound level that the add). Text match 100%..
- english-m1-16 repeated DAY71/english-m2-20: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (lost. Conversely,). Text match 83%..
- english-m1-21 repeated DAY71/english-m1-22: Identical text and question; same answer choices; same correct answer (For example,). Text match 100%..
- english-m1-25 repeated DAY4/english-m2-25: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; equivalent correct answer (Hence,). Text match 94%..
- english-m2-07 repeated DAY71/english-m1-11: Identical text and question; same answer choices; same correct answer (They have improved remarkably over time but remain insufficient to sup). Text match 100%..
- english-m2-09 repeated DAY71/english-m1-10: Identical text and question; same answer choices; same correct answer (biochar and compost.). Text match 100%..
- english-m2-10 repeated DAY33/english-m1-10: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (Resolution makers between the ages of 50 and 64 are more likely to mak). Text match 73%..
- english-m2-12 repeated DAY71/english-m2-13: Identical text and question; same answer choices; same correct answer (if each ecotype is indeed locally adapted as the researchers hypothesi). Text match 100%..
- english-m2-16 repeated DAY71/english-m1-16: Identical text and question; same answer choices; same correct answer (drum:). Text match 100%..
- english-m2-17 repeated DAY51/english-m2-17: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; partly different distractors; equivalent correct answer (compounds hexafluorobenzene (\(\mathrm{C_6F_6}\)) and benzene (\(\math). Text match 93%..
- english-m2-22 repeated DAY71/english-m2-22: Identical text and question; same answer choices; same correct answer (conversely,). Text match 100%..
- english-m2-23 repeated DAY79/english-m2-24: Identical text and question; same answer choices; same correct answer (Not until after you have reached the highest points in all fifty US st). Text match 100%..
- english-m2-24 repeated DAY79/english-m2-25: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; near-identical answer choices; equivalent correct answer (Marie Hall was a British violinist who once owned a Stradivarius violi). Text match 92%..

The replacements are original AI-written questions. Items that share only a passage or a problem type with an older test, with other numbers or another task, were kept; `overlap.csv` lists the closest matches of every slot.

## Figures redrawn (6 on 6 questions)

math-m1-02, math-m1-11, math-m1-14, math-m1-20, math-m2-02, math-m2-04

Editable SVGs: `evidence/DAY83/svg/`.

## Checks

```
$ python3 parallel.py inventory
Kit hashes OK
exit 0

$ python3 parallel.py screen DAY63 DAY64 DAY65 DAY66 DAY67 DAY68 DAY69 DAY70 DAY71 DAY72 DAY73 DAY74 DAY75 DAY76 DAY77 DAY78 DAY79 DAY80 DAY81 DAY82 DAY83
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
DAY83 overlap.csv ready
exit 0

$ python3 tools/review.py check DAY83
98 questions: green 81, yellow 17, red 0 | key_correct 98
check: ok (DAY83/questions.jsonl)
exit 0

$ python3 parallel.py verify DAY83
DAY83 Counter({'green': 81, 'yellow': 17})
exit 0

makonbook-api bulk dry run (bulk_test.go.txt): PENDING FOR INTEGRATION, no authorized makonbook-api checkout in this session.
```

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **R&W M1 #5 (csv 621567005)** (yellow, invented, high): Replaced: duplicated DAY39/english-m1-03.
- **R&W M1 #9 (csv 621567009)** (yellow, invented, high): Replaced: duplicated DAY82/english-m1-07.
- **R&W M1 #11 (csv 621567011)** (yellow, invented, high): Replaced: duplicated DAY71/english-m1-07.
- **R&W M1 #15 (csv 621567015)** (yellow, invented, high): Replaced: duplicated DAY71/english-m1-14.
- **R&W M1 #16 (csv 621567016)** (yellow, invented, high): Replaced: duplicated DAY71/english-m2-20.
- **R&W M1 #21 (csv 621567021)** (yellow, invented, high): Replaced: duplicated DAY71/english-m1-22.
- **R&W M1 #24 (csv 621567024)** (yellow, no change, high): No change needed: the text matches the scan and the bank only lacked a key; the reviewed key D is right because the semicolon after the blank ties the transition to the clause before it.
- **R&W M1 #25 (csv 621567025)** (yellow, invented, high): Replaced: duplicated DAY4/english-m2-25. The new question is a cause-and-effect transition.
- **R&W M2 #7 (csv 621567034)** (yellow, invented, high): Replaced: duplicated DAY71/english-m1-11.
- **R&W M2 #9 (csv 621567036)** (yellow, invented, high): Replaced: duplicated DAY71/english-m1-10.
- **R&W M2 #10 (csv 621567037)** (yellow, invented, high): Replaced: duplicated DAY33/english-m1-10.
- **R&W M2 #12 (csv 621567039)** (yellow, invented, high): Replaced: duplicated DAY71/english-m2-13.
- **R&W M2 #16 (csv 621567043)** (yellow, invented, high): Replaced: duplicated DAY71/english-m1-16.
- **R&W M2 #17 (csv 621567044)** (yellow, invented, high): Replaced: duplicated DAY51/english-m2-17.
- **R&W M2 #22 (csv 621567049)** (yellow, invented, high): Replaced: duplicated DAY71/english-m2-22.
- **R&W M2 #23 (csv 621567050)** (yellow, invented, high): Replaced: duplicated DAY79/english-m2-24.
- **R&W M2 #24 (csv 621567051)** (yellow, invented, high): Replaced: duplicated DAY79/english-m2-25.
- **Math M1 #2 (csv 621567056)** (green, redrawn, high): Redrew the figure as a clean SVG that matches the scan; the wording is unchanged.
- **Math M1 #11 (csv 621567065)** (green, redrawn, high): Redrew the graph as a clean SVG that matches the scan, with tick labels moved clear of the curve; the wording is unchanged.
- **Math M1 #14 (csv 621567068)** (green, redrawn, high): Redrew the figure as a clean SVG that matches the scan; the wording is unchanged.
- **Math M1 #20 (csv 621567074)** (green, corrected, redrawn, high): Redrew the figure as a clean SVG and moved its garbled not-to-scale note into the text, spelled correctly.
- **Math M2 #2 (csv 621567078)** (green, redrawn, high): Redrew the figure as a clean SVG that matches the scan; the wording is unchanged.
- **Math M2 #3 (csv 621567079)** (green, corrected, high): Added the missing comma in "the total amount paid, y, in dollars".
- **Math M2 #4 (csv 621567080)** (green, redrawn, high): Redrew the figure as a clean SVG that matches the scan; the wording is unchanged.
- **Math M2 #17 (csv 621567093)** (green, corrected, high): Joined the two halves of the table, split by a page break in the scan, into the single table the stem describes.
