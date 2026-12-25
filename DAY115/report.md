# DAY115 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 19. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 81 of 98 and rated 12 items easier and 5 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-05 (similarity): The item repeated another item’s “went” to “goed” pattern; replaced it with a new item on a bilingual child’s purposeful word mixing.
- english-m1-14 (similarity): The item repeated an older item’s seedling experiment and claim; replaced it with a new table comparing two ways of measuring fungal variety.
- english-m1-16 (similarity): The passage on light damage nearly matched an existing one; replaced it with an inference about protecting wool while a silver clasp is polished.
- english-m1-18 (similarity): The item repeated another item’s volunteers and eleven-month star; replaced it with a new item on Goodricke and Algol that tests modifier placement.
- english-m1-19 (similarity): The original repeated the subject and reasoning of an existing item; rewrote it as a subject-verb agreement question about rock walls that slow drifting sand.
- english-m1-24 (similarity): The original repeated the subject and reasoning of an existing item; rewrote it as a contrast between ordinary and rhyming dictionaries.
- english-m1-25 (similarity): The original repeated the subject and reasoning of an existing item; rewrote it with new notes and a contrast goal about dikes and sills.
- english-m1-26 (similarity): The original repeated the subject and reasoning of an existing item; rewrote it with new notes and an explanatory goal about revolving stages.
- english-m2-01 (similarity): The original repeated the subject and reasoning of an existing item; rewrote it around the way a wire-mesh dish handles radio waves. / The mesh dish repeated the subject of another item; wrote a new item about motors that correct the sagging of a tilted dish.
- english-m2-04 (similarity): The original repeated the subject and reasoning of an existing item; rewrote it around the spare minutes that planners build into a train schedule. / The spare-minutes argument repeated an existing item; replaced it with a passage about passengers who read a promised connection into two timetable entries.
- english-m2-05 (similarity): The original repeated the subject and reasoning of an existing item; rewrote it as an informational passage about the sustained sound of jazz drum brushes.
- english-m2-09 (similarity): The original repeated the subject and reasoning of an existing item; rewrote it as a controlled test of whether water or a new stove brightens weld yellow.
- english-m2-10 (similarity): The original repeated the subject and reasoning of an existing item; rewrote it with a new story about a man rereading his teenage diary and a new claim to illustrate.
- english-m2-14 (editor similarity): The passage wrongly said that sound pushed the needle across the disc; it now says that sound made the needle vibrate as it cut the groove. / The recording-horn-and-strings subject repeated DAY103/english-m2-09; replaced with a new item in which a pitch pipe’s known note reveals a wax cylinder’s correct playback speed.
- english-m2-21 (similarity): The original repeated the subject and reasoning of an existing item; rewrote it around the backstrap loom, with a summarizing transition as the key.
- english-m2-27 (similarity): The item shared the narrow-rings-mean-dry-years inference with DAY102/english-m1-02; rewrote it on the cause of frost rings, with a different goal.
- math-m1-02 (classification): The surface-area question tested geometry; replaced it with a candle-wick length expression to expand and combine, which directly tests equivalent expressions.
- math-m1-14 (similarity): The item repeated the inverse-square signal model of DAY111/math-m2-04; replaced it with interpreting the zeros of a quadratic model of a satellite’s elevation angle.
- math-m2-02 (similarity): The question about height above the x-axis repeated an existing template; replaced it with a crane-load system that is solved by one subtraction.

## Blueprint

- Reading and Writing M1: Craft and Structure 8, Information and Ideas 8, Standard English Conventions 6, Expression of Ideas 5; easy 13 / medium 12 / hard 2; key letters A6 B7 C7 D7; figures 1
- Reading and Writing M2: Craft and Structure 7, Information and Ideas 7, Expression of Ideas 7, Standard English Conventions 6; easy 10 / medium 15 / hard 2; key letters A7 B7 C7 D6; figures 0
- Math M1: Algebra 8, Advanced Math 6, Problem-Solving and Data Analysis 4, Geometry and Trigonometry 4; easy 13 / medium 7 / hard 2; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 9, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 9 / medium 9 / hard 4; key letters A4 B4 C4 D4; grid-ins 6; figures 2

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY115/svg/`.

## Checks

```
$ python3 tools/review.py check DAY115
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY115/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY115/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY115 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.036s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
