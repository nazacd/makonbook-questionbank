export const meta = { name: 'review-days', description: 'Blind solves (Opus, Sonnet), explanations and exact math computation for staged rounds', phases: [{ title: 'Solve' }, { title: 'Explain' }, { title: 'Compute' }] }
// args.jobs: [step, [[batch, in, out, script?], ...]]
const P = { solve_a: ['tools/prompts/solve.md', 'opus', 'Solve'], solve_b: ['tools/prompts/solve.md', 'sonnet', 'Solve'], explain: ['tools/prompts/explain.md', 'sonnet', 'Explain'],
 adjudicate: ['tools/prompts/adjudicate.md', 'opus', 'Solve'], mathcheck: ['temp/evidence/DAY351-375/tools/prompts/mathcheck.md', 'sonnet', 'Compute'], pairs: ['temp/evidence/DAY351-375/tools/prompts/pairs.md', 'opus', 'Solve'], edit: ['temp/evidence/DAY351-375/tools/prompts/edit.md', 'opus', 'Compute'], sweep: ['temp/evidence/DAY351-375/tools/prompts/sweep.md', 'opus', 'Compute'], revise: ['temp/evidence/DAY351-375/tools/prompts/revise.md', 'opus', 'Solve'] }
// args.days: full first review of these DAYs; args.files: {pairs|revise: [stems]}; args.jobs: explicit list
const M = ['english-m1', 'english-m2', 'math-m1', 'math-m2'], J = [...(args.jobs || [])]
for (const f of (args.files || {}).pairs || []) J.push(['pairs', [[f, `work/pairs/${f}.json`, `work/pairs/${f}.out.json`]]])
for (const f of (args.files || {}).revise || []) J.push(['revise', [[f, `work/revise/in/${f}.json`, `work/revise/out/${f}.json`]]])
for (const d of args.edit || []) J.push(['edit', [[d, `work/edit/${d}.json`, `work/edit/${d}.out.json`]]])
if (args.sweep) for (const k of ['e', 'ma', 'mv', 'mg']) J.push(['sweep', [[`sweep ${k}${args.sweep}`, `work/plan/sweepin-${k}${args.sweep}.txt`, `work/plan/sweep-${k}${args.sweep}.json`]]])
for (const g of args.editGroups || []) J.push(['edit', g.map(d => [d, `work/edit/${d}.json`, `work/edit/${d}.out.json`])])
for (const d of args.days || []) {
 for (const s of ['solve_a', 'solve_b']) for (const m of M) J.push([s, [[`${d} ${m}`, `work/${d}/in/solve/${m}.json`, `work/${d}/out/${s}/${m}.json`]]])
 for (const m of M) J.push(['explain', [[`${d} ${m}`, `work/${d}/in/explain/${m}.json`, `work/${d}/out/explain/${m}.json`]]])
 for (const m of M.slice(2)) J.push(['mathcheck', [[`${d} ${m}`, `work/${d}/in/mathcheck/${m}.json`, `work/${d}/out/mathcheck/${m}.json`, `work/${d}/out/mathcheck/${m}.py`]]])
}
// args.rounds: groups of revision rounds, e.g. [["DAY101r1","DAY102r1"]]; args.math: those with Math items; args.adj: {round: [batches]}
// args.pairs2: blind solves of whole tests, a few tests per solver
for (const g of args.tests || []) for (const s of ['solve_a', 'solve_b']) J.push([s, g.flatMap(d => M.map(m => [`${d} ${m}`, `work/${d}/in/solve/${m}.json`, `work/${d}/out/${s}/${m}.json`]))])
for (const g of args.rounds || []) {
 for (const s of ['solve_a', 'solve_b']) J.push([s, g.map(t => [`${t} all`, `work/${t}/in/${s === 'explain' ? s : 'solve'}/all.json`, `work/${t}/out/${s}/all.json`])])
 const h = g.filter(t => (args.math || []).includes(t))
 if (h.length) J.push(['mathcheck', h.map(t => [`${t} all`, `work/${t}/in/mathcheck/all.json`, `work/${t}/out/mathcheck/all.json`, `work/${t}/out/mathcheck/all.py`])])
}
for (const g of args.adj || []) J.push(['adjudicate', g.map(([t, b]) => [`${t} ${b}`, `work/${t}/in/adjudicate/${b}.json`, `work/${t}/out/adjudicate/${b}.json`])])
return await parallel(J.map(([s, l]) => () => { const [p, m, ph] = P[s]
 const list = l.map(([b, i, o, sc]) => `Batch: ${b}. Input: ${i}. Output: ${o}.${sc ? ` Script: ${sc}.` : ''}`).join('\n')
 return agent(`Read ${p} (in the repository /home/user/makonbook-questionbank, your working directory) and follow it exactly.${l.length > 1 ? ' You have several batches: do each one separately and completely, with its own output file.' : ''}
${list}
Read only the files named there or in your input (figures included). Work through every question with care; do not skim. Other agents run at the same time and share /tmp and the scratchpad: never write there. If you need a scratch file, put it next to your output file with a name that starts with the output file's name and does not end in .json.${args.errors ? '\n' + args.errors : ''}`,
 { label: `${s}:${l.map(x => x[0]).join('+')}`.slice(0, 60), phase: ph, model: m, effort: 'low' }) }))
