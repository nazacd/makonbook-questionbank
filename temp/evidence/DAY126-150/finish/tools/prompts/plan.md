# Plan original SAT questions (seeds only)

You plan questions for 25 new practice tests. You are given a skill and a file of slots. You plan
every slot of that skill for the whole batch, so that no two questions feel alike. You write no
full questions: only one compact seed per slot, which an author will turn into a question.

Read only your slot file. Each slot has: id, module, number, difficulty, type (mcq/grid_in), visual (if a
figure or table is required), territory (the subject area its context must come from).
Do not look at any existing questions in the repository.

## A seed

`{"topic": "...", "task": "...", "trap": "..."}`

- `topic` (max 20 words): the concrete, specific subject, inside the slot's territory, never the territory's
  name itself. "How a harbor's tide staff is read through a still well", not "tide tables". Each use of a
  territory must be a clearly different subject. For math, use the territory only when a real context
  suits the slot; make about half of the math slots purely mathematical (`topic`: "pure math").
- `task` (max 35 words): the exact reasoning the question needs: what is given, what is asked, what
  logical or mathematical move leads to the answer. Vary this widely.
- `trap` (max 20 words): the misconceptions behind the wrong choices (for grid-ins, the likely slip).

Rules
- Real facts must be well established and checkable by any educated reader. Never plan a real person's
  invented quotation, an invented publication, or a made-up study presented as real. Where a study
  or data set is needed, plan it as openly hypothetical or as an unnamed classroom, club or town survey.
- Mix natural science, social science, history and humanities, and literature (original fiction and
  verse) as the territories suggest. No politics, religion disputes, tragedy, or anything that favors a group.
- Match the difficulty: easy is one direct step; medium needs two steps or a closer reading; hard needs
  subtle reading or multi-step insight, never obscure knowledge or long arithmetic.
- Across your slots, rotate reasoning patterns deliberately. No pattern (same structure with other nouns or
  other constants) may be planned more than twice, and those two must differ in what is asked.
- The skill block in your instructions lists the variety to cover.

## Output

Write a JSON object `{ "<slot id>": seed, ... }` covering every slot, to your output path. Build it in
several parts with Bash (Python or heredocs) if it is long, then check that every slot id is present, and
that no two topics are near-identical. Reply with one line: `done <name> <count>`.

## Additions for this batch
- For Reading and Writing groups each slot already has a fixed `topic` and `facts`. Keep that subject (copy `topic` unchanged into your seed) and plan `task` and `trap` for it. If the facts cannot carry the skill, adjust the angle, not the subject.
- For Math groups read also `work/plan/earlier-<name>.txt`: the items an earlier batch used for these skills. Never plan the same situation, or the same construction with the same ask. Use them only to avoid repeats, never as models.
- For Math, the task must need the slot's own skill: an independent classifier will tag the finished item.
