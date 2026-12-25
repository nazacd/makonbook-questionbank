# DAY122 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 9. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 78 of 98 and rated 17 items easier and 3 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-06 (similarity): Shared the scenario of a protective sheet between metal and cloth with another question; replaced with a new text and a purpose question about padding a mannequin to fit an old dress.
- english-m2-20 (similarity): The passage on patterned hedges seen from upstairs windows matched another item; replaced with a new passage on garden rills that tests a paired comma.
- english-m2-23 (similarity): The scrim scenario repeated another item, so this is a new text on glow-in-the-dark stage tape that tests a cause-and-effect transition instead of a contrast.
- math-m1-12 (similarity): The increase in a trunk’s cross-sectional area repeated another item, so this new item asks for a simplified ratio of bark area to volume.
- math-m1-14 (similarity): The perpendicular-line ask repeated another item, so this new item asks for an equivalent form of an equation about energy from a portable solar panel.
- math-m1-17 (classification): The question was a pure proportion; an added comparison between a road and the canal now makes it require writing and solving a linear equation, with the same answer.
- math-m1-20 (similarity): The old item shared its template (output difference divided by slope) with DAY110/math-m1-12; replaced with a new letter-and-envelope situation that asks for a verbal comparison of two outputs to be written in function notation.
- math-m2-06 (similarity): Reading one input from a falling line repeated another item, so this new item asks which of four lines matches a verbal description of a rising reservoir.
- math-m2-17 (similarity): The dilution scenario repeated another item, so this new item works back from the difference between two percentages of a fabric’s mass.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 15 / medium 11 / hard 1; key letters A7 B7 C7 D6; figures 1
- Reading and Writing M2: Craft and Structure 7, Information and Ideas 7, Standard English Conventions 7, Expression of Ideas 6; easy 11 / medium 13 / hard 3; key letters A7 B6 C7 D7; figures 1
- Math M1: Algebra 8, Advanced Math 6, Problem-Solving and Data Analysis 4, Geometry and Trigonometry 4; easy 15 / medium 6 / hard 1; key letters A4 B3 C4 D4; grid-ins 7; figures 3
- Math M2: Algebra 7, Advanced Math 7, Problem-Solving and Data Analysis 4, Geometry and Trigonometry 4; easy 11 / medium 8 / hard 3; key letters A4 B4 C3 D4; grid-ins 7; figures 3

## Figures (8)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY122/svg/`.

## Checks

```
$ python3 tools/review.py check DAY122
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY122/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY122/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY122 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.039s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 8, missing or mismatched assets [] -> ok
```
