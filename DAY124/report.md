# DAY124 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 8. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 72 of 98 and rated 20 items easier and 6 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-04 (similarity): The item reused the backstrap-loom details of another question, so it was replaced with a text about starching warp threads.
- english-m1-06 (similarity): The item shared its strip-road-atlas subject and point with another question, so it was replaced with a text about hachures giving way to contour lines.
- english-m1-15 (editor): Choice D was defensible because the text did not say that growth stops only when dripping stops; that premise is now stated.
- english-m2-22 (similarity): The item rested on the same white tern fact as another question, so it was replaced with a cause-and-effect text about kittiwake chicks.
- math-m1-01 (similarity): Finding the empty mass from two loaded masses repeated another question’s situation; replaced with translating a comparison of two boxcar loads into an equation.
- math-m1-20 (similarity): The item repeated another question about the distance between a curve’s two intersections with a horizontal line, so it was replaced with finding a constant from the ratio of a quadratic’s solutions.
- math-m2-16 (similarity): The item shared its similar-figures template with another question, so it was replaced with finding a prism’s volume from the surface area added by each possible cut.
- math-m2-20 (similarity): The item found the same kind of horizontal chord as another question, so it was replaced with locating a circle’s center from three tangent lines.

## Blueprint

- Reading and Writing M1: Information and Ideas 8, Craft and Structure 7, Expression of Ideas 7, Standard English Conventions 5; easy 14 / medium 12 / hard 1; key letters A7 B7 C6 D7; figures 1
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 9 / medium 14 / hard 4; key letters A6 B7 C7 D7; figures 0
- Math M1: Algebra 8, Advanced Math 7, Geometry and Trigonometry 5, Problem-Solving and Data Analysis 2; easy 14 / medium 7 / hard 1; key letters A4 B4 C5 D4; grid-ins 5; figures 3
- Math M2: Advanced Math 9, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 10 / medium 9 / hard 3; key letters A4 B5 C4 D4; grid-ins 5; figures 2

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY124/svg/`.

## Checks

```
$ python3 tools/review.py check DAY124
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY124/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY124/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY124 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.068s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
