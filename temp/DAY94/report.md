# DAY94 report

Source: `621555.pdf`, 2025 May Int-C (100 pages). 98 of 98 slots filled (27 + 27 Reading and Writing, 22 + 22 Math).

The source of this DAY is set in `evidence/DAY94-100/tools/sources.json`. `parallel.py` was run through `evidence/DAY94-100/tools/par94.py`, which only adds that lookup and extends the DAY range in memory; the shared script is unchanged.

| | green | yellow | red |
|---|---:|---:|---:|
| First review | 90 | 1 | 7 |
| Final | 75 | 23 | 0 |

Every yellow item carries a complete `fix` with no pending change, so it can be approved in bulk. Nothing here has been imported or approved.

## Answers

The PDF has no answer key. All 98 answers are **AI-derived, never partner-verified**: two blind solves and a separate explanation pass, with an adjudicator on every disagreement or flag.

## Source gaps

- The PDF has no answer key. All answers are AI-derived (two blind solves, explanation check and adjudication) and never partner-verified.
- The PDF consists of photographs of a screen. Text was read from enlarged crops.
- Not in the PDF: english-m2-15 and english-m2-24. Original questions were written for both slots.
- math-m1-18: the four choices are cut off and were written new. math-m2-17: the top of both histograms is cut off and was rebuilt. math-m1-03: the parentheses in the choices are lost on the screen and were restored.

## Duplicates replaced (15)

- english-m1-01 repeated DAY49/english-m1-03: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (exaggerate). Text match 87%.
- english-m1-02 repeated DAY48/english-m1-04: Same text and question with damaged or reworded characters; same answer choices; same correct answer (feasible). Text match 97%.
- english-m1-03 repeated DAY40/english-m2-02: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (concentrate). Text match 84%.
- english-m1-05 repeated DAY39/english-m1-03: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (exorbitant). Text match 94%.
- english-m1-09 repeated DAY23/english-m2-05: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; near-identical answer choices; the correct answer is worded or valued differently: here (The findings of Wardill’s team’s study suggest that like toads and mac). Text match 95%.
- english-m1-16 repeated DAY39/english-m1-16: Identical text and question; same answer choices; same correct answer (Mount Hayes, a peak located in the United States, is ranked by geograp). Text match 100%.
- english-m1-20 repeated DAY46/english-m1-19: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (astronomers’ modeling of the object’s). Text match 94%.
- english-m2-09 repeated DAY8/english-m1-12: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; other or partly different choices; the correct answer is worded or valued differently: here (The increase in global biodiversity was ranked higher for stakeholders). Text match 70%.
- english-m2-11 repeated DAY7/english-m2-11: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; other or partly different choices; the correct answer is worded or valued differently: here (The study by Hikwama had a lower detail rating than the study by Peete). Text match 78%.
- english-m2-12 repeated DAY51/english-m2-12: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; other or partly different choices; the correct answer is worded or valued differently: here (The soil insulation provided by snow cover enables heterotrophic respi). Text match 86%.
- english-m2-13 repeated DAY16/english-m1-14: Same text and question with damaged or reworded characters; near-identical answer choices; same correct answer (people who emigrate from north China tend to settle in Queens, while p). Text match 98%.
- english-m2-16 repeated DAY49/english-m1-19: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (was). Text match 90%.
- english-m2-17 repeated DAY48/english-m2-17: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (is). Text match 92%.
- english-m2-18 repeated DAY40/english-m2-18: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (meteoroids; their). Text match 93%.
- english-m2-23 repeated DAY39/english-m2-24: Near-copy: same sentence frame, task and logic, only names, dates or examples swapped; same answer choices; same correct answer (By comparison,). Text match 95%.

The replacements are original AI-written questions. Items that share only a passage or a problem type with an older test, with other numbers or another task, were kept, except for the pairs the independent audit rejected; `overlap.csv` lists the closest matches of every slot, and `evidence/DAY94-100/final-qa/remaining-candidates.csv` the pairs that still share a problem template.

## Figures redrawn (4 on 4 questions)

math-m1-18, math-m2-02, math-m2-17, math-m2-20

Editable SVGs: `evidence/DAY94/svg/`.

## Checks

```
$ python3 parallel.py inventory
Kit hashes OK
exit 0

$ python3 evidence/DAY94-100/tools/par94.py screen DAY63 DAY64 DAY65 DAY66 DAY67 DAY68 DAY69 DAY70 DAY71 DAY72 DAY73 DAY74 DAY75 DAY76 DAY77 DAY78 DAY79 DAY80 DAY81 DAY82 DAY83 DAY84 DAY85 DAY86 DAY87 DAY88 DAY89 DAY90 DAY91 DAY92 DAY93 DAY94
DAY94 overlap.csv ready
exit 0

$ python3 tools/review.py check DAY94
98 questions: green 75, yellow 23, red 0 | key_correct 98
check: ok (DAY94/questions.jsonl)
exit 0

$ python3 evidence/DAY94-100/tools/par94.py verify DAY94
DAY94 Counter({'green': 75, 'yellow': 23})
exit 0

makonbook-api f261c9f6378f0d97a2053ef43e06d3f3a3688f53, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY94/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY94 98 items, 23 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.036s
exit 0
```

## Fixes

Every question that isn't green, corrected for students; teachers approve or deny each fix.

- **R&W M1 #1 (csv 621555001)** (yellow, invented, high): Replaced: duplicated DAY49/english-m1-03.
- **R&W M1 #2 (csv 621555002)** (yellow, invented, high): Replaced: duplicated DAY48/english-m1-04.
- **R&W M1 #3 (csv 621555003)** (yellow, invented, high): Replaced: duplicated DAY40/english-m2-02.
- **R&W M1 #4 (csv 621555004)** (green, corrected, high): Restored the accents in the names José Othón and Ángel del Campo; nothing else changed.
- **R&W M1 #5 (csv 621555005)** (yellow, invented, high): Replaced: duplicated DAY39/english-m1-03.
- **R&W M1 #9 (csv 621555009)** (yellow, invented, high): Replaced: duplicated DAY23/english-m2-05.
- **R&W M1 #15 (csv 621555015)** (yellow, no change, high): No change needed: the text matches the scan, including the Navajo names, and the question is clear.
- **R&W M1 #16 (csv 621555016)** (yellow, invented, high): Replaced: duplicated DAY39/english-m1-16.
- **R&W M1 #19 (csv 621555019)** (green, corrected, high): Corrected the misspelling "occured" to "occurred" in choice B; nothing else changed.
- **R&W M1 #20 (csv 621555020)** (yellow, invented, high): Replaced: duplicated DAY46/english-m1-19.
- **R&W M2 #6 (csv 621555033)** (yellow, no change, high): No text change needed: the text matches the scan; the source had no key, and the review's key D is confirmed.
- **R&W M2 #9 (csv 621555036)** (yellow, invented, high): Replaced: duplicated DAY8/english-m1-12.
- **R&W M2 #11 (csv 621555038)** (yellow, invented, high): Replaced: duplicated DAY7/english-m2-11.
- **R&W M2 #12 (csv 621555039)** (yellow, invented, high): Replaced: duplicated DAY51/english-m2-12.
- **R&W M2 #13 (csv 621555040)** (yellow, invented, high): Replaced: duplicated DAY16/english-m1-14.
- **R&W M2 #15 (csv 621555042)** (yellow, invented, high): The source page is missing from the partner PDF, so a new Boundaries question was written for this slot.
- **R&W M2 #16 (csv 621555043)** (yellow, invented, high): Replaced: duplicated DAY49/english-m1-19.
- **R&W M2 #17 (csv 621555044)** (yellow, invented, high): Replaced: duplicated DAY48/english-m2-17.
- **R&W M2 #18 (csv 621555045)** (yellow, invented, high): Replaced: duplicated DAY40/english-m2-18.
- **R&W M2 #23 (csv 621555050)** (yellow, invented, high): Replaced: duplicated DAY39/english-m2-24.
- **R&W M2 #24 (csv 621555051)** (yellow, invented, high): The source page is missing from the partner PDF, so a new Transitions question was written for this slot.
- **Math M1 #3 (csv 621555057)** (yellow, restored, high): Restored the parentheses that the screen dropped from all four choices and set the key, which the source lacks.
- **Math M1 #16 (csv 621555070)** (yellow, corrected, high): Equation kept as printed; the answer, which the source lacks, is set, and the explanation now says which decimal to type because the fraction does not fit the answer box.
- **Math M1 #18 (csv 621555072)** (yellow, invented, redrawn, high): Graph redrawn; all four choices were reconstructed because the scan is cut off below the question line, and the key was set to match.
- **Math M2 #2 (csv 621555078)** (green, redrawn, high): Figure redrawn cleanly; the text is unchanged.
- **Math M2 #17 (csv 621555093)** (yellow, invented, redrawn, restored, high): Redrew both histograms in full: the group titles, the axis label “Number of objects” and the hidden top of the 11 to 12 bar are restored; the hidden height was set to 10 so that both groups have 20 objects.
- **Math M2 #20 (csv 621555096)** (green, corrected, redrawn, high): Figure redrawn cleanly; the decimal form 4.444 was added to the accepted answers.
