# DAY120 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 9. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 80 of 98 and rated 15 items easier and 3 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-05 (similarity): The passage repeated the young-salmon content of another new item, so this is a new overall-structure question about why mullet leap.
- english-m1-12 (similarity): The coins-on-pleated-paper scenario repeated another new item, so this is a new data question about folding times, sheet size, and experience.
- english-m1-23 (similarity): The passage repeated another new item's argument about mangroves and clear water, so this is a new transition question about corals releasing eggs together.
- english-m1-24 (similarity): The content about the Javanese dalang repeated an older item, so this is a new question about a stage scrim.
- english-m2-12 (similarity): The coronagraph glare argument repeated another new item, so this is a new question about one-time microlensing signals. / The passage repeated an older explanation of microlensing, so this is a new question about planets that orbit no star.
- math-m1-09 (similarity): The item repeated the linear-or-exponential table template, so this is a new question that compares actual values in a table with values predicted by an equation.
- math-m1-14 (similarity): The item repeated the change-in-output-for-an-increase-of-4 ask, so this is a new question that models a marble game score with a linear equation in two variables.
- math-m2-14 (similarity): The line-translation template repeated another new item, so this is a new question about trading wide pleats for narrow ones in a linear equation. / The item shared a fixed-total trade-off template with two other new items, so this is a new question about the equation of a crease that carries one point onto another.
- math-m2-16 (similarity): The item repeated the actual-area-of-a-map-rectangle situation, so this is a new question about the difference between a trail's lengths on maps with two scales. / The one-route-on-two-maps scenario matched another item; replaced it with the average steepness of a two-section path read from a topographic map.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Expression of Ideas 7, Craft and Structure 6, Standard English Conventions 6; easy 13 / medium 12 / hard 2; key letters A7 B7 C7 D6; figures 0
- Reading and Writing M2: Craft and Structure 7, Information and Ideas 7, Expression of Ideas 7, Standard English Conventions 6; easy 9 / medium 15 / hard 3; key letters A7 B6 C7 D7; figures 0
- Math M1: Advanced Math 7, Algebra 7, Problem-Solving and Data Analysis 4, Geometry and Trigonometry 4; easy 13 / medium 7 / hard 2; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 8, Algebra 6, Geometry and Trigonometry 5, Problem-Solving and Data Analysis 3; easy 9 / medium 9 / hard 4; key letters A4 B4 C4 D4; grid-ins 6; figures 2

## Figures (5)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY120/svg/`.

## Checks

```
$ python3 tools/review.py check DAY120
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY120/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY120/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY120 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.044s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 5, missing or mismatched assets [] -> ok
```
