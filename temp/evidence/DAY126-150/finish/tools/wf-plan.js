export const meta = { name: 'plan-151-175', description: 'Subjects per territory, then seeds per skill group for DAY126-150', phases: [{ title: 'Plan' }] }
const R = 'Read temp/evidence/DAY126-150/finish/tools/prompts/', jobs = []
for (const i of args.topics || []) jobs.push([`topics:${i}`, `${R}topics.md and follow it exactly. Batch: topics-${i}. Input: work/plan/topics-${i}.json. Output: work/plan/topics-${i}.out.json.`])
for (const g of args.groups || []) jobs.push([`plan:${g}`, `${R}plan.md and follow it exactly. Name: ${g}. Slot file: work/plan/${g}.json. Skill block: read work/plan/block-${g}.txt. Output: temp/evidence/DAY126-150/finish/seeds/${g}.json.`])
if (args.dups) jobs.push(["topic overlaps", `${R}topicdups.md and follow it exactly.`])
return await parallel(jobs.map(([label, prompt]) => () => agent(prompt + '\nThe repository /home/user/makonbook-questionbank is your working directory. Other planners run at the same time: put scratch files only in work/plan/ with names that start with your batch name.', { label, phase: 'Plan', model: 'opus', effort: 'medium' })))
