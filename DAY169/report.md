# DAY169 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 9. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 79 of 98 and rated 14 items easier and 5 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m2-16 (editor): The company name was wrong; corrected it to the Japan Stationery Company.
- math-m1-08 (similarity): The item was a one-step product equation like an earlier one; replaced with an equation in which one quantity divided by two different numbers gives equal results.
- math-m1-17 (classification similarity): The radian conversion belongs to Circles; replaced it with a question that finds an angle of elevation from a sine ratio in a right triangle. / The 30° angle of elevation from a half-length ratio repeated an older item; replaced it with the length of a row found from two 45°-45°-90° triangles.
- math-m1-18 (similarity): The frame, figure and ask matched an older item; replaced it with a factory graph of tested and untested valves that asks for the common count.
- math-m2-01 (similarity): The sign-variant matching item repeated an older question, so it was replaced with a pond-stocking graph that asks for the point with equal coordinates.
- math-m2-02 (similarity): The bare slope question reversed an older item with the same numbers, so it was replaced with a metronome model whose constant must be found from measures played.
- math-m2-07 (similarity): The tray with n rows of n items matched an older question, so it was replaced with a coin-and-medal collection described by a linear and a quadratic relationship.
- math-m2-10 (classification): The question turned on percent changes; replaced it with a census age problem solved with linear equations in one variable.
- math-m2-13 (classification): The question turned on the Pythagorean theorem; replaced it with an uneven roof whose two slopes lead to a rational equation with one rejected root.

## Blueprint

- Reading and Writing M1: Craft and Structure 8, Information and Ideas 7, Standard English Conventions 6, Expression of Ideas 6; easy 14 / medium 12 / hard 1; key letters A6 B7 C7 D7; figures 1
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 9 / medium 14 / hard 4; key letters A7 B6 C7 D7; figures 0
- Math M1: Algebra 7, Advanced Math 6, Geometry and Trigonometry 5, Problem-Solving and Data Analysis 4; easy 14 / medium 7 / hard 1; key letters A4 B5 C4 D4; grid-ins 5; figures 3
- Math M2: Advanced Math 8, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 10 / medium 9 / hard 3; key letters A4 B4 C4 D5; grid-ins 5; figures 2

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY151-175/DAY169/svg/`.

## Checks

```
$ python3 tools/review.py check DAY169
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY169/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY169/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY169 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.032s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
