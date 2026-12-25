# DAY201-225: original MakonBook practice tests (lean batch)

- 2,450 questions in 25 tests, all import-ready: green 2449, yellow 1, red 0. `review.py check` and the offline importer pass for every test.
- Two writers per test. Two blind solves of every question. Math answers and every choice computed by the writer's code, run again by a script. One editor pass over Reading and Writing.
- 64 questions repaired in one round: 28 DAY220 keys sat on the wrong letter (the writer's build script moved them; the written choice order was restored by script), 1 capitalization fault in DAY220, 35 editor findings (2 of them repeated subjects). All were solved again and read again.
- The yellow item, DAY218/english-m1-04, has a correct key (D); one solver was unsure.
- Some solvers reused one helper file name in a shared scratch folder and overwrote each other. The solver agent logs were checked: each answer file traces to a single solver.
- The offline importer test was taken from this repo's `temp/bulk_test.go.txt`; makonbook-api has no copy.
- Not done, to save effort: independent explanation and tag checks, an editor pass over Math, similarity review beyond lint.py and repeats.py. Unresolved items: none.
- 87 agents and about 11 million tokens.
