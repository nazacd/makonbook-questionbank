# DAY166 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 9. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 78 of 98 and rated 15 items easier and 5 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-24 (similarity): The hand-cranked wind machine repeated an older item; replaced with a contrast between memorizing lines for the stage and reading scripts on live radio.
- math-m1-09 (similarity): The old item repeated the square-of-a-binomial area template; replaced with rewriting a sum of equal powers.
- math-m1-11 (similarity): The chord cut from a circle by a line repeated an older item; replaced with finding where the signals of two towers are equally strong.
- math-m1-13 (similarity): The old item repeated the cheese-wheel wedge scenario; replaced with comparing the surface area of separate and stacked wheels.
- math-m1-17 (similarity): The old item repeated an unusual system from another day; replaced with a system involving a difference of cubes.
- math-m1-18 (similarity): The item matched an older direct-proportion item; replaced with a glass-cutting situation in which the outputs of two machines with different hourly rates are combined over part of an hour.
- math-m1-21 (similarity): The item asked, like an earlier one, for the constant that makes an equation true for all x; replaced with a planetarium attendance problem whose equation combines a percent increase and a transfer.
- math-m2-11 (similarity): The switched-counts construction repeated another item; replaced it with a system built from the layout and perimeter of a pack of rectangular cells.
- math-m2-22 (editor): The 500 m and 30° labels collided with the dashed north line; shortened the north lines and moved both labels, leaving the mathematics unchanged.

## Blueprint

- Reading and Writing M1: Craft and Structure 8, Information and Ideas 8, Standard English Conventions 6, Expression of Ideas 5; easy 14 / medium 12 / hard 1; key letters A7 B7 C7 D6; figures 0
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 9 / medium 14 / hard 4; key letters A7 B6 C7 D7; figures 0
- Math M1: Algebra 8, Advanced Math 6, Problem-Solving and Data Analysis 4, Geometry and Trigonometry 4; easy 14 / medium 7 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 9, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 10 / medium 9 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 3

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY151-175/DAY166/svg/`.

## Checks

```
$ python3 tools/review.py check DAY166
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY166/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY166/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY166 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.038s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
