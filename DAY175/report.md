# DAY175 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 7. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 72 of 98 and rated 19 items easier and 7 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-24 (similarity): The item repeated the argument of the cassowary item (better sprouting plus transport by an animal), so it was replaced with notes on peony seeds, whose hidden root growth can mislead a gardener.
- english-m2-13 (similarity): The item shared its reasoning about thunder and distance with another item, so it was replaced with an inference about two referees’ whistles that sound alike.
- math-m2-04 (similarity): The item repeated the “when is it half its original value” template, so it was replaced with a question about how many candle stubs must be melted with fresh wax to pour a set of new candles.
- math-m2-09 (similarity): The item had the same scenario, numbers, and answer as another Moon-drop item, so it was replaced with an absolute value equation for a rover’s position along a marked route. / The item repeated an older template (an absolute value equation for two positions, find the greater); replaced with a rational equation for the length of a rover mission that includes parked days.
- math-m2-12 (similarity): The item repeated the scenario of cutting an inscribed square from a circular sheet, so it was replaced with a rectangular sheet whose dimensions follow from how one cut changes the total perimeter.
- math-m2-14 (classification): The question read as rewriting an expression, and an edited version was too close to an older vertex item, so it was replaced with a question about the least value of a function built from distances on a number line.
- math-m2-22 (similarity): The item had the same setup and ask as another line-and-parabola item, so it was replaced with a question that recovers an equation from the solutions to a miscopied version of it.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 13 / medium 12 / hard 2; key letters A7 B6 C7 D7; figures 0
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 9 / medium 15 / hard 3; key letters A7 B6 C7 D7; figures 1
- Math M1: Algebra 9, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 13 / medium 7 / hard 2; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 7, Algebra 7, Geometry and Trigonometry 5, Problem-Solving and Data Analysis 3; easy 9 / medium 9 / hard 4; key letters A4 B4 C4 D4; grid-ins 6; figures 2

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY151-175/DAY175/svg/`.

## Checks

```
$ python3 tools/review.py check DAY175
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY175/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY175/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY175 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.029s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
