# DAY121 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 11. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 72 of 98 and rated 21 items easier and 5 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-03 (similarity): The six-knots retention scenario matched another item; replaced with a new passage on recalling material learned in a fixed order.
- english-m1-26 (editor): “Largely in the ninth century” was doubtful; the note now gives the accepted eighth and ninth centuries.
- english-m2-10 (editor): “Last year” could overlap the baseline fall; the volunteers now sign up this past summer, after the baseline and before this fall.
- english-m2-15 (similarity): The snowshed subject matched another item; replaced with a new passage on sand used for wheel grip and a different sentence structure.
- english-m2-22 (similarity): The wood-movement argument matched another item; replaced with a new passage on marquetry that tests a different transition.
- math-m1-13 (similarity): The circumference-to-area task matched another item; replaced with a question about the perimeter of two joined squares of known area.
- math-m1-16 (classification similarity): The question reduced to an equation in one variable; it now gives a linear equation relating length and number of teeth and asks what its constants imply about the tooth width. / Same per-item length idea as another question (size of one item from a formula in n); replaced with a table-saw item that rewrites a linear equation for a new unit and a new starting point.
- math-m1-18 (classification): The question tested the Pythagorean theorem; the length is now given as a radical expression, so the task is to find an equivalent expression.
- math-m2-03 (similarity): The vertex-form maximum question matched older items; replaced with a tide model that asks for the depth at high tide.
- math-m2-06 (editor similarity): The unknown-coordinate question matched another item; replaced with a yarn sales equation that asks for a difference between its two variables. / The stem called a difference of revenues “one day’s sales” and never explained 117; it now states that alpaca sales were $117 more than mohair sales.
- math-m2-11 (similarity): The equal-wedges central angle matched another item; replaced with a question that compares the side lengths of a triangular patch from its angles. / Ordering the sides of a triangle from its angles duplicated another question; replaced with choosing a possible set of angle measures for an obtuse isosceles patch.

## Blueprint

- Reading and Writing M1: Information and Ideas 9, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 5; easy 14 / medium 12 / hard 1; key letters A7 B7 C6 D7; figures 1
- Reading and Writing M2: Craft and Structure 7, Information and Ideas 7, Standard English Conventions 7, Expression of Ideas 6; easy 10 / medium 14 / hard 3; key letters A7 B7 C7 D6; figures 0
- Math M1: Algebra 8, Advanced Math 8, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 14 / medium 7 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 8, Algebra 6, Geometry and Trigonometry 5, Problem-Solving and Data Analysis 3; easy 10 / medium 9 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 3

## Figures (7)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY121/svg/`.

## Checks

```
$ python3 tools/review.py check DAY121
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY121/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY121/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY121 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.034s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 7, missing or mismatched assets [] -> ok
```
