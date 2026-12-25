# DAY151 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 5. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 80 of 98 and rated 10 items easier and 8 harder (see audit.csv).

## Unresolved

None.

## Revisions

- math-m1-13 (similarity): The map-scale item repeated an older one; replaced with a highway mile-marker function that asks what the sign of the rate means.
- math-m2-02 (similarity): The x-intercept item repeated an older one; replaced with an item that orders three outputs of a decreasing linear function with an unknown constant.
- math-m2-04 (similarity): The number puzzle repeated an older verbal frame; replaced with a pearl-sorting situation that asks for the equation comparing two equally increased amounts.
- math-m2-05 (classification): The item turned on recalling the circle area formula, so the area expression is now given and the question asks only for an equivalent expression.
- math-m2-08 (similarity): The scanning item repeated an older archive item; replaced with a shelf-space equation whose solution is used to find the leftover length.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 14 / medium 12 / hard 1; key letters A7 B6 C7 D7; figures 0
- Reading and Writing M2: Information and Ideas 9, Craft and Structure 7, Expression of Ideas 6, Standard English Conventions 5; easy 9 / medium 14 / hard 4; key letters A7 B6 C7 D7; figures 0
- Math M1: Algebra 8, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 14 / medium 7 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 7, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 4; easy 10 / medium 9 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 3

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY151-175/DAY151/svg/`.

## Checks

```
$ python3 tools/review.py check DAY151
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY151/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY151/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY151 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.034s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
