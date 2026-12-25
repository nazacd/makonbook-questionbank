# DAY155 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 3. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 79 of 98 and rated 13 items easier and 6 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-17 (similarity): The Inge Lehmann story repeated an older item; replaced with a new passage on soot-covered seismograph paper that tests a finite verb.
- math-m2-09 (similarity): The item repeated a comparison of the areas of two squares; it now asks for the increase in the area of a rectangle when only its length changes.
- math-m2-17 (similarity): The system and its three intersection points matched an older item; replaced with a new system solved by adding and subtracting the equations, with a different ask (work/plan/digest-m.txt was missing, so overlap within this batch was checked only by the linter).

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Standard English Conventions 7, Craft and Structure 6, Expression of Ideas 6; easy 13 / medium 12 / hard 2; key letters A7 B6 C7 D7; figures 1
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 10 / medium 15 / hard 2; key letters A7 B7 C6 D7; figures 0
- Math M1: Algebra 7, Advanced Math 6, Geometry and Trigonometry 5, Problem-Solving and Data Analysis 4; easy 13 / medium 7 / hard 2; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 8, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 9 / medium 9 / hard 4; key letters A4 B4 C4 D4; grid-ins 6; figures 2

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY151-175/DAY155/svg/`.

## Checks

```
$ python3 tools/review.py check DAY155
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY155/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY155/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY155 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.03s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.075s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
