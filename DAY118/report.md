# DAY118 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 13. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 71 of 98 and rated 24 items easier and 3 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-09 (similarity): The Benesh notation facts repeated another item; wrote a new passage about rehearsing choreography without mirrors.
- english-m1-16 (similarity): The Karuk and Yurok hazel burning repeated another item; wrote a new inference about timing fires beneath oaks to reduce acorn insects.
- english-m2-12 (editor): Prime, tierce, and hum are partials of a large church bell, not a typical handbell; changed the bell and left the data as they were.
- english-m2-22 (similarity): The bottom-water temperature passage repeated another item; it is replaced by a cause-and-effect passage on sediment building up in reservoirs.
- english-m2-26 (similarity): Sprouting tests on stored seeds repeated another item; wrote new notes about why seed banks keep wild relatives of crops.
- english-m2-27 (similarity): The stilling-well notes repeated another item’s point; they are replaced by notes on the number of daily tides on two coasts.
- math-m1-10 (classification): The original tested a linear inequality; replaced it with a question about using a linear function for containers left on a freight train.
- math-m1-12 (similarity): The angles-around-a-point figure repeated DAY116/math-m2-09, so it was replaced with segment lengths along a straight track with equal parts marked.
- math-m1-16 (similarity): The shortened guitar string repeated DAY101/math-m1-20, so it was replaced with distributing and combining like terms in a count of piano strings.
- math-m1-22 (similarity): The equal yearly percent change repeated DAY111/math-m2-19, so it was replaced with solving a rational value model for the car's age.
- math-m2-01 (similarity): The slope-from-two-changes item repeated DAY116/math-m2-08, so it was replaced with identifying a possible output of a linear function for a bus fleet.
- math-m2-08 (classification): The absolute value equation counted as a nonlinear equation; the point is now stated to be left of 9, which gives a linear equation.
- math-m2-18 (similarity): The similar-triangles proportion repeated DAY112/math-m1-11, so it was replaced with ordering a triangle's sides from its angle measures.

## Blueprint

- Reading and Writing M1: Information and Ideas 9, Craft and Structure 7, Expression of Ideas 6, Standard English Conventions 5; easy 13 / medium 13 / hard 1; key letters A7 B7 C7 D6; figures 0
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 8 / medium 15 / hard 4; key letters A7 B7 C7 D6; figures 1
- Math M1: Advanced Math 7, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 4; easy 13 / medium 8 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 8, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 9 / medium 10 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 2

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY118/svg/`.

## Checks

```
$ python3 tools/review.py check DAY118
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY118/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY118/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY118 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.03s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.049s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
