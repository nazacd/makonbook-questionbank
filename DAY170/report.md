# DAY170 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 10. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 76 of 98 and rated 16 items easier and 6 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m2-25 (editor): The notes wrongly called the frames of a patua scroll vertical; the second note and choice D now say that the frames are often stacked one above another.
- math-m1-01 (similarity): The item shared its book-thickness scenario with an older item; replaced with a decreasing graph of paste left in a jar and a question about the difference between two readings.
- math-m1-16 (similarity): The barrel that fills at a constant rate until full repeated another new item, so it was replaced with a two-pump trade-off graph that asks for the second pump’s rate.
- math-m1-18 (classification): The question turned on cylinder volume; replaced it with a pickle stand whose daily sales lead to a quadratic equation.
- math-m1-20 (classification): The question turned on circle areas; replaced it with a radical equation about an arrow’s mass before and after a heavier tip is fitted.
- math-m2-06 (classification): The question tested the rate of change of a linear function; replaced it with a two-variable equation about hot water use and the trade-off between the variables.
- math-m2-08 (similarity): Rewriting a power with a new base repeated an older template, so it was replaced with a sum of fractional parts of two tracer amounts.
- math-m2-10 (classification similarity): The question could be solved as a simple ratio; replaced it with two equations in two unknown tooth counts and an ask for their sum. / Two bundles of the same two items repeated another item; replaced it with a system about the ages of two clocks in two different years.
- math-m2-15 (similarity): The item had the same data, ask and choices as an older percent-decrease item; replaced with a question about how many equal percent shares make up the covered part of an oven floor.
- math-m2-19 (similarity): The product-of-factors equation with two cases for k repeated an older question’s reasoning, so it was replaced with two mirror-image parabolas and the coordinates of their off-diagonal intersections.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 13 / medium 12 / hard 2; key letters A6 B7 C7 D7; figures 2
- Reading and Writing M2: Craft and Structure 7, Information and Ideas 7, Expression of Ideas 7, Standard English Conventions 6; easy 10 / medium 15 / hard 2; key letters A7 B7 C7 D6; figures 0
- Math M1: Algebra 9, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 13 / medium 7 / hard 2; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 9, Algebra 6, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 9 / medium 9 / hard 4; key letters A4 B4 C4 D4; grid-ins 6; figures 2

## Figures (7)

Editable SVG and data specs: `temp/evidence/DAY151-175/DAY170/svg/`.

## Checks

```
$ python3 tools/review.py check DAY170
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY170/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY170/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY170 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.04s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.059s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 7, missing or mismatched assets [] -> ok
```
