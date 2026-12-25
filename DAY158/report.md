# DAY158 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 15. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 77 of 98 and rated 17 items easier and 4 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-13 (similarity): The item shared its drift-card scenario with an earlier item; it now uses drilled clamshells and turns on comparing shares, not counts, in two samples.
- english-m1-19 (editor): The claim that the mark is older than the roads was doubtful; it now compares the mark with the signs.
- english-m1-20 (editor): “Dozens of figures” overstated the contents of a typical scrap sheet, so it now says “several figures.”
- english-m2-05 (similarity): The apprentice story repeated an older one with the same character name and setting; replaced it with an informational text on reused tapestry designs.
- english-m2-16 (similarity): The item shared its woonerf subject with an earlier item; it now describes Bogotá’s Ciclovía and tests the comma that closes a long supplementary phrase.
- english-m2-27 (editor): The notes wrongly tied the 1805 draft to a warship’s sail; the third note and choices C and D now place that link soon afterward.
- math-m1-03 (similarity): The rocket descent and the interpretation of a zero were both already used; replaced them with an item that orders three outputs of a decreasing linear function. / Ordering three outputs of a decreasing linear function repeated another item; replaced it with launch times that increase by a constant amount.
- math-m1-17 (similarity): The item repeated the intersection of two lines given by points; it now asks how the solution to a system changes when the coefficients of each variable are multiplied.
- math-m1-19 (editor): A leg circle 24 inches across is too large for a stool seat, so the object is now a round tabletop.
- math-m2-07 (similarity): The item repeated the y-intercept of a factored cubic; it now asks which of four functions of different types has the greatest value at a given input.
- math-m2-08 (similarity): The two-routes-to-one-corner situation was already used; replaced it with a geometric model of a walking step that asks how far the hips drop.
- math-m2-09 (similarity): The shifted base-2 exponential repeated older items, so a new question uses the product of two outputs at opposite inputs to find the y-intercept.
- math-m2-15 (similarity): The triangle-area construction repeated an older item; replaced with a relation between two group means of candle burning times, found from the combined mean.
- math-m2-16 (similarity): The rectangle-minus-rectangle template repeated an older item; replaced with a digit-switching error on a catalog label whose difference must be written in factored form.
- math-m2-21 (similarity): The leftover-or-short planting setup was already used; replaced it with an equation based on respacing rows across an unchanged width.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 13 / medium 13 / hard 1; key letters A7 B7 C7 D6; figures 0
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 8 / medium 15 / hard 4; key letters A7 B7 C7 D6; figures 0
- Math M1: Advanced Math 8, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 13 / medium 8 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 8, Algebra 6, Problem-Solving and Data Analysis 4, Geometry and Trigonometry 4; easy 9 / medium 10 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 2

## Figures (5)

Editable SVG and data specs: `temp/evidence/DAY151-175/DAY158/svg/`.

## Checks

```
$ python3 tools/review.py check DAY158
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY158/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY158/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY158 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.023s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 5, missing or mismatched assets [] -> ok
```
