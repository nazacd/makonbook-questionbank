# DAY71 report

Source: `621504.pdf`, 2025 Nov US-A (27 pages). 98 of 98 slots filled (27 + 27 Reading and Writing, 22 + 22 Math).

| | green | yellow | red |
|---|---:|---:|---:|
| First review | 83 | 14 | 1 |
| Final | 77 | 21 | 0 |

Every yellow item carries a complete `fix` with no pending change, so it can be approved in bulk. Nothing here has been imported or approved.

## Answers

The PDF has no answer key. All 98 answers are **AI-derived, never partner-verified**: two blind solves and a separate explanation pass, with an adjudicator on every disagreement or flag.

## Source gaps

None: all 98 questions are present and legible.

## Duplicates replaced (7)

- english-m1-04 repeated DAY45/english-m1-04: Same Ojistoh excerpt, same word 'breathes' and same correct answer 'Imparts'; options only reordered/one synonym swapped.
- english-m1-21 repeated DAY49/english-m1-23: Near-copy of the river-ordering transition item (also DAY34/english-m1-23); only the river names differ, same contrast transition is the answer.
- english-m1-27 repeated DAY42/english-m1-25: Identical umami/sea palm/bull kelp notes, goal and choices; options reordered.
- english-m2-17 repeated DAY45/english-m1-17: Identical Discovery STS-53 sentence and choices; options reordered.
- english-m2-23 repeated DAY62/english-m2-23: Near-copy of the Modernista architect transition item (also DAY17/english-m2-22), same blank and answer 'Still'; only the building differs.
- english-m2-24 repeated DAY4/english-m2-25: Same Curiosity/Perseverance text, only the engineer's name differs; same result transition is the answer.
- math-m2-14 repeated DAY38/math-m2-19: Identical consecutive-odd-integers problem with the same numbers and answer -7.

The replacements are original AI-written questions. Items that share only a passage or a problem type with an older test, with other numbers or another task, were kept; `overlap.csv` lists the closest matches of every slot.

## Figures redrawn (8 on 8 questions)

english-m1-12, english-m1-13, math-m1-05, math-m1-14, math-m1-15, math-m2-02, math-m2-03, math-m2-19

Editable SVGs: `evidence/DAY71/svg/`.

## Checks

```
$ python3 parallel.py inventory
Kit hashes OK
exit 0

$ python3 parallel.py screen DAY71
DAY71 overlap.csv ready
exit 0

$ python3 tools/review.py check DAY71
98 questions: green 77, yellow 21, red 0 | key_correct 98
check: ok (DAY71/questions.jsonl)
exit 0

$ python3 parallel.py verify DAY71
DAY71 Counter({'green': 77, 'yellow': 21})
exit 0

makonbook-api bulk dry run (bulk_test.go.txt): PENDING FOR INTEGRATION, no authorized makonbook-api checkout in this session.
```

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **R&W M1 #1 (csv 621504001)** (yellow, restored, high): Restored the missing blank before the colon.
- **R&W M1 #2 (csv 621504002)** (green, corrected, high): Changed the hyphen in "pose-pose" to an em dash, italicized the novel title and set the excerpt off from its introduction.
- **R&W M1 #3 (csv 621504003)** (green, corrected, high): Changed two hyphens to em dashes.
- **R&W M1 #4 (csv 621504004)** (yellow, invented, high): Replaced: duplicated DAY45/english-m1-04.
- **R&W M1 #5 (csv 621504005)** (green, corrected, high): Made choice D lowercase to match the other choices.
- **R&W M1 #7 (csv 621504007)** (green, corrected, high): Added the missing closing quotation mark in choice A and italicized the novel title.
- **R&W M1 #9 (csv 621504009)** (green, restored, high): Restored the missing blank at the end of the text.
- **R&W M1 #10 (csv 621504010)** (green, corrected, restored, high): Replaced the stray period after "by using" with the missing blank; the table values match the scan.
- **R&W M1 #11 (csv 621504011)** (green, corrected, high): Changed two hyphens to em dashes.
- **R&W M1 #12 (csv 621504012)** (green, corrected, redrawn, restored, high): Redrew the graph, restored the blank at the end of the text, changed two hyphens to em dashes and changed the letter O to zero in choice C.
- **R&W M1 #13 (csv 621504013)** (green, corrected, redrawn, restored, high): Redrew the graph, removed the stray word "nany", restored the lost blank and added the final period to choice D.
- **R&W M1 #14 (csv 621504014)** (green, corrected, restored, high): Restored the lost blank, changed a hyphen to an em dash and italicized the species name.
- **R&W M1 #16 (csv 621504016)** (yellow, restored, high): Restored the lost blank after "steel".
- **R&W M1 #17 (csv 621504017)** (green, corrected, high): Changed two hyphens to em dashes, separated "that a" and made choice D lowercase.
- **R&W M1 #18 (csv 621504018)** (yellow, restored, high): Restored the lost blank after "highest".
- **R&W M1 #19 (csv 621504019)** (yellow, restored, high): Restored the lost blank after "authorities".
- **R&W M1 #20 (csv 621504020)** (yellow, corrected, restored, high): Restored the lost blank and changed the hyphens in the passage and choice A to em dashes.
- **R&W M1 #21 (csv 621504021)** (yellow, invented, high): Replaced: duplicated DAY49/english-m1-23.
- **R&W M1 #23 (csv 621504023)** (green, corrected, high): Rejoined the name "Ida", which was split across two notes.
- **R&W M1 #27 (csv 621504027)** (yellow, invented, high): Replaced: duplicated DAY42/english-m1-25.
- **R&W M2 #1 (csv 621504028)** (yellow, corrected, restored, high): Restored the lost blank and final period, turned hyphens into em dashes, italicized the book title and lowercased choice D.
- **R&W M2 #2 (csv 621504029)** (yellow, corrected, restored, high): Restored the missing blank before "time" and italicized the Yupno phrase.
- **R&W M2 #5 (csv 621504032)** (yellow, corrected, restored, high): Restored the lost blank at the end of the text and turned hyphens into em dashes.
- **R&W M2 #7 (csv 621504034)** (green, corrected, high): Turned hyphens into em dashes and restored the hyphen in "obsidian-object."
- **R&W M2 #8 (csv 621504035)** (yellow, corrected, restored, high): Restored the lost underline on the backlash claim in Text 1, which the question refers to, and the em dashes around the definition of public art.
- **R&W M2 #10 (csv 621504037)** (green, corrected, high): Turned a hyphen into an em dash, italicized the novel title and set the introduction apart from the excerpt.
- **R&W M2 #12 (csv 621504039)** (green, corrected, high): Restored the opening em dash after "minority" and made the underline start at "Yet."
- **R&W M2 #13 (csv 621504040)** (yellow, restored, high): Restored the lost blank at the end of the text.
- **R&W M2 #14 (csv 621504041)** (green, corrected, high): Corrected "RSRS" to "RSRs" in choices A and D to match the text.
- **R&W M2 #15 (csv 621504042)** (green, corrected, high): Added the missing space in "features a" and italicized the photograph title.
- **R&W M2 #16 (csv 621504043)** (yellow, corrected, restored, high): Restored the missing blank before "back" and replaced two hyphens with em dashes.
- **R&W M2 #17 (csv 621504044)** (yellow, invented, high): Replaced: duplicated DAY45/english-m1-17.
- **R&W M2 #19 (csv 621504046)** (green, corrected, high): Replaced hyphens with em dashes, italicized the book title, and made the explanation of choices B and D more exact.
- **R&W M2 #20 (csv 621504047)** (green, corrected, invented, high): Changed the stray period in choice A to a comma, removed the comma in choice B because "lost, and conversely" was arguably acceptable, italicized the title, and updated the explanation.
- **R&W M2 #23 (csv 621504050)** (yellow, invented, high): Replaced: duplicated DAY62/english-m2-23.
- **R&W M2 #24 (csv 621504051)** (yellow, invented, high): Replaced: duplicated DAY4/english-m2-25.
- **R&W M2 #25 (csv 621504052)** (green, corrected, high): Replaced a hyphen with an em dash in choice A.
- **R&W M2 #26 (csv 621504053)** (green, corrected, high): Added the missing space in choice C, replaced a hyphen with an em dash in choice A, and italicized the tapestry titles.
- **R&W M2 #27 (csv 621504054)** (green, corrected, high): Replaced a hyphen with an em dash in the quotation.
- **Math M1 #5 (csv 621504059)** (green, corrected, redrawn, high): Redrew the graph, typeset the slopes as fractions, and styled the name of line k consistently.
- **Math M1 #10 (csv 621504064)** (yellow, restored, high): Restored the lost variable in "where x < 0" and set the variable y as math.
- **Math M1 #14 (csv 621504068)** (green, corrected, redrawn, high): Redrew the histogram with its cut-off axis title and removed a stray space before the question mark.
- **Math M1 #15 (csv 621504069)** (green, redrawn, restored, high): Restored the missing variable x, set the choices as math, and redrew the scatterplot.
- **Math M2 #2 (csv 621504078)** (green, redrawn, high): Redrew the graph; the wording is unchanged.
- **Math M2 #3 (csv 621504079)** (green, corrected, redrawn, high): Redrew the graph and set the choices as math.
- **Math M2 #6 (csv 621504082)** (green, corrected, high): Changed the underlined segment names to segment notation with overlines.
- **Math M2 #8 (csv 621504084)** (yellow, restored, high): Restored the missing comma in the center (3, 5) and italicized xy.
- **Math M2 #9 (csv 621504085)** (green, corrected, high): Replaced the meaningless column header "X" with "Rectangle" and set n as math.
- **Math M2 #14 (csv 621504090)** (yellow, invented, high): Replaced: duplicated DAY38/math-m2-19.
- **Math M2 #19 (csv 621504095)** (green, corrected, redrawn, high): Redrew the figure with the cut-off label C and its scale note, and added the decimal form of the answer.
- **Math M2 #21 (csv 621504097)** (yellow, restored, high): Restored the lost "or equal to" in choice A and supplied the missing key.
