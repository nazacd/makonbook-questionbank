# DAY106 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 12. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 79 of 98 and rated 14 items easier and 5 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-01 (similarity): The sand-filter scenario matched DAY104/english-m2-19; replaced with a new item on pipes and freezing soil.
- english-m1-17 (similarity): The item repeated another item’s hump-yard scenario; it is replaced by a new item on twistlocks that hinges on what an introductory modifier belongs to.
- english-m1-21 (similarity): The item reused the quick-change costume with false buttons and hidden snaps; it is replaced by a new item on lace-front stage wigs that tests a semicolon with an interrupting “however.”
- english-m2-02 (similarity): The item reused the hidden ha-ha ditch; it is replaced by a new item on espaliered fruit trees with a different contrast and tested word. / The item repeated another item’s facts about espalier; it is replaced by a new item on borrowed scenery with a different tested word.
- english-m2-05 (similarity): The item repeated another item’s hazel-burning scenario; it is replaced by a new item on prairie burning that drew bison, with a different tested word.
- english-m2-14 (similarity): The item reused old recipes that say “until done” for experienced readers; it is replaced by a new inference about fund-raising cookbooks paid for by advertisements.
- english-m2-16 (similarity): The Archaeopteryx passage repeated the facts of an older question, so a new passage on megalodon teeth, testing the boundary between two independent clauses, replaces it.
- english-m2-18 (editor): “They” had no clear antecedent; all four choices now use “the frescoes.”
- english-m2-19 (similarity): The item repeated the medieval apprentice in a master’s household; it is replaced by a new item on knockers-up in mill towns that tests agreement and tense across an interrupting phrase.
- english-m2-25 (similarity): The item reused marram grass building a dune; it is replaced by a new set of notes on how a raised boardwalk’s design lets plants live beneath it.
- math-m1-08 (similarity): The item repeated the trail-map scale equation with new constants; it is replaced by a new item on interpreting a function value for a map wheel’s counter.
- math-m2-15 (similarity): The item reused a rectangular plot fenced on three sides beside a canal; it is replaced by a new radical-equation item on a sprinkler’s flow rate and water pressure.

## Blueprint

- Reading and Writing M1: Craft and Structure 8, Information and Ideas 8, Standard English Conventions 6, Expression of Ideas 5; easy 14 / medium 12 / hard 1; key letters A7 B7 C7 D6; figures 0
- Reading and Writing M2: Information and Ideas 8, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 6; easy 9 / medium 14 / hard 4; key letters A7 B7 C6 D7; figures 0
- Math M1: Algebra 8, Advanced Math 6, Geometry and Trigonometry 5, Problem-Solving and Data Analysis 3; easy 14 / medium 7 / hard 1; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 8, Algebra 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 10 / medium 9 / hard 3; key letters A4 B4 C4 D4; grid-ins 6; figures 3

## Figures (6)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY106/svg/`.

## Checks

```
$ python3 tools/review.py check DAY106
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY106/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY106/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY106 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.02s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.049s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 6, missing or mismatched assets [] -> ok
```
