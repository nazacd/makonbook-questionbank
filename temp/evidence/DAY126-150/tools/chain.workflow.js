export const meta = {
  name: 'author-review-chain',
  description: 'Author, blind-solve, explain, compute, adjudicate and rewrite each unit of the assigned practice tests',
  phases: [{ title: 'Author' }, { title: 'Review' }, { title: 'Adjudicate' }, { title: 'Rewrite' }],
}
const R = '/home/user/makonbook-questionbank', T = 'temp/evidence/DAY126-150/tools'
const HALVES = ['english-m1-a', 'math-m1-a', 'english-m1-b', 'math-m1-b', 'english-m2-a', 'math-m2-a', 'english-m2-b', 'math-m2-b']
const ready = args.ready || []            // already authored and taken in: start at review
const units = [...ready, ...(args.units || []), ...(args.days || []).flatMap(d => HALVES.map(h => `DAY${d}.${h}`))]
const MAXR = args.maxRounds ?? 2
const cd = `Work from ${R} (cd there first). `
const VERDICT = { type: 'object', properties: { ok: { type: 'boolean' }, rerun: { type: 'array', items: { type: 'string' } }, revise: { type: 'integer' }, next: { type: 'string' }, note: { type: 'string' } }, required: ['ok', 'rerun', 'revise'] }
const next = u => { const m = u.match(/^(.*)\.r(\d+)$/); return m ? `${m[1]}.r${+m[2] + 1}` : u + '.r1' }
const FILES = {
  solve_a: ['opus', 'tools/prompts/solve.md', 'solve'], solve_b: ['sonnet', 'tools/prompts/solve.md', 'solve'],
  explain: ['sonnet', 'tools/prompts/explain.md', 'explain'], exact: ['sonnet', `${T}/prompts/exact.md`, 'solve'],
}
const step = (u, s, extra = '') => {
  const [model, prompt, inp] = FILES[s]
  return agent(`${cd}Read ${prompt} and follow it exactly. Batch: ${u}. Input: work/${u}/in/${inp}/x.json. Output: work/${u}/out/${s}/x.json.${extra}`, { label: `${s} ${u}`, phase: 'Review', model })
}
const finish = u => agent(`${cd}Run \`python3 ${T}/adapter.py adjudicate ${u}\`.
- If it reports missing or invalid step outputs, stop and return ok=false with rerun = the step names it lists (solve_a, solve_b, explain; "exact" if the exact-check output is missing or its code broken).
- If it prints FLAGGED 0, go on to the last step.
- Otherwise read tools/prompts/adjudicate.md and follow it exactly for every batch file it lists (work/${u}/in/adjudicate/adj-N.json -> work/${u}/out/adjudicate/adj-N.json), doing them yourself one after another. There is no scan: original_csv is the authored text and is the original. "bank_key" is the author's intended key. Judge strictly: a question with two defensible answers is "ambiguous", never key_correct. Keep an issue at severity content only when it truly needs a change.
Last step: run \`python3 ${T}/adapter.py revise ${u}\`. If it reports an invalid adjudication, correct your output file and run it again. Return ok=true, rerun=[], revise = the number it prints after REVISE, and next = the unit name it prints after -> (empty if none).`,
  { label: `adjudicate ${u}`, phase: 'Adjudicate', model: 'opus', schema: VERDICT })

async function review(u) {
  const steps = u.includes('.math') ? ['solve_a', 'solve_b', 'explain', 'exact'] : ['solve_a', 'solve_b', 'explain']
  await parallel(steps.map(s => () => step(u, s)))
  for (let k = 0; k < 3; k++) {
    const v = await finish(u)
    if (!v) return { ok: false, note: 'adjudicator unavailable' }
    if (v.ok) return v
    const again = v.rerun.map(s => s.split(/[ :]/)[0]).filter(s => FILES[s])
    if (!again.length) return v
    await parallel(again.map(s => () => step(u, s, ` Your previous output is missing or failed the check. If work/${u}/errors/${s}/x.txt exists, fix every error listed there, keeping everything else.`)))
  }
  return { ok: false, note: 'review outputs still invalid' }
}
const author = u => agent(`${cd}Read ${T}/prompts/author.md and follow it exactly. UNIT = ${u}.`, { label: `author ${u}`, phase: /\.r\d+$/.test(u) ? 'Rewrite' : 'Author', model: 'opus', effort: 'medium' })

return await parallel(units.map(u0 => async () => {
  let u = u0
  for (let i = 0; ; i++) {
    const a = i === 0 && ready.includes(u) ? 'done' : await author(u)
    if (!a || !/done/i.test(a)) return { unit: u, state: 'author incomplete', note: String(a).slice(0, 300) }
    const v = await review(u)
    if (!v.ok) return { unit: u, state: 'review incomplete', note: v.note || '' }
    if (!v.revise) return { unit: u, state: 'verified' }
    if (i >= MAXR) return { unit: u, state: `pending ${v.revise}` }
    u = v.next || next(u)
  }
}))
