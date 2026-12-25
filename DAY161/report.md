# DAY161 report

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

- english-m1-15 (classification): The old choices with "it" and "this" turned the item into a clause-joining (Boundaries) question; all four choices are now forms of one verb, so it tests finite versus nonfinite verb form.
- math-m1-18 (similarity): Finding the change per 1-unit increase from the intercept and a point repeated another item; replaced with matching a tuner reading to the signs of a linear function's constants.
- math-m1-21 (similarity): The length that is a constant more than twice the other repeated another item; replaced with a brick-and-mortar system that asks for the sum of the variables.
- math-m1-22 (similarity): The cubic was equivalent to another item's equation; replaced with a rational equation from the turns made by two rover wheels over one distance.
- math-m2-01 (similarity): The bare percent-greater-than question repeated another item's frame; replaced with the share of club members above a rating after a change.
- math-m2-10 (similarity): Matching two hourly rental prices repeated other items; replaced with fitting boats on a storage rack and the space left after a swap.
- math-m2-17 (similarity): The similar right triangles repeated another item; replaced with finding a cosine from a parallelogram's area and side lengths.
- math-m2-18 (classification): The old item was mainly about modeling a parabola as a function; it is replaced by a line-parabola system (a light beam crossing a water jet) in which the gap between the solutions determines a coefficient.
- math-m2-19 (similarity): The item repeated an older elimination item with near-identical coefficients; replaced it with a system item that asks which pair satisfies only the first equation.
- math-m2-21 (similarity): The old item shared its frame (read a line, find the input for a given output) with DAY106; it is replaced by a ticket-price graph whose fixed fee and rate must be separated and recombined for a round trip.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Standard English Conventions 7, Craft and Structure 6, Expression of Ideas 6; easy 15 / medium 12 / hard 0; key letters A6 B7 C7 D7; figures 1
- Reading and Writing M2: Craft and Structure 8, Information and Ideas 8, Standard English Conventions 6, Expression of Ideas 5; easy 9 / medium 14 / hard 4; key letters A7 B7 C7 D6; figures 1
- Math M1: Advanced Math 8, Algebra 7, Geometry and Trigonometry 5, Problem-Solving and Data Analysis 2; easy 14 / medium 7 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 8, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 10 / medium 9 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 3

## Figures (8)

Editable SVG and data specs: `temp/evidence/DAY151-175/DAY161/svg/`.

## Checks

```
$ python3 tools/review.py check DAY161
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY161/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY161/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY161 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.035s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 8, missing or mismatched assets [] -> ok
```
