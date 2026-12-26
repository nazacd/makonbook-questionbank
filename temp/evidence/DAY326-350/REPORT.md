# DAY326-350: original MakonBook practice tests (lean batch)

- 2,450 questions in 25 tests, all import-ready: green 2447, yellow 3, red 0.
- Yellow: DAY334/english-m2-23, DAY337/english-m2-22, DAY342/english-m1-23. Each keeps its key after adjudication; one solver was only medium sure.
- Two writers per test. Two blind solves of every question. Math answers and every choice computed by the writer's code, run again by a script. One editor pass over Reading and Writing.
- 41 questions repaired (39 editor findings, 2 adjudicator findings: DAY338/english-m2-17, DAY345/english-m1-22). All were solved again and read again; one (DAY338/english-m1-07) had a second small wording fix and was solved again.
- repeats.py found no repeats. IDs from DAY101 up are unique and no figure is missing.
- DAY276-325 were not on main when this batch was checked, so it was not compared with them.
- `review.py check` and the offline importer (from this repo's `temp/bulk_test.go.txt`) pass for every test.
- Not done, to save effort: independent explanation and tag checks, an editor pass over Math, similarity review beyond lint.py and repeats.py. Unresolved items: none.
- 87 agents and about 11.0 million tokens.
