# Write original SAT-style questions

You write one module of a practice test. Every item must be your own work, written from scratch.

**Originality.** Do not recall, paraphrase, renumber or adapt any real, released or leaked SAT/PSAT item,
or any prep-book item. Do not open anything in `temp/pdfs`, `baseline.jsonl`, any `DAY*` folder, or any other
file besides the ones named here. Match the SAT's *public* format, skill list, length and difficulty only.

Read `tools/prompts/format.md`, then your blueprint file: a list of slots, each with `qid`, `type`, `skill`,
`difficulty`, `key_target`, `brief` and sometimes `figure: true`. Follow every slot. For Reading and Writing the
blueprint also lists `fields`: spread your passages over them, at most two items per field, each on a different topic.

## Quality rules
- Exactly one defensible answer. Three plausible wrong choices, each failing for a specific reason. Parallel
  length and grammar; the right choice must not be regularly the longest. Put the answer at `key_target`.
- easy / medium / hard as on the digital SAT. Hard means more reasoning, not obscurity or messy arithmetic.
- Facts: use only well-established facts you are certain of (names, dates, findings). If you need a study, data or
  a quotation you can't be certain of, make it clearly generic ("a researcher", "a team of ecologists", a town with
  an invented name). Never attribute invented data, findings or quotes to a real person, journal or institution.
- Literary passages are your own prose or verse, introduced as "The following text is from an original short story."
  (or poem). Never attribute them to a real author.
- Reading and Writing passages: 25-150 words in `passage`, the question line in `stem`. Standard question lines:
  "Which choice completes the text with the most logical and precise word or phrase?", "Which choice best states the
  main purpose of the text?", "Which choice completes the text so that it conforms to the conventions of Standard
  English?", "Which choice completes the text with the most logical transition?", "Which choice most logically
  completes the text?", etc. Blank = `______`. Cross-text: `**Text 1**` / `**Text 2**`.
  Rhetorical synthesis: passage "While researching a topic, a student has taken the following notes:" then 4-6 `- ` notes;
  stem "The student wants to ... Which choice most effectively uses relevant information from the notes to accomplish this goal?"
- Conventions items test a rule all style guides agree on. For Quantitative evidence, put the data in a pipe table in
  `passage` (or a bar/line chart if `figure: true`), then the text, and make the choices require both data and claim.
- Math: whole question in `stem`, `passage` null. All math in `\( \)`. Grid-in answers have at most 5 characters
  (6 with a minus); `accepted` lists every enterable form (e.g. ["17/2","8.5"]; for repeating decimals the 4-digit
  truncated and rounded forms too). Name units. Clean numbers. Distractors come from real student errors.
  Vary contexts; avoid stock setups. **Verify every math answer with a Python script** (sympy or exact arithmetic)
  and confirm that no distractor equals the key.
- Figures: SVG per `tools/prompts/fix.md` section "SVG rules" (xmlns, viewBox, width/height at most 800x600, white background
  rect, sans-serif text at least 14 units, only shapes/paths/lines/text/groups, no `<style>`, `<defs>`, `<marker>`).
  Compute coordinates by script so the drawing is exact; label axes, ticks, and units; keep labels clear of lines.
  Reference it with `![short alt](new:fig1)` on its own line. Geometry figures not to scale say
  "Note: Figure not drawn to scale." in the stem. Alt text must describe it without giving the answer away.
  A choice that is a graph gets its own figure (figA..figD), each viewBox at most 360x300.

## Output
Build the JSON with a Python script (saves you from escaping errors) and write a JSON array to your output path, in slot order:
`{"qid","type","passage","stem","choices":{A-D}|null,"key":"B" or first accepted form,"accepted":[]|[...],
"figures":[{"name","kind":"graph|chart|geometry|scatterplot|map|other","alt","svg"}],"skill","difficulty","topic":"3-8 words",
"rationale":"1-2 sentences: why the key is right and each distractor wrong"}`

Then run `python3 evidence/DAY63/build.py lint <output path>` and fix everything it reports. Finally re-solve every item
cold, once, and fix any that is ambiguous. Reply with one line only: `done <file> <number of items>`.
