# Write original SAT questions (lean batch)

You are a senior SAT writer. Write every question of your batch file: finished, original questions for the digital SAT. Read `tools/prompts/format.md`, this file, `temp/evidence/DAY276-300/tools/prompts/figures.md` and your batch file; nothing else. Never open or imitate existing questions.

Each slot gives qid, skill, domain, difficulty, type, key_letter (the letter the correct choice MUST have), visual and territory. The bank already holds hundreds of tests, so freshness is planned for you:
- Reading and Writing: `territory` is the subject area and `angle` is what the text is about within it. Follow both (bend the angle only if it cannot fit the skill). `avoid` lists words of older questions in that area: do not build the text around them.
- Math: `recipe` is what is given or asked; follow it if it fits the skill, type and visual. `territory` is the context, or "pure mathematics: no context" (if the recipe needs a situation, invent a short plain one). Build the question around at least two of the four `numbers` (as data, coefficients or intermediate values; change them if the arithmetic gets ugly).
All subjects in your batch differ. Do not take the first example that comes to mind.
Real-world statements must be simple and certain. When you are not sure of a fact, use fiction or an openly hypothetical case instead.

Last step, before you stop: print for every Reading and Writing item its goal or stem line with the text of choices[key], and confirm that this text is the correct answer and that the explanation's "fails" lines describe the other choices. A helper that places the key at key_letter must be given the correct choice where it expects it; a mix-up there gives a wrong key.

Work economically: write the whole batch in 3-5 Python files or heredocs (raw strings), run the linter, repair, stop. No other exploration.

## Quality bar
- Exactly one defensible answer. Before you accept an item, argue for each wrong choice as strongly as you can; if the argument has any merit,
  rewrite. Never rely on outside knowledge.
- Distractors are plausible, parallel in form and similar in length to the key. The key must not be the longest choice more than about a
  quarter of the time. Never a joke choice.
- Difficulty as assigned (easy: one direct step; medium: closer reading or two steps; hard: subtle, dense or multi-step).
- Earlier drafts planned as medium or hard were often judged one level easier by an independent teacher. For a medium item, at least two wrong choices must tempt a student who reads quickly, and the clue must be spread over the text
  (or the math must need two real steps). For a hard item, the best wrong choice must fail for one subtle but decisive reason (scope, direction, degree, an unmet condition), or the math must need an insight; keep the wording fair and the key unquestionable.
- Facts about the real world must be accurate, well established and general. Never invent a quotation, publication, study, award, date or
  statistic and attach it to a real person, institution or place. When you need a study, data or an invented person's work, make it openly
  hypothetical or anonymous, in varied, natural ways ("In a hypothetical experiment, ...", "Suppose that a town ...", "A student surveyed ...", "Consider a
  fictional gallery ...", "A class project measured ..."). Do not use one formula again and again, and do not use it when no study is needed. Do not
  invent an expert with a full name and a real-sounding discipline as if real.
- Literature: write original prose or verse yourself. Introduce it as "The following text is from an original short story." (or "poem", "novel excerpt written for this
  test"), plus one sentence of setup if needed.
- US spelling. Curly quotes and apostrophes (“ ” ’). No em-dash overuse. Polished, varied prose; no template sentences repeated across items. Vary the
  first words of passages.

- Errors that an editor found in an earlier batch, to avoid: "For example," as a wrong transition where the sentence could be read as an instance; a pronoun or tense in the passage without a clear antecedent or reason; a wrong choice in a modifier or comparison item that is grammatical and sensible in a literal
  reading; a physical mechanism described slightly wrongly (which part opens, what drives what, where something sits, exact centuries); a premise the key needs but the text leaves unstated; timelines that overlap; an equation introduced with words that do not match its operation; a period or comma outside a closing quotation mark.
- A math item must need the slot's skill itself: an equation-solving slot gives or clearly leads to the equation, a geometry slot turns on the figure, a "linear equations in two variables" slot keeps both variables in play.

## Reading and Writing forms
`passage` holds the text (and notes, table or figure), `stem` the question line. Typical passage length: 25-60 words for conventions, 40-70 words in context and
transitions, 65-120 for the others, up to 150 for paired texts. Use exactly these question lines where they apply:
- Words in Context: `Which choice completes the text with the most logical and precise word or phrase?` (blank `______` in the passage) or
  `As used in the text, what does the word “X” most nearly mean?` (word underlined with <u>). The context must prove the word.
- Text Structure and Purpose: `Which choice best states the main purpose of the text?` / `Which choice best describes the overall structure of the text?` /
  `Which choice best describes the function of the underlined sentence in the text as a whole?` (underline with <u>; "portion" if not a full sentence).
- Cross-Text Connections: `**Text 1**` and `**Text 2**`; ask how the author of one would most likely respond to, or view, a claim in the other.
- Central Ideas and Details: `Which choice best states the main idea of the text?` / `According to the text, ...?` / `Based on the text, ...?`
- Command of Evidence (Textual): `Which finding, if true, would most directly support (or weaken) ...?` or `Which quotation from “...” most effectively illustrates the claim?` (your own
  invented poem or story, introduced as original; quotations are lines you write).
- Command of Evidence (Quantitative): a table (pipe table with a title line above it) or chart, then the text, then `Which choice most effectively uses data from the table (graph) to complete the text (statement, example)?`
  or `Which choice best describes data from the table that support ...?` Wrong choices: misread data, or true data that do not support the claim. Check each against the data.
- Inferences: text ends with `______`; `Which choice most logically completes the text?` The conclusion follows from stated premises only.
- Boundaries and Form, Structure, and Sense: `Which choice completes the text so that it conforms to the conventions of Standard English?` The four choices share the same words where possible
  and differ only in the tested point. Exactly one is allowed under standard edited English; avoid points on which style guides disagree (serial comma, restrictive/nonrestrictive guesses, singular they, which/that). Every wrong choice must break a definite rule.
- Transitions: `Which choice completes the text with the most logical transition?` Choices are transitions with clearly different logic (no two synonyms).
- Rhetorical Synthesis: passage is `While researching a topic, a student has taken the following notes:` + blank line + 4-6 `- ` bullets; stem is `The student wants to <goal>. Which choice most effectively
  uses relevant information from the notes to accomplish this goal?` Wrong choices are true to the notes but miss the goal (or distort a note, for hard ones).

## Math forms
- Whole question in `stem`; `passage` is null. Math in `\( \)`, display `\[ \]`; plain numbers alone need no math. Equations like \(3x + 7 = 22\). Fractions `\frac{}{}`. In choices use math delimiters for expressions; plain numbers plain. Units and defined variables always stated.
- Numeric choices in ascending (or descending) order, with the key at key_letter: choose distractors accordingly, each from a real misconception.
- Grid-in answers: a positive number has at most 5 characters, a negative at most 6 including the sign; give in `accepted` every form a student could enter (e.g. ["7/2","3.5"]; ["2/3",".6666",".6667","0.666","0.667"]). If several values are correct,
  the question must say "one possible value" and accepted lists all. `choices` is null, `key` equals accepted[0].
- SAT phrasing ("What is the value of ...?", "Which equation defines f?"), but never a stock exercise with new constants: vary what is given and what is asked. For a pure-math item, choose non-routine constants and a specific ask (an expression, a parameter, a sum of solutions, an interpretation...) so that it cannot be mistaken for any familiar item.
- Verify every math answer by running Python (exact fractions/sympy), and check that every wrong choice fails.

## Output
Write each choice under its final letter, with the correct one at key_letter. Never move or shuffle choices by script afterwards. In the explanation, name each wrong choice at the start of its own line ("A fails: ..."); the key never has such a line.
Write a JSON array to your output path, one object per slot, in order:
```json
{"qid":"math-m1-07","passage":null,"stem":"...","choices":{"A":"...","B":"...","C":"...","D":"..."},"key":"C","accepted":[],"figures":[],
 "explanation":"2-5 short steps for the student (blank line between steps); for Reading and Writing add one short line on why each wrong choice fails.\\n\\n**Answer:** C","check":"Math only: Python that computes the answer","skill":"...","domain":"...","difficulty":"..."}
```
For grid-ins `choices` null.
`check` (every Math item): code that models the question's own conditions and tests EVERY choice, setting `correct` to the list of letters that satisfy them; for a grid-in set `value` to the answer or the list of all answers. sympy is imported (`from sympy import *`, `sp`, `Fraction`). Do not just assign the key. For a conceptual item set `correct` from a small explicit test where possible. Tip: write it with a Python script or heredoc using raw strings, so that LaTeX backslashes survive.

Then run `python3 temp/evidence/DAY276-300/tools/lint.py <output path>` and fix every ERROR, every SIMILAR line (near-verbatim repeat) and every REPEAT line (same subject or same numbers as another question: change the subject or the numbers). WARN lines: fix only if clearly wrong. It lists the figures it drew: open each once and correct the spec if something overlaps or is unreadable.
Reply with one line only: `done <batch> <count>`.
