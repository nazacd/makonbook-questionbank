# Lean batch tools (DAY201 and later)

`sh temp/evidence/lean-tools/setup.sh 201 225` prepares 25 tests by script, without agents: it copies these tools to `temp/evidence/DAY201-225/tools`, fills in the range, and plans every question.

Variety, by script:
- `territories.py`: seven separate sets of topic areas; each batch of 25 from DAY201 on uses the next set.
- `variety.py`: gives each Reading and Writing question an angle (no area and angle pair twice in a batch) and words of older questions to avoid; gives each Math question a recipe and numbers to build around.
- `repeats.py`: finds questions with the same subject, or the same numbers, answer and skill, as a question from DAY101 on or in the batch. `lint.py` shows them to the writer; after writing, `python3 .../repeats.py` sends what is left to the repair round.

Then: `wf-author.js` (write), `authored.py prep`, `editin.py`, `repeats.py`, `wf-review.js` (solve and edit), `authored.py problems` and `split`, `changed.py`, `authored.py finalize`, `commit.sh`.
