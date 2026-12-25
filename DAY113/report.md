# DAY113 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 14. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 73 of 98 and rated 18 items easier and 7 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-10 (similarity): The groundwater-fed wetland repeated another question's inference, so a new hypothesis question about vernal pools, tadpoles, and fish replaces it.
- english-m1-16 (similarity): The labeled recordings at a neighborhood archive repeated another question, so a new agreement question about donated recipe cards replaces it.
- english-m1-20 (similarity): The ha-ha repeated another question's scene, so a new question on plural and possessive nouns, about espaliered fruit trees, replaces it.
- english-m1-23 (similarity): The waggle-dance passage repeated another question almost word for word, so a new example transition about caddisfly larvae replaces it.
- english-m1-25 (editor): The first note wrongly said a 12-hour timetable lists every time twice; it now describes the 12-hour clock, and the second note names the 12-hour timetable so the key stays supported.
- english-m2-02 (similarity): Too similar to an item on another day; replaced with a completely new question about manganese nodules that tests a different word through different reasoning.
- english-m2-05 (similarity): The madder, alum and iron example duplicated another item; replaced it with a function question about rinsing safflower petals.
- english-m2-15 (similarity): Too similar to an item on another day; replaced with a completely new question about a Luba memory board, with an inference about what the object alone can reveal.
- english-m2-22 (similarity): The set of carved blocks duplicated another item; replaced it with a paired-comma question about discharge printing.
- math-m1-04 (similarity): Same doubling template and ask as DAY109/math-m1-08; rewrote as an interpretation question about an absolute value equation from a bead-guessing game.
- math-m1-07 (similarity): The jar seller with a $60 stall fee duplicated another item; replaced it with a tea-tin price found from one value and a rate of change.
- math-m1-08 (similarity): Same evaluate-at-a-time template as DAY101/math-m1-08; rewrote as a car-and-counterweight equation asking for the height at which the two variables are equal.
- math-m2-02 (similarity): Figure and read-the-time ask nearly matched DAY109/math-m1-04; rewrote with two storage curves and a difference between their values at one time.
- math-m2-03 (classification): The question tested a proportional relationship; replaced it with the interpretation of a solution to a linear equation in two variables.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 13 / medium 13 / hard 1; key letters A7 B7 C6 D7; figures 1
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 7, Expression of Ideas 5; easy 9 / medium 15 / hard 3; key letters A7 B7 C6 D7; figures 0
- Math M1: Algebra 9, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 13 / medium 8 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 8, Algebra 8, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 9 / medium 10 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 2

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY113/svg/`.

## Checks

```
$ python3 tools/review.py check DAY113
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY113/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY113/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY113 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.030s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
