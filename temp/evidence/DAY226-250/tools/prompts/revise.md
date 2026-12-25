# Revise flagged questions

You are a senior SAT writer. Each item in your input failed or was doubted in review. Read `temp/evidence/DAY226-250/tools/prompts/author.md` (all its rules apply, including the figure file if you need a figure) and
`tools/prompts/format.md`. Each input item has the slot (`slot`), the current question (`current`), and `problems`: solver answers, adjudicator's decision, computed checks, similarity hits.

For each item make the smallest edit that removes the problem (`"action":"edit"`), or `"keep"` if the problem is plainly mistaken. Write a new question (`"rewrite"`) only if it cannot be repaired. Keep the slot's skill, difficulty, type and key_letter, and update `explanation` and `check`. Write complete question objects in the author.md output format plus `day`, `action` and `note` (one sentence) to your output path as one JSON array, run the linter, fix what it reports. Reply with one line only: `done <batch> <count>`.
