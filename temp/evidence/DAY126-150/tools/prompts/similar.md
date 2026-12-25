# Decide whether two SAT questions repeat each other

Input: a JSON array of pairs. `new` is a newly written question, `other` an existing or another new one; `flags` says why a script paired them. For each pair decide:
- `repeat`: a student who has done one would recognise the other or could answer it by the same memorised steps: the same passage or facts tested the same way; the same mathematical structure with the same question and only constants, letters or nouns changed; the same answer choices for the same idea; the same figure with other numbers.
- `distinct`: only the skill, the standard SAT stem, a common formula, a common word list (for example the same transitions or verb forms) or the broad subject is shared, while the passage, reasoning, structure or what is asked differs. Very short pure-math items (one-step equations, evaluate a function) are distinct only if the form of the expression or the thing asked differs.
Judge the content, not the score. Read only your input file.

Write a JSON array to the output path, in input order: `{"new": "<new.id>", "other": "<other.id>", "decision": "repeat|distinct", "reason": "one short sentence"}`. Reply with one line only: `done <n>`.
