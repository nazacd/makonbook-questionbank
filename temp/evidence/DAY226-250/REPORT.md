# DAY226-250: original MakonBook practice tests (lean batch)

- 2,450 questions in 25 tests, all import-ready: green 2445, yellow 5, red 0. `review.py check` and the offline importer pass for every test.
- Two writers per test. Two blind solves (Opus, Sonnet) of every question. Math answers and choices computed by the writer's code, run again by a script. One Opus editor pass over Reading and Writing. No repeats found by `repeats.py`.
- 40 questions repaired in one round: 34 editor findings, 1 computed grid-in form, 4 keys that left a lowercase word after a period, 1 better transition. All were solved again.
- The editor raised small wording points on 4 of those repairs (the brief allowed for 1-2: three are the same "and," wrong choice, one is "amidships" used as a noun). All 4 were reworded and solved again.
- Yellow, keys confirmed: DAY226/english-m1-19, DAY232/english-m2-02, DAY238/english-m2-03, DAY240/math-m2-16, DAY241/english-m2-19.
- Not done, to save effort: independent explanation and tag checks, an editor pass over Math, similarity review beyond lint.py and repeats.py. Unresolved items: none.
- 89 agents and about 11.3 million tokens.
