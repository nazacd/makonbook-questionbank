# DAY89 report

Source: `621497.pdf`, 2025 Dec US-A (30 pages). 98 of 98 slots filled (27 + 27 Reading and Writing, 22 + 22 Math).

This PDF is listed as DAY66 in `catalog.csv`. DAY66 already holds an original practice test, so this set was made as DAY89. `parallel.py` was run through `evidence/DAY89/tools/par.py`, which only extends its DAY range; the shared script is unchanged.

| | green | yellow | red |
|---|---:|---:|---:|
| First review | 78 | 13 | 7 |
| Final | 72 | 26 | 0 |

Every yellow item carries a complete `fix` with no pending change, so it can be approved in bulk. Nothing here has been imported or approved.

## Answers

The PDF has no answer key. All 98 answers are **AI-derived, never partner-verified**: two blind solves and a separate explanation pass, with an adjudicator on every disagreement or flag.

## Damaged items replaced (1)

Their text cannot be restored from the source, so the slots hold new AI-written questions: english-m1-10.

## Source gaps

- The PDF has no answer key. All 98 answers are AI-derived (two blind solves, explanation check and adjudication) and never partner-verified.
- The underlines that five Reading and Writing stems refer to (english-m1-05, -08, -10, -12, -16) are lost in the PDF. Four were restored from the choices; english-m1-10 could not be and was replaced.
- math-m1-03: the number of radians is missing and was reconstructed from the choices.
- math-m1-09 and math-m2-18: no choice is right as printed; a sign and a digit were restored.

## Duplicates replaced (8)

- english-m1-11 repeated DAY11/english-m2-05: Identical text and question; same answer choices; same correct answer (It notes a general scientific interest in shipwrecks' ecological effec). Text match 100%.
- english-m1-14 repeated DAY89/english-m1-09: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (Waterbird communities at Mill, a site with a relatively low percentage). Text match 94%.
- english-m1-21 repeated DAY47/english-m1-18: Identical text and question; same answer choices; same correct answer (Susana Martinez—). Text match 100%.
- english-m1-24 repeated DAY15/english-m1-23: Same text and question with damaged or reworded characters; same answer choices; same correct answer (for instance,). Text match 96%.
- english-m1-25 repeated DAY49/english-m1-23: Same text and question with damaged or reworded characters; same answer choices; same correct answer (Alternatively,). Text match 99%.
- english-m2-14 repeated DAY57/english-m2-16: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; partly different distractors; same correct answer (comes). Text match 91%.
- english-m2-23 repeated DAY24/english-m1-27: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; near-identical answer choices; same correct answer (There is 120 mg of vitamin C in every 100 g of kale.). Text match 89%.
- english-m2-25 repeated DAY15/english-m2-27: Same text and question with damaged or reworded characters; near-identical answer choices; same correct answer (The poem "4 haiku (for Max Roach)" is written as a sequence of four ha). Text match 96%.

The replacements are original AI-written questions. Items that share only a passage or a problem type with an older test, with other numbers or another task, were kept; `overlap.csv` lists the closest matches of every slot.

## Figures redrawn (8 on 8 questions)

english-m2-13, math-m1-05, math-m1-13, math-m2-02, math-m2-07, math-m2-10, math-m2-12, math-m2-15

Editable SVGs: `evidence/DAY89/svg/`.

## Checks

```
$ python3 parallel.py inventory
Kit hashes OK
exit 0

$ python3 evidence/DAY89/tools/par.py screen DAY63 DAY64 DAY65 DAY66 DAY67 DAY68 DAY69 DAY70 DAY71 DAY72 DAY73 DAY74 DAY75 DAY76 DAY77 DAY78 DAY79 DAY80 DAY81 DAY82 DAY83 DAY84 DAY85 DAY86 DAY87 DAY88 DAY89
DAY89 overlap.csv ready
exit 0

$ python3 tools/review.py check DAY89
98 questions: green 72, yellow 26, red 0 | key_correct 98
check: ok (DAY89/questions.jsonl)
exit 0

$ python3 evidence/DAY89/tools/par.py verify DAY89
DAY89 Counter({'green': 72, 'yellow': 26})
exit 0

makonbook-api bulk dry run (bulk_test.go.txt): PENDING FOR INTEGRATION, no authorized makonbook-api checkout in this session.
```

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **R&W M1 #2 (csv 621497002)** (green, no change, high): Nothing to change: the transcription already restores what the scan lost, and the question is complete.
- **R&W M1 #4 (csv 621497004)** (green, corrected, high): Changed the hyphen in the date range to an en dash.
- **R&W M1 #5 (csv 621497005)** (yellow, corrected, high): The underline the stem refers to was lost in the source PDF and has been reconstructed; also restored the missing "in" before "Tokyo, Japan".
- **R&W M1 #6 (csv 621497006)** (green, no change, high): Nothing to change: the transcription already restores what the scan lost, and the question is complete.
- **R&W M1 #7 (csv 621497007)** (green, corrected, high): Moved the misplaced accent in the researcher's name.
- **R&W M1 #8 (csv 621497008)** (yellow, corrected, high): The underline the stem refers to was lost in the source PDF and has been reconstructed around the critics' view.
- **R&W M1 #9 (csv 621497009)** (yellow, corrected, high): Corrected the misspelled site name "Magothy" in choice A; its near copy english-m1-14 is replaced, so the two no longer overlap.
- **R&W M1 #10 (csv 621497010)** (yellow, invented, high): Replaced: the source item is damaged (the underline that the stem asks about is missing and could mark more than one sentence).
- **R&W M1 #11 (csv 621497011)** (yellow, invented, high): Replaced: duplicated DAY11/english-m2-05.
- **R&W M1 #12 (csv 621497012)** (yellow, corrected, high): The underline the stem refers to was lost in the source PDF and has been reconstructed around the statement that bison and elk dung cannot be told apart.
- **R&W M1 #13 (csv 621497013)** (green, no change, high): Nothing to change: the transcription already restores what the scan lost, and the question is complete.
- **R&W M1 #14 (csv 621497014)** (yellow, invented, high): Replaced: duplicated DAY89/english-m1-09.
- **R&W M1 #15 (csv 621497015)** (green, no change, high): Nothing to change: the transcription already restores what the scan lost, and the question is complete.
- **R&W M1 #16 (csv 621497016)** (yellow, corrected, high): The underline the stem refers to was lost in the source PDF and has been reconstructed around the opening phrases of the last sentence.
- **R&W M1 #17 (csv 621497017)** (green, no change, high): Nothing to change: the transcription already restores what the scan lost, and the question is complete.
- **R&W M1 #21 (csv 621497021)** (yellow, invented, high): Replaced: duplicated DAY47/english-m1-18.
- **R&W M1 #22 (csv 621497022)** (green, no change, high): Nothing to change: the transcription already restores what the scan lost, and the question is complete.
- **R&W M1 #23 (csv 621497023)** (yellow, no change, high): Nothing to change: the transcription already restores what the scan lost, and the question is complete.
- **R&W M1 #24 (csv 621497024)** (yellow, invented, high): Replaced: duplicated DAY15/english-m1-23.
- **R&W M1 #25 (csv 621497025)** (yellow, invented, high): Replaced: duplicated DAY49/english-m1-23.
- **R&W M1 #26 (csv 621497026)** (green, no change, high): Nothing to change: the transcription already restores what the scan lost, and the question is complete.
- **R&W M1 #27 (csv 621497027)** (green, no change, high): Nothing to change: the transcription already restores what the scan lost, and the question is complete.
- **R&W M2 #1 (csv 621497028)** (green, no change, high): Nothing to change: the transcription already restores what the scan lost, and the question is complete.
- **R&W M2 #3 (csv 621497030)** (green, no change, high): Nothing to change: the transcription already restores what the scan lost, and the question is complete.
- **R&W M2 #4 (csv 621497031)** (green, no change, high): Nothing to change: the transcription already restores what the scan lost, and the question is complete.
- **R&W M2 #7 (csv 621497034)** (green, no change, high): Nothing to change: the transcription already restores what the scan lost, and the question is complete.
- **R&W M2 #8 (csv 621497035)** (green, no change, high): Nothing to change: the transcription already restores what the scan lost, and the question is complete.
- **R&W M2 #10 (csv 621497037)** (green, no change, high): Nothing to change: the transcription already restores what the scan lost, and the question is complete.
- **R&W M2 #12 (csv 621497039)** (green, no change, high): Nothing to change: the transcription already restores what the scan lost, and the question is complete.
- **R&W M2 #13 (csv 621497040)** (green, redrawn, high): Redrew the bar graph with the same data and a readable label in place of the smudged "active since 1800".
- **R&W M2 #14 (csv 621497041)** (yellow, invented, high): Replaced: duplicated DAY57/english-m2-16. New verb-tense item about how saltwater crocodiles travel with the tide.
- **R&W M2 #16 (csv 621497043)** (green, no change, high): No change needed: the transcription already repairs the print defects, and the question is clear with one right answer.
- **R&W M2 #19 (csv 621497046)** (green, no change, high): No change needed: the transcription already repairs the print defects, and the question is clear with one right answer.
- **R&W M2 #21 (csv 621497048)** (green, no change, high): No change needed: the transcription already repairs the print defects, and the question is clear with one right answer.
- **R&W M2 #22 (csv 621497049)** (green, no change, high): No change needed: the transcription already repairs the print defects, and the question is clear with one right answer.
- **R&W M2 #23 (csv 621497050)** (yellow, invented, high): Replaced: duplicated DAY24/english-m1-27. New notes about how rainwater helps form sandstone arches.
- **R&W M2 #25 (csv 621497052)** (yellow, invented, high): Replaced: duplicated DAY15/english-m2-27. New notes about two murals in an invented Sardinian town.
- **R&W M2 #26 (csv 621497053)** (green, no change, high): No change needed: the transcription already repairs the print defects, and the question is clear with one right answer.
- **R&W M2 #27 (csv 621497054)** (green, no change, high): No change needed: the transcription already repairs the print defects, and the question is clear with one right answer.
- **Math M1 #3 (csv 621497057)** (yellow, corrected, high): The number of radians was missing in the source; 7π/18 was reconstructed from the choices as the only value that makes a listed choice correct with a natural angle. Choice A (48π/36) was reduced to 4π/3.
- **Math M1 #5 (csv 621497059)** (green, redrawn, high): Redrew the blurry graph; the text is unchanged.
- **Math M1 #7 (csv 621497061)** (yellow, corrected, high): The closing period of the question was changed to a question mark.
- **Math M1 #8 (csv 621497062)** (yellow, no change, high): No change needed: the transcription already repairs the print defects, and the question is clear with one right answer.
- **Math M1 #9 (csv 621497063)** (yellow, corrected, high): The equation was changed from 3x^2+x-6=0 to 3x^2-x-6=0, because no choice solved the printed equation; with the sign change choice A is its greatest solution.
- **Math M1 #11 (csv 621497065)** (yellow, no change, high): No change needed: the transcription already repairs the print defects, and the question is clear with one right answer.
- **Math M1 #12 (csv 621497066)** (yellow, no change, high): No change needed: the transcription already repairs the print defects, and the question is clear with one right answer.
- **Math M1 #13 (csv 621497067)** (yellow, redrawn, high): Redrew the scanned triangle; the text is unchanged.
- **Math M1 #15 (csv 621497069)** (green, no change, high): No change needed: the transcription already repairs the print defects, and the question is clear with one right answer.
- **Math M1 #16 (csv 621497070)** (green, corrected, high): The letter y in "y-intercept" was set as math; nothing else changed.
- **Math M1 #17 (csv 621497071)** (green, no change, high): No change needed: the transcription already repairs the print defects, and the question is clear with one right answer.
- **Math M1 #18 (csv 621497072)** (yellow, no change, high): No change needed: the transcription already repairs the print defects, and the question is clear with one right answer.
- **Math M1 #19 (csv 621497073)** (green, no change, high): No change needed: the transcription already repairs the print defects, and the question is clear with one right answer.
- **Math M1 #22 (csv 621497076)** (yellow, corrected, high): Removed the needless parentheses under the radical so that its extent is clear.
- **Math M2 #2 (csv 621497078)** (green, redrawn, high): Redrew the figure: the erased part of line t is complete again and the note reads "Figure not drawn to scale."
- **Math M2 #3 (csv 621497079)** (green, corrected, high): Added the decimal forms of 2/3 that a student may enter; the question is unchanged.
- **Math M2 #5 (csv 621497081)** (yellow, no change, high): No change needed: the transcription already repairs the print defects, and the question is clear with one right answer.
- **Math M2 #7 (csv 621497083)** (green, redrawn, high): Redrew the scanned rectangle; the text is unchanged.
- **Math M2 #9 (csv 621497085)** (green, no change, high): No change needed: the transcription already repairs the print defects, and the question is clear with one right answer.
- **Math M2 #10 (csv 621497086)** (green, redrawn, high): Redrew the blurry scatterplot with all 9 points; the text is unchanged.
- **Math M2 #11 (csv 621497087)** (green, no change, high): No change needed: the transcription already repairs the print defects, and the question is clear with one right answer.
- **Math M2 #12 (csv 621497088)** (green, redrawn, high): Redrew the figure so that the y-axis label is complete; the text is unchanged.
- **Math M2 #15 (csv 621497091)** (green, redrawn, restored, high): Redrew the figure and restored the lost last digit of choice B (16.9 to 16.97), so that all choices have two decimal places.
- **Math M2 #18 (csv 621497094)** (yellow, corrected, high): Choice A was printed as 2, but both conditions give k = 12 and no choice was right; the lost digit was restored, so A is now 12.
- **Math M2 #20 (csv 621497096)** (green, no change, high): No change needed: the transcription already repairs the print defects, and the question is clear with one right answer.
- **Math M2 #22 (csv 621497098)** (green, no change, high): No change needed: the transcription already repairs the print defects, and the question is clear with one right answer.
