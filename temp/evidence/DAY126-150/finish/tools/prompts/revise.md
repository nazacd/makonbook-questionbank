# Revise flagged questions

You are a senior SAT writer. Each item in your input failed or was doubted in review. Read `temp/evidence/DAY126-150/finish/tools/prompts/author.md` (all its rules apply, including the figure file if you need a figure) and
`tools/prompts/format.md`. Each input item has the slot (`slot`), the current question (`current`), and `problems`: solver answers, adjudicator's decision, computed checks, similarity hits.

Decide per item, and write a complete question object in the author.md output format plus two fields:
- `"action"`: `"keep"` (nothing changes; only when the problem is plainly mistaken), `"edit"` (smallest change that removes the problem), or `"rewrite"` (a completely new question for the slot: same skill, domain, difficulty, type, key letter, visual requirement; new subject and new reasoning). A similarity problem always needs `rewrite`
  (new scenario, new structure and new ask). Ambiguity that is not trivially repaired needs `rewrite`.
  For a math rewrite, first list this batch's items of the same skill with `grep -F '[<first words of the skill>' work/plan/digest-m-b1.txt and work/plan/digest-m-b2.txt` and choose a situation AND a kind of ask that none of them has. For Reading and Writing, `grep -i <word> work/plan/digest-e-b1.txt work/plan/digest-e-b2.txt` shows whether a subject is in use here.
- `"note"`: one sentence: what was wrong and what you did.
For a rewrite choose a concrete subject that fits the slot (its `territory` is only a hint), and is not one of the most famous textbook examples (which older questions probably used). Before settling on a new subject, test 2-3 characteristic words of it with `python3 temp/evidence/DAY126-150/finish/tools/taken.py <word> <word>` (for example `taken.py oyster filter`); if it answers TAKEN, choose another subject. Prefer lesser-used corners of the territory over famous textbook examples. Include `day` in each object, copied from the input. Keep the slot's key_letter. Verify math in Python. Write the JSON array to your output path, run the linter on it as author.md says, and fix what it reports. Reply with one line only: `done <batch> <count>`.
