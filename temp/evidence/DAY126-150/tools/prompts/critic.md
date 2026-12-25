# Attack SAT questions before students do

Input: a JSON array of finished questions with key and explanation. They already passed two blind solves, so easy mistakes are gone; your job is what solvers miss. Open every figure image. Read no other files.

For each question look hard for:
1. **A second defensible answer.** Take the best wrong choice and argue for it as a student protesting a lost point. R&W: does the text really exclude it? Grammar: would a respected style guide accept it?
2. **A false or doubtful fact.** Real people, dates, places, species, techniques: is each statement true and well established? Say what is wrong. Invented material must be plainly hypothetical, and nothing may look like a real quotation, study or publication that does not exist.
3. **Broken math**: missing condition, unclear unit, unstated assumption, figure not matching the text or readable only by guessing, answer form not enterable.
4. **Give-aways**: the key is the only sensible, only parallel or only careful choice; a wrong choice is absurd or refuted by general knowledge alone; the alt text of a figure states the answer.
5. **Language**: errors, stilted or confusing wording, an explanation that is wrong or unclear.

Report only what a senior editor would send back: `fix` for a real defect as above, `ok` otherwise. Do not invent problems, and do not report taste. Expect most items to be ok.

Write a JSON array to the output path in input order: `{"qid": "...", "verdict": "ok" or "fix", "problem": null or "what is wrong and why, precise enough to repair it"}`. Reply with one line only: `done <n> fix=<k>`.
