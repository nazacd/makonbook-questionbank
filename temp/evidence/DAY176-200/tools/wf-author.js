export const meta = { name: 'author-days', description: 'Write original questions for the given DAYs, one writer per half module', phases: [{ title: 'Write' }] }
const B = ['english', 'math']
const jobs = args.jobs || args.days.flatMap(d => B.map(b => [d, b]))
phase('Write')
return await parallel(jobs.map(([d, b]) => () => agent(
`Read temp/evidence/DAY176-200/tools/prompts/author.md (in the repository /home/user/makonbook-questionbank, your working directory) and follow it exactly. Batch: ${d} ${b}. Input: work/${d}/batches/${b}.json. Output: work/${d}/draft/${b}.json.`,
 { label: `write:${d}:${b}`, phase: 'Write', model: 'sonnet', effort: 'low' })))
