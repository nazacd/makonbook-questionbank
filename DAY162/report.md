# DAY162 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 5. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 71 of 98 and rated 19 items easier and 8 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-03 (similarity): The cello wolf-note scenario repeated an older item; replaced with a blank-completion question about the movable bridges of the koto.
- english-m2-26 (similarity): The old item repeated the mechanism and wording of a DAY75 item on a water-weight funicular; it is replaced by notes on Hong Kong’s trams and the origin of their nickname.
- math-m1-01 (similarity): The bare “percent of a number” item matched an older one; replaced it with a canal-lock item that asks for a different percent and total giving the same count.
- math-m1-04 (similarity): The brim-area function item matched an older “area left after a center is removed” item; replaced it with an absolute value function for hat size error.
- math-m1-07 (similarity): The item repeated an older “same yearly drop, find the value at another age” item; replaced it with a function of running hours that asks for the weekly decrease.

## Blueprint

- Reading and Writing M1: Craft and Structure 7, Information and Ideas 7, Standard English Conventions 7, Expression of Ideas 6; easy 15 / medium 11 / hard 1; key letters A7 B7 C6 D7; figures 0
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 10 / medium 13 / hard 4; key letters A7 B6 C7 D7; figures 0
- Math M1: Algebra 9, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 15 / medium 6 / hard 1; key letters A4 B4 C3 D4; grid-ins 7; figures 3
- Math M2: Advanced Math 8, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 11 / medium 8 / hard 3; key letters A4 B4 C3 D4; grid-ins 7; figures 3

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY151-175/DAY162/svg/`.

## Checks

```
$ python3 tools/review.py check DAY162
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY162/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY162/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY162 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.042s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
