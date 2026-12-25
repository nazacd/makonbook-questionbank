# DAY174 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 10. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 68 of 98 and rated 15 items easier and 15 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m2-19 (editor review): Choice C could be read as a relative clause without “that”; the last clause now has its own object (“them”), so only the period works.
- math-m1-03 (similarity): Same dairy cheese scenario as another new item; replaced with a dipstick rule for a milk tank and the change in the reading.
- math-m1-05 (similarity): Number-puzzle wording repeated an older item; replaced with two overlapping rocket body tubes.
- math-m1-07 (similarity): Four curved choir rows growing by 2 repeated another new item; replaced with a graph of bench length needed for singers and a capacity question.
- math-m1-14 (similarity): Minutes-per-item shift equation repeated another new item; replaced with two combinations that use the same box of dowels.
- math-m1-18 (similarity): Height of an intersection point repeated an older item; replaced with two tower ranges before and after an upgrade.
- math-m1-22 (similarity): The item repeated an older template (difference of the slopes of two graphed lines); replaced with a race-clock graph whose slope must be adjusted, with the starting value kept, to write a second runner’s function.
- math-m2-05 (similarity): Nested paper cups repeated another new item; replaced with juice poured from cans into paper cups.
- math-m2-07 (similarity): The item repeated an older template (a rectangle minus one opening); replaced with a question about the new length of a wall when its height changes and its face area stays the same.
- math-m2-16 (similarity): The item repeated an older template (one stock shrinks, one grows, find when they are equal); replaced with two days of inlet and outlet use that must be modeled as a system to find the inlet’s effect alone.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 14 / medium 12 / hard 1; key letters A7 B7 C6 D7; figures 1
- Reading and Writing M2: Craft and Structure 7, Information and Ideas 7, Standard English Conventions 7, Expression of Ideas 6; easy 10 / medium 14 / hard 3; key letters A7 B7 C6 D7; figures 0
- Math M1: Algebra 9, Advanced Math 7, Problem-Solving and Data Analysis 3, Geometry and Trigonometry 3; easy 14 / medium 7 / hard 1; key letters A5 B4 C4 D4; grid-ins 5; figures 3
- Math M2: Algebra 8, Advanced Math 8, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 10 / medium 9 / hard 3; key letters A4 B5 C4 D4; grid-ins 5; figures 2

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY151-175/DAY174/svg/`.

## Checks

```
$ python3 tools/review.py check DAY174
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY174/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY174/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY174 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.028s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
