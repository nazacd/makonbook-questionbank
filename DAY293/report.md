# DAY293 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 97 | 1 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet) and adjudication (Opus) of every flag. The explanation is the writer's own (Sonnet), and skill and difficulty are the planned ones; no second reader checked them. For Math the writer supplied code that tests every choice; a script ran it again.
- A separate adversarial editor pass (Opus) then checked every Reading and Writing item, with its key, for false or invented real-world claims, a second defensible answer, and errors; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 1. Adjudicated in their final version: 1.
- Difficulty is the planned level, not a psychometric calibration.
- Similarity: only near-verbatim repeats were excluded, by script. Shared subjects and standard question formats are possible.

## Unresolved

None.

## Revisions

- english-m2-05 (editor): Reworded the clause so that the blank describes the hidden preparation, and replaced the defensible B.

## Yellow items

- english-m2-03: sonnet medium. Key B stands: the rerouted bus line was not what members had assumed, and the text presents it as certain, simple and not aimed at the club, which rules out the other choices.

## Blueprint

- Reading and Writing M1: Craft and Structure 8, Information and Ideas 7, Standard English Conventions 6, Expression of Ideas 6; easy 13 / medium 13 / hard 1; key letters A6 B7 C7 D7; figures 1
- Reading and Writing M2: Craft and Structure 8, Information and Ideas 7, Expression of Ideas 7, Standard English Conventions 5; easy 8 / medium 15 / hard 4; key letters A7 B7 C7 D6; figures 1
- Math M1: Algebra 8, Advanced Math 7, Problem-Solving and Data Analysis 4, Geometry and Trigonometry 3; easy 13 / medium 8 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 4
- Math M2: Advanced Math 9, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 9 / medium 10 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 3

## Figures (9)

Editable SVG and data specs: `temp/evidence/DAY276-300/DAY293/svg/`.

## Checks

```
$ python3 tools/review.py check DAY293
98 questions: green 97, yellow 1, red 0 | key_correct 98
check: ok (DAY293/questions.jsonl)
exit 0

makonbook-api c1589e24b31fd68dc1cb2887abf7228cf54ac52f, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY293/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY293 98 items, 1 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.039s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 9, missing or mismatched assets [] -> ok
```
