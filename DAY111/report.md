# DAY111 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 11. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 78 of 98 and rated 16 items easier and 4 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-06 (similarity): The passage repeated the rereading versus self-quizzing experiment, so it was replaced with a new text on remembering to carry out plans.
- english-m1-18 (similarity): The tube worm account duplicated another item, so it was replaced with a new sentence about the scaly-foot snail testing a paired-comma boundary.
- english-m1-27 (similarity): The notes repeated the Kuleshov experiment, so they were replaced with notes contrasting two ways of coloring silent films.
- english-m2-07 (similarity): The main idea about swells and stars matched another item, so it was replaced with a new text on preserving breadfruit in pits.
- english-m2-10 (similarity): The argument about Dutch flower studies matched another item, so it was replaced with a new one about the order of work in a fresco.
- english-m2-12 (similarity): The deer and fox survey matched another item, so it was replaced with a new chart and claim about squirrels using two road bridges.
- english-m2-15 (similarity): The inference about lock water per boat matched an older item, so it was replaced with a new one that locates a lost towpath from rope grooves.
- english-m2-25 (similarity): Too similar to an item on another day; replaced with a completely new question about the fi ligature in metal type, with a goal of explaining a reason instead of contrasting two pens.
- english-m2-27 (editor): The period stood outside the closing quotation mark in the stem; moved it inside.
- math-m1-14 (similarity): Too similar to an item on another day; replaced with a completely new question that evaluates a rational function in a sampling context instead of reading an extreme value.
- math-m2-20 (similarity): Too similar to an item on another day; replaced with a completely new question about echoes from two cliffs, where both equations must be built from the situation.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 15 / medium 12 / hard 0; key letters A6 B7 C7 D7; figures 0
- Reading and Writing M2: Information and Ideas 9, Craft and Structure 6, Standard English Conventions 6, Expression of Ideas 6; easy 10 / medium 14 / hard 3; key letters A7 B7 C6 D7; figures 1
- Math M1: Algebra 8, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 14 / medium 7 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 8, Algebra 6, Geometry and Trigonometry 5, Problem-Solving and Data Analysis 3; easy 10 / medium 9 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 3

## Figures (7)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY111/svg/`.

## Checks

```
$ python3 tools/review.py check DAY111
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY111/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY111/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY111 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.034s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 7, missing or mismatched assets [] -> ok
```
