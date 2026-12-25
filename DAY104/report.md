# DAY104 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 10. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 75 of 98 and rated 16 items easier and 7 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-04 (similarity): The chilies-reaching-Asia argument matched DAY102/english-m2-05; replaced with a new item on long pepper and black pepper.
- english-m1-20 (similarity): The item repeated another item’s account of a wetland soaking up and slowly releasing rain; it is replaced by an agreement item on artesian wells.
- english-m1-22 (similarity): The Aboriginal low-intensity burning passage matched DAY103/english-m1-20; replaced with a new item on cedar bark harvesting that tests an introductory dependent clause.
- english-m2-04 (similarity): The item repeated another item’s contrast between predictable tides and changeable wind; it is replaced by a new item on when a turbine turns to face the wind.
- english-m2-18 (similarity): The Giant’s Causeway columns repeated another question, so a new text on lava tubes testing modifier placement replaces it.
- english-m2-20 (similarity): The deep sound channel explanation matched DAY102/english-m1-15; replaced with a new item on bubble curtains that tests the boundary before a sentence-opening “because” clause.
- english-m2-24 (similarity): The interlocking-levers scenario matched DAY101/english-m2-21; replaced with a new contrast item on fog warnings placed on rails.
- english-m2-26 (similarity): The ha-ha scenario matched DAY103/english-m2-06; replaced with new notes on espalier and a definition goal.
- math-m1-21 (classification): The question could be solved as a plain scale problem, so the square orchard became a rectangle whose width comes from solving a quadratic equation.
- math-m2-01 (classification): The equation gave height as a linear function of time, so it was replaced with an equation in two variables in standard form and a question about one of its terms.

## Blueprint

- Reading and Writing M1: Craft and Structure 8, Information and Ideas 8, Standard English Conventions 6, Expression of Ideas 5; easy 14 / medium 12 / hard 1; key letters A7 B7 C7 D6; figures 1
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 10 / medium 14 / hard 3; key letters A7 B6 C7 D7; figures 0
- Math M1: Algebra 8, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 14 / medium 7 / hard 1; key letters A4 B4 C5 D4; grid-ins 5; figures 3
- Math M2: Algebra 8, Advanced Math 8, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 10 / medium 9 / hard 3; key letters A5 B4 C4 D4; grid-ins 5; figures 2

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY104/svg/`.

## Checks

```
$ python3 tools/review.py check DAY104
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY104/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY104/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY104 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.042s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
