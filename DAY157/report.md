# DAY157 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 11. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 75 of 98 and rated 17 items easier and 6 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-11 (editor): Choice A gave all four values needed to support the claim; it now describes only the bar magnet’s decline.
- english-m1-20 (editor): The last sentence could be misread because of its two parallel “-ing” phrases and shifting “them”; it is now split into two clear sentences.
- english-m2-02 (similarity): The passage repeated the argument of an older item (a narrator whose exact details betray his feelings); replaced it with a new subject, a novel with letters that readers remove from envelopes.
- math-m1-02 (similarity): The integer-inequality item reused an older item’s expression, ask, and answer; replaced it with a check of table data against a two-variable inequality.
- math-m1-04 (similarity): The wire item used the same triangle and the same four choices as an older item; replaced it with a missing-leg problem about the range of two-way radios.
- math-m1-19 (classification): The equation reduced at once to a linear one; the rider now makes two trips with a total time, which leads to a quadratic equation.
- math-m2-02 (similarity): The interpretation item shared its scenario and model with another new item; replaced it with a brick-count function applied to the added area of a wall.
- math-m2-03 (similarity): The abstract p-to-q ratio item repeated an older one; replaced it with a proportional score conversion that asks for a difference between converted scores.
- math-m2-07 (similarity): The item repeated a question about the value of a constant for which there is no solution; it now asks which of four equations has a negative solution.
- math-m2-12 (similarity): The quadratic matched an older item; replaced it with a new function and a question about consecutive inputs whose outputs differ by a given amount.
- math-m2-14 (similarity): The pebble-in-a-shaft scenario and model were already used; replaced them with a rational model of a cave diver's rising bubble. / The k/(x + c) model with a fraction-of-initial-value ask repeated an older item; replaced it with the maximum difference between a quadratic and a linear depth model.

## Blueprint

- Reading and Writing M1: Information and Ideas 9, Expression of Ideas 7, Craft and Structure 6, Standard English Conventions 5; easy 15 / medium 11 / hard 1; key letters A7 B7 C7 D6; figures 2
- Reading and Writing M2: Information and Ideas 9, Craft and Structure 6, Standard English Conventions 6, Expression of Ideas 6; easy 10 / medium 13 / hard 4; key letters A7 B7 C7 D6; figures 1
- Math M1: Advanced Math 8, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 15 / medium 6 / hard 1; key letters A4 B4 C4 D3; grid-ins 7; figures 3
- Math M2: Advanced Math 8, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 11 / medium 8 / hard 3; key letters A4 B4 C3 D4; grid-ins 7; figures 3

## Figures (9)

Editable SVG and data specs: `temp/evidence/DAY151-175/DAY157/svg/`.

## Checks

```
$ python3 tools/review.py check DAY157
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY157/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY157/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY157 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.036s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 9, missing or mismatched assets [] -> ok
```
