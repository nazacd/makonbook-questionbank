# DAY171 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 6. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 81 of 98 and rated 12 items easier and 5 harder (see audit.csv).

## Unresolved

None.

## Revisions

- math-m1-01 (similarity): Reading a slope from two marked points repeated an older question, so it was replaced with a blade-transport graph that asks for the interval of inputs matching a range of outputs.
- math-m1-13 (similarity): The sphere had the same size and answer as an older item, so it was replaced with the uncovered area of a round spice tray holding seven cups.
- math-m1-14 (similarity): Matching a line through the origin to its equation repeated another new item, so it was replaced with a button-packing item that asks which situation an equation represents.
- math-m1-16 (similarity): The item repeated an older template (a 60% increase, a known net change, find the later decrease); replaced with one quantity given as a percent of two different bases whose difference is known.
- math-m2-12 (classification): The item read like a data display, so it now defines a nonlinear function p and asks for an input from a condition on p(n).
- math-m2-22 (similarity): The melting-cube scenario repeated an existing item; replaced with an hourly melting model whose rational expression splits into a difference, so that the sum of six terms collapses.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 14 / medium 12 / hard 1; key letters A7 B7 C7 D6; figures 1
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 9 / medium 14 / hard 4; key letters A7 B7 C7 D6; figures 0
- Math M1: Algebra 9, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 14 / medium 7 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 8, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 10 / medium 9 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 3

## Figures (7)

Editable SVG and data specs: `temp/evidence/DAY151-175/DAY171/svg/`.

## Checks

```
$ python3 tools/review.py check DAY171
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY171/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY171/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY171 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.036s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 7, missing or mismatched assets [] -> ok
```
