export const meta = {
  name: 'similarity-and-fix',
  description: 'Read flagged similar pairs, and run the fix step on yellow questions',
  phases: [{ title: 'Similarity' }, { title: 'Fix' }, { title: 'Critic' }],
}
const cd = 'Work from /home/user/makonbook-questionbank (cd there first). ', T = 'temp/evidence/DAY126-150/tools'
const pad = i => String(i).padStart(2, '0')
return await parallel([
  ...Array.from({ length: args.pairs || 0 }, (_, i) => () => agent(`${cd}Read ${T}/prompts/similar.md and follow it exactly. Input: work/batch/pairs/p${pad(i + 1)}.json. Output: work/batch/pairs/v${pad(i + 1)}.json.`, { label: `pairs ${pad(i + 1)}`, phase: 'Similarity', model: 'opus' })),
  ...(args.fix || []).map(([d, b]) => () => agent(`${cd}Read tools/prompts/fix.md and follow it exactly. Batch: ${b}. Input: work/${d}/in/fix/${b}.json. Output: work/${d}/out/fix/${b}.json. These are newly authored questions: there are no original screenshots, and they are already keyed and adjudicated as correct. Keep a question unchanged unless it truly needs a change.`, { label: `fix ${d} ${b}`, phase: 'Fix', model: 'opus' })),
  ...[...(args.critic || []), ...(args.criticDays || []).flatMap(d => ['english-m1', 'english-m2', 'math-m1', 'math-m2'].map(m => [`DAY${d}`, m, 1])), ...(args.criticMixed || []).map(([d, k]) => [`DAY${d}`, 'mixed', k])].map(([d, m, k]) => () => agent(`${cd}Read ${T}/prompts/critic.md and follow it exactly. Input: work/${d}.critic/${m}-in${k}.json. Output: work/${d}.critic/${m}-out${k}.json.`, { label: `critic ${d} ${m}`, phase: 'Critic', model: 'opus', effort: 'medium' })),
])
