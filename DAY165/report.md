# DAY165 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 4. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 69 of 98 and rated 18 items easier and 11 harder (see audit.csv).

## Unresolved

None.

## Revisions

- math-m1-06 (classification): Evaluating a height at one time read as a linear-function item; the relationship is now an equation in two variables and the question asks which ordered pair satisfies it.
- math-m1-11 (similarity): The old item repeated the shallow-water wave speed scenario; replaced with a rational equation about salt concentration in an evaporating tide pool.
- math-m1-15 (similarity): The old item repeated the knots-shorten-a-rope model; replaced with interpreting an x-intercept in a twine-use equation.
- math-m2-07 (similarity): The two-points, unknown-coefficients construction repeated an older item; replaced with a family of lines that all pass through one point.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 13 / medium 12 / hard 2; key letters A6 B7 C7 D7; figures 0
- Reading and Writing M2: Craft and Structure 7, Information and Ideas 7, Expression of Ideas 7, Standard English Conventions 6; easy 9 / medium 15 / hard 3; key letters A6 B7 C7 D7; figures 0
- Math M1: Algebra 9, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 13 / medium 7 / hard 2; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 8, Algebra 8, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 9 / medium 9 / hard 4; key letters A4 B4 C4 D4; grid-ins 6; figures 2

## Figures (5)

Editable SVG and data specs: `temp/evidence/DAY151-175/DAY165/svg/`.

## Checks

```
$ python3 tools/review.py check DAY165
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY165/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY165/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY165 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.031s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 5, missing or mismatched assets [] -> ok
```
