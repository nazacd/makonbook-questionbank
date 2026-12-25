# DAY156 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 7. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 74 of 98 and rated 18 items easier and 6 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-02 (similarity): The passage repeated an older item on low hedge patterns seen from above; replaced it with a new completion item on why boxwood is clipped in cloudy weather.
- math-m1-11 (similarity): The parallel-line item matched an older item; replaced it with a comparison of how far four outputs of a linear function are from 0.
- math-m1-16 (similarity): The item repeated a random-integer question about multiples; it now asks for a probability after some of the favorable objects are removed.
- math-m2-01 (similarity): The item reused the frame of an older item (the line x = 4 meeting a graph); replaced it with a new exponential situation that asks for the least input whose output passes a given value.
- math-m2-10 (similarity): The break-even pass item matched another new item; replaced it with a system built from a true sales total and a total in which the two counts were switched.
- math-m2-13 (similarity): The item repeated a tangency question about a line through the origin and a parabola; it is now a quadratic equation in an absolute value that asks for the distance between its solutions.
- math-m2-17 (similarity): The shifted-input item matched an older item; replaced it with a question about which total is a possible output when the input must be a whole number.

## Blueprint

- Reading and Writing M1: Craft and Structure 8, Information and Ideas 8, Standard English Conventions 6, Expression of Ideas 5; easy 14 / medium 12 / hard 1; key letters A7 B6 C7 D7; figures 0
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 7, Expression of Ideas 5; easy 9 / medium 14 / hard 4; key letters A7 B7 C6 D7; figures 1
- Math M1: Algebra 9, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 14 / medium 7 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 7, Algebra 7, Geometry and Trigonometry 5, Problem-Solving and Data Analysis 3; easy 10 / medium 9 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 3

## Figures (7)

Editable SVG and data specs: `temp/evidence/DAY151-175/DAY156/svg/`.

## Checks

```
$ python3 tools/review.py check DAY156
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY156/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY156/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY156 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.040s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 7, missing or mismatched assets [] -> ok
```
