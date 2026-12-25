# DAY163 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 8. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 79 of 98 and rated 15 items easier and 4 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-27 (editor): The stated goal asked for proof that a mistake had been made, which no choice gave; the goal is now to convince a telescope user that the loops are not ridges.
- math-m1-03 (similarity solver split): The nested-cup stack matched an older nested-chair stack; replaced it with a punch recipe measured with one can. / A solver left out the can of concentrate; the wording now states that 3 cans of water are added to the concentrate and that the total includes all three liquids.
- math-m1-06 (similarity): The “when are two linear expressions equal” ask repeated an older item; replaced with a one-step equation about the volume of ice that melts into a given volume of water.
- math-m1-13 (similarity): The “rows times vines per row” quadratic matched an older equal-groups item; replaced it with a planting-density formula combined with a ratio of spacings.
- math-m1-18 (similarity): The graphed-line, no-solution construction repeated an older item; replaced with two graphed emptying rates and a question about when they would match if one rate were halved.
- math-m2-05 (similarity): The “interpret the y-intercept of a falling segment” item matched an older one; replaced it with a rising wave-height graph that asks for the equation in standard form.
- math-m2-13 (similarity): The “greatest plausible mean” item matched an older museum margin-of-error item; replaced it with an estimate, from a random sample of loans, of a difference between two categories.
- math-m2-17 (editor): Side walls only 4 feet high are unrealistic for a garage, so the building is now a sheep shed; the mathematics is unchanged.

## Blueprint

- Reading and Writing M1: Craft and Structure 8, Information and Ideas 7, Standard English Conventions 6, Expression of Ideas 6; easy 13 / medium 13 / hard 1; key letters A7 B6 C7 D7; figures 0
- Reading and Writing M2: Craft and Structure 8, Information and Ideas 7, Standard English Conventions 6, Expression of Ideas 6; easy 8 / medium 15 / hard 4; key letters A6 B7 C7 D7; figures 1
- Math M1: Advanced Math 8, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 13 / medium 8 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 8, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 9 / medium 10 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 2

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY151-175/DAY163/svg/`.

## Checks

```
$ python3 tools/review.py check DAY163
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY163/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY163/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY163 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.029s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
