# DAY109 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 12. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 79 of 98 and rated 16 items easier and 3 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-06 (similarity): The salmon and fish-ladder subject repeated another item, so the passage and choices are replaced with a text on temperature layers in reservoirs.
- english-m1-20 (similarity): The passage repeated the sauerkraut account of another item; replaced it with a new one on vinegar that tests a colon introducing a noun phrase.
- english-m1-22 (similarity): The passage repeated the painted-lake backdrop scenario of another item; replaced it with a new one on dating portraits from studio cards that tests contrast.
- english-m1-27 (similarity): The Mira comparison-star scenario duplicated another item; replaced with a new contrast between Algol and Betelgeuse.
- english-m2-06 (similarity): The Australian cool-season burning passage duplicated another item; replaced with a function question on tending sedge patches for basket weaving.
- english-m2-08 (similarity): The argument about casts preserving weathered details repeated an older item, so it is replaced with a text on playable replicas of old flutes.
- english-m2-16 (similarity): The idea of a chart reversed as if seen from outside a globe repeated a DAY104 passage, so a new sentence about a different atlas and a different punctuation point replaces it.
- english-m2-17 (similarity): The apprentice-in-a-master’s-household scenario duplicated another item; replaced with a new sentence on typesetters that tests closing a paired comma.
- english-m2-22 (similarity): The astrolabe procedure repeated another item, so it is replaced with a text on medieval Easter tables and a transition that introduces a justification.
- english-m2-26 (similarity): The contrast between alum and iron on madder repeated a DAY105 item, so new notes and a new goal about logwood dye replace it.
- math-m1-03 (similarity): The oak-growth evaluation duplicated another item; replaced with a decreasing gap between a trunk and its guard, asking when the gap reaches zero.
- math-m1-12 (classification): The old item had only one unknown, so it is replaced with a two-variable equation for a shop's spending on paper and toner.

## Blueprint

- Reading and Writing M1: Information and Ideas 9, Craft and Structure 6, Standard English Conventions 6, Expression of Ideas 6; easy 14 / medium 12 / hard 1; key letters A7 B7 C6 D7; figures 1
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 10 / medium 14 / hard 3; key letters A6 B7 C7 D7; figures 0
- Math M1: Algebra 8, Advanced Math 8, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 2; easy 14 / medium 7 / hard 1; key letters A4 B4 C5 D4; grid-ins 5; figures 3
- Math M2: Algebra 8, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 10 / medium 9 / hard 3; key letters A4 B4 C5 D4; grid-ins 5; figures 2

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY109/svg/`.

## Checks

```
$ python3 tools/review.py check DAY109
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY109/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY109/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY109 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.038s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
