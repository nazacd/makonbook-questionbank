# DAY117 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 7. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 83 of 98 and rated 10 items easier and 5 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-17 (similarity): The candle-clock passage repeated another item’s opening and fact; it is replaced by a cuckoo-clock sentence that tests a comma after an introductory clause.
- english-m2-16 (similarity): The flash-pattern argument repeated another item on telling lighthouses apart; it is replaced by an inference from two aligned channel lights.
- english-m2-17 (similarity): The passage on Beck’s Underground map repeated several other items; it is replaced by a subject-verb agreement question about contour lines.
- math-m1-18 (editor): The accepted list lacked valid equivalent entries; added 4.50, 54/12 and the partly reduced fractions 27/6 and 18/4.
- math-m1-19 (classification similarity): The equation f(x) = g(x) tested solving an equation; it now asks for the x-intercepts of the graph of a quadratic function. / Finding the zeros of a factorable quadratic repeated two other items; it is replaced by identifying which budget plan is exponential.
- math-m2-08 (classification): The original was a percent-change question; replaced it with a question about the surface area of a rectangular prism.
- math-m2-15 (similarity): The two-price, total-count setup repeated another yarn item; it is replaced by finding a price when one amount of money buys either of two quantities.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 15 / medium 11 / hard 1; key letters A7 B7 C6 D7; figures 1
- Reading and Writing M2: Information and Ideas 9, Craft and Structure 7, Expression of Ideas 6, Standard English Conventions 5; easy 10 / medium 13 / hard 4; key letters A6 B7 C7 D7; figures 0
- Math M1: Algebra 7, Advanced Math 7, Problem-Solving and Data Analysis 4, Geometry and Trigonometry 4; easy 15 / medium 6 / hard 1; key letters A4 B4 C4 D3; grid-ins 7; figures 3
- Math M2: Algebra 8, Advanced Math 8, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 11 / medium 8 / hard 3; key letters A4 B4 C3 D4; grid-ins 7; figures 3

## Figures (7)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY117/svg/`.

## Checks

```
$ python3 tools/review.py check DAY117
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY117/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY117/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY117 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.039s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 7, missing or mismatched assets [] -> ok
```
