# DAY110 report

98 of 98 slots: original questions written by AI for this test (27 + 27 Reading and Writing, 22 + 22 Math). There is no partner source, no printed key and no scan. `original.jsonl` holds the first authored wording; `bank_key` in the records is the author's intended key.

| | green | yellow | red |
|---|---:|---:|---:|
| Final | 98 | 0 | 0 |

Bulk eligible: 98 of 98. Nothing here has been imported or approved.

## Review

- Every question: two independent blind solves (Opus, Sonnet), a separate explanation and classification pass (Sonnet); adjudication (Opus) of every flag; for Math also an independent exact computation that tested every choice.
- A separate adversarial editor pass (Opus) then checked every item, with its key, for false or invented real-world claims, a second defensible answer, unclear wording and figure mismatches; its findings were fixed and re-solved (`evidence/editor-check/`).
- Revised after review or similarity inspection: 18. Adjudicated in their final version: 0.
- Difficulty is an estimate, not a psychometric calibration. The tag is the planned level; it is replaced by the independent classifier's level only when the two are more than one level apart. The classifier, which saw no plan, agreed on 80 of 98 and rated 15 items easier and 3 harder (see audit.csv).

## Unresolved

None.

## Revisions

- english-m1-09 (similarity): The oyster-reef facts repeated another item, so the passage and question are replaced with a text on mummichogs feeding in a flooded salt marsh.
- english-m1-17 (similarity): The swells-and-stars navigation content duplicated another item; replaced with a pronoun agreement question on woven pandanus sails.
- english-m1-22 (similarity): The scenario of burning hazel for basketry repeated two other items, so a new passage about Amazonian dark earth, with a different logical link, replaces it.
- english-m1-23 (similarity): The broad-edge pen explanation duplicated another item; replaced with a sequence transition about gilding a manuscript capital.
- english-m1-25 (similarity): The Inca knotted-cord content duplicated another item; replaced with notes on Chilean arpilleras and a two-part goal.
- english-m1-27 (similarity): The Anna Atkins facts repeated an older item, so the notes and goal are replaced with ones on Karl Blossfeldt's plant photographs as teaching tools.
- english-m2-11 (similarity): The painted-seaside studio story duplicated another item; replaced with a proposal about dating portraits by card corners and a supporting-finding question.
- english-m2-12 (editor): Dev’s awareness was only implied in A and D also changed a daily habit; A now shows Dev noticing, and D no longer involves a habit.
- english-m2-16 (similarity): The Homeric stock-phrase argument duplicated another item; replaced with an inference about what shared arbitrary details in two folktales show.
- english-m2-18 (similarity): The fact about softened sericin and a continuous filament repeated another item, so it is replaced with a subject-verb agreement question on the flightless silk moth.
- english-m2-25 (similarity): The sunken stone disc story duplicated another item; replaced with notes on postage stamps used as Civil War small change.
- english-m2-26 (similarity): The went/goed sequence repeated another item, so the notes and goal are replaced with ones on the order in which children master speech sounds.
- english-m2-27 (similarity): The item reused the air and seawater sound speeds and the contrast from DAY103/english-m1-22, so it was replaced with a new item asking how the male oyster toadfish produces its call.
- math-m1-12 (similarity): The question about a point on a line with slope -7 repeated a DAY106 item, so a new item that interprets a point on a graph of sound’s travel distance replaces it. / The item repeated the point-interpretation task of a DAY103 item; a new item gives the increase in a loudspeaker’s delay and asks for the matching change in its distance.
- math-m1-22 (similarity): Too similar to an item on another day; replaced with a completely new question that compares drawn lengths on two maps of different scale.
- math-m2-02 (similarity): Too similar to an item on another day; replaced with a completely new question about a business that gives a multiple of what students raise, asking for an equation rather than an interpretation.
- math-m2-05 (similarity): Too similar to an item on another day; replaced with a completely new question asking for the mean of three linear expressions in a recycling context.
- math-m2-19 (similarity): The item shared its sentence frame and its y-intercept ask with DAY100/math-m1-19, so it was replaced with a new item that uses the slope of a given model to compare a mooring line’s length under two pulling forces.

## Blueprint

- Reading and Writing M1: Craft and Structure 7, Information and Ideas 7, Standard English Conventions 7, Expression of Ideas 6; easy 13 / medium 12 / hard 2; key letters A7 B6 C7 D7; figures 2
- Reading and Writing M2: Information and Ideas 9, Craft and Structure 7, Standard English Conventions 6, Expression of Ideas 5; easy 9 / medium 15 / hard 3; key letters A7 B6 C7 D7; figures 0
- Math M1: Algebra 8, Advanced Math 7, Geometry and Trigonometry 4, Problem-Solving and Data Analysis 3; easy 13 / medium 7 / hard 2; key letters A4 B4 C4 D4; grid-ins 6; figures 3
- Math M2: Advanced Math 8, Algebra 6, Problem-Solving and Data Analysis 4, Geometry and Trigonometry 4; easy 9 / medium 9 / hard 4; key letters A4 B4 C4 D4; grid-ins 6; figures 2

## Figures (7)

Editable SVG and data specs: `temp/evidence/DAY101-125/DAY110/svg/`.

## Checks

```
$ python3 tools/review.py check DAY110
98 questions: green 98, yellow 0, red 0 | key_correct 98
check: ok (DAY110/questions.jsonl)
exit 0

makonbook-api a66f709bb91615b6fc89175926762980001f67e1, bulk_test.go.txt as internal/practice/partner_offline_test.go
$ REVIEW_JSONL=DAY110/questions.jsonl go test -count=1 ./internal/practice -run '^TestPartnerOffline$' -v
=== RUN   TestPartnerOffline
    partner_offline_test.go:24: DAY110 98 items, 0 yellow
--- PASS: TestPartnerOffline (0.01s)
PASS
ok  	github.com/nazacd/makonbook-api/internal/practice	0.043s
exit 0

structure: {'english module_1': 27, 'english module_2': 27, 'math module_1': 22, 'math module_2': 22}, unique ids 98, figures 7, missing or mismatched assets [] -> ok
```
