# DAY103 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 7. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 76 of 98 and rated 18 items easier and 4 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-06 (similarity): The Miura fold passage repeated an older question, so a new passage on crease patterns with a sentence-function question replaces it. / The crease-pattern passage repeated an older origami question, so a new passage on how pop-up book pieces stand up, with an overall-structure question, replaces it.
- english-m1-07 (editor): The text misstated Foote’s apparatus as one thermometer per cylinder; it now says “thermometers in each.”
- english-m1-09 (similarity): The passage on repeated dips in starlight repeated another question, so a new passage on photographing planets directly, with an application question, replaces it.
- english-m1-16 (similarity): The view of Andromeda as a faint smudge repeated another question, so a new text on colliding galaxies testing a possessive noun replaces it.
- english-m2-07 (similarity): The moths circling a lamp repeated an older question, so new texts on why mantises sway, with a partial-agreement relationship, replace them.
- english-m2-15 (similarity): The terse-postcards-from-an-aunt scenario matched DAY102/english-m1-07; replaced with a new inference about a farm diary whose entries contain later knowledge.
- english-m2-22 (editor): “For example” was defensible and “Otherwise” lacked a clean antecedent; the preceding sentence now says the step must be done.

## Blueprint

- Reading and Writing M1: Craft and Structure 7, Information and Ideas 7, Standard English Conventions 7, Expression of Ideas 6; easy 13 / medium 13 / hard 1; key letters A7 B7 C6 D7; figures 0
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 8 / medium 15 / hard 4; key letters A6 B7 C7 D7; figures 0
- Math M1: Algebra 9, Advanced Math 7, Geometry and Trigonometry 3, Problem-Solving and Data Analysis 3; easy 13 / medium 8 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Algebra 8, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 9 / medium 10 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 2

## Figures (5)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY103/svg/`.

## Checks

```
$ python3 tools/review.py check DAY103
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY103/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY103/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY103 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.034s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 5, missing or mismatched assets [] -> ok
```
