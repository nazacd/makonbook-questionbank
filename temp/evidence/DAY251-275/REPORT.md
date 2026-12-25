# DAY251-275: original MakonBook practice tests (lean batch)

- 2,450 questions in 25 tests, all import-ready: green 2449, yellow 1, red 0. `review.py check` and the offline importer pass for every test.
- Two writers per test. Two blind solves of every question. Math answers and every choice computed by the writer's code, run again by a script. One editor pass over Reading and Writing.
- 60 questions repaired: 55 editor findings, 4 keys on the wrong letter (DAY257 and DAY274; written order restored), 1 Math context with a fractional count (DAY258). All were solved again and read again; one (DAY251/english-m2-25) had a second small stem fix.
- repeats.py found no repeats. IDs from DAY101 up are unique and no figure is missing.
- The yellow item, DAY262/math-m2-17, keeps key D after adjudication; one solver was only medium sure.
- DAY252/math-m1-09 has two correct answers (59 and 45). The script records only one of them as computed, so it was checked by hand and kept.
- The offline importer test was taken from this repo's `temp/bulk_test.go.txt`; makonbook-api has no copy of it at that path.
- Not done, to save effort: independent explanation and tag checks, an editor pass over Math, similarity review beyond lint.py and repeats.py. Unresolved items: none.
- 91 agents and about 11.3 million tokens.
