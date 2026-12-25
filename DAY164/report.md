# DAY164 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 8. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 78 of 98 and rated 15 items easier and 5 harder (see audit.csv).

## Unresolved

None.

## Revisions

- math-m1-02 (similarity): The old item reused the triangle PQR exterior-angle setup of DAY3 and DAY33; it is replaced by angles that share a vertex on the straight edge of a sorting table.
- math-m1-04 (similarity): The “expression added to a product” item matched an older one; replaced it with a complex fraction for a caver’s rate of descent.
- math-m1-08 (similarity): The bare percent-change item matched an older one with new constants; replaced it with a cable car ticket comparison.
- math-m1-14 (similarity): The old item repeated the line-through-the-origin template; replaced with a new relationship about a miller’s share of grain.
- math-m2-01 (similarity): The old item repeated the oven-warming scenario of another day; replaced with a table of firewood use in which the student finds the one entry that breaks the linear pattern. / Finding the one wrong entry in a linear table repeated another item; replaced it with a table of starting amounts and rates used to compare four linear totals.
- math-m2-03 (classification similarity): Finding the number of rows from a vine total was equation solving; the question now compares two values of the given quadratic function. / The old item repeated the vines-per-row scenario; replaced with a vertex-form model of grape yield and pruning.
- math-m2-04 (similarity): The old item shared the kt(a − t) return-to-zero template with an older question; replaced with an exponential equation about model rocket motor classes.
- math-m2-15 (similarity): The old item repeated the greenhouse Fahrenheit-Celsius scenario; replaced with building a conversion function for an old scale that runs backward.

## Blueprint

- Reading and Writing M1: Information and Ideas 9, Craft and Structure 6, Standard English Conventions 6, Expression of Ideas 6; easy 14 / medium 12 / hard 1; key letters A7 B6 C7 D7; figures 1
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 9 / medium 14 / hard 4; key letters A7 B7 C6 D7; figures 0
- Math M1: Algebra 8, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 14 / medium 7 / hard 1; key letters A5 B4 C4 D4; grid-ins 5; figures 3
- Math M2: Advanced Math 9, Algebra 6, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 10 / medium 9 / hard 3; key letters A4 B4 C4 D5; grid-ins 5; figures 2

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY151-175/DAY164/svg/`.

## Checks

```
$ python3 tools/review.py check DAY164
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY164/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY164/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY164 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.040s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
