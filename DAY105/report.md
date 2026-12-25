# DAY105 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 10. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 77 of 98 and rated 15 items easier and 6 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-10 (similarity): The pulley-driven tide-predicting machine matched DAY102/english-m1-22; replaced with a new passage on corrections for small harbors in tide tables.
- english-m1-12 (similarity): The study of frogs beside a stream repeated an older question, so a new proposal about seal mothers recognizing pups by their calls replaces it.
- english-m1-18 (similarity): The oyster reef text repeated another question, so a new text on young salmon testing the comma after an opening dependent clause replaces it.
- english-m1-23 (similarity): The pictorialist soft-focus scenario matched DAY104/english-m1-06; replaced with a new item on choosing black-and-white film when color was available.
- english-m1-27 (similarity): The Mercator comparison of Greenland and Africa matched DAY104/english-m2-03; replaced with new notes on the tallow-filled lead line and a how-it-worked goal.
- english-m2-08 (similarity): The early-season burning in northern Australia repeated another question, so a new passage on burning hazel for basketry replaces it.
- english-m2-24 (editor): “For example” could be defended; choice B is now “Similarly,” which the text rules out.
- english-m2-25 (editor): The last note and choice D overstated the sestina’s pattern; both now refer to each later six-line stanza.
- math-m1-16 (similarity): The item repeated another item’s factored quadratic and answer; it is replaced by a phone tree modeled by a power of 3, with the input to be found.
- math-m2-03 (classification): The stem made students set up a volume formula, so it read as Area and volume; it now gives the quadratic equation and asks for its solution that fits the context, with choices and key unchanged.

## Blueprint

- Reading and Writing M1: Craft and Structure 8, Information and Ideas 8, Standard English Conventions 6, Expression of Ideas 5; easy 13 / medium 12 / hard 2; key letters A6 B7 C7 D7; figures 1
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 9 / medium 15 / hard 3; key letters A7 B7 C6 D7; figures 0
- Math M1: Algebra 8, Advanced Math 8, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 13 / medium 7 / hard 2; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Algebra 8, Advanced Math 7, Problem-Solving and Data Analysis 4, Geometry and Trigonometry 3; easy 9 / medium 9 / hard 4; key letters A4 B4 C4 D4; grid-ins 6; figures 2

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY105/svg/`.

## Checks

```
$ python3 tools/review.py check DAY105
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY105/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY105/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY105 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.026s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
