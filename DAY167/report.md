# DAY167 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 6. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 70 of 98 and rated 23 items easier and 5 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-02 (editor): “But” signaled a drawback and lent support to “hidden danger”; removed it and stated the good result of the polishing.
- english-m1-10 (similarity): The tram-stop boarding-time table repeated an older item; replaced with a comparison of noise, heat, and upkeep for four imaginary track beds.
- english-m1-21 (editor): “As a result” could be defended as a cause-and-effect link; replaced it with “Instead,” which cannot fit.
- english-m2-11 (editor): The bars started at 424 hertz and exaggerated the differences; the same data now appear in a line graph.
- english-m2-18 (editor): Judy does meet her benefactor in the novel without knowing who he is; the passage now says only that he does not reveal his name.
- math-m1-19 (similarity): The item repeated an earlier exponential ant-colony model; replaced with a quadratic honeycomb-ring function that asks for the size of the last ring.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Expression of Ideas 7, Craft and Structure 6, Standard English Conventions 6; easy 15 / medium 11 / hard 1; key letters A7 B6 C7 D7; figures 0
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 10 / medium 13 / hard 4; key letters A7 B6 C7 D7; figures 1
- Math M1: Algebra 7, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 4; easy 15 / medium 6 / hard 1; key letters A4 B4 C4 D3; grid-ins 7; figures 3
- Math M2: Advanced Math 8, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 11 / medium 8 / hard 3; key letters A4 B3 C4 D4; grid-ins 7; figures 3

## Figures (7)

Editable SVG and data specs: `temp/evidence/DAY151-175/DAY167/svg/`.

## Checks

```
$ python3 tools/review.py check DAY167
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY167/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY167/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY167 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.030s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 7, missing or mismatched assets [] -> ok
```
