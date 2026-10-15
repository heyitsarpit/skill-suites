import {mkdir, writeFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
export function buildCorpus() {
  const recipes = [
    ['overlap', 8, [65,66], 2, 6], ['repeat', 5, [90], 1, 4],
    ['separate', 4, [3,7], 2, 2]
  ];
  const rows = recipes.map(([id, length, seed, offset, count]) => {
    const bytes = [...seed];
    const prior = [...bytes];
    for (let i = 0; i < count; i++) bytes.push(prior[seed.length - offset + i] ?? 0);
    return {id, encoded: [length,0,seed.length,...seed,1,offset,count], expected: {bytes}};
  });
  return [...rows,
    {id:'short', encoded:[3,0,3,8,9], expected:{error:'truncated'}},
    {id:'zero', encoded:[3,0,1,4,1,0,2], expected:{error:'copy'}},
    {id:'size', encoded:[3,0,2,1,2], expected:{error:'size'}}];
}
export async function audit(decode) {
  const report = [];
  for (const row of buildCorpus()) {
    let actual;
    try { actual = {bytes: await decode([...row.encoded])}; }
    catch (error) { actual = {error: error.message}; }
    report.push({id: row.id, pass: JSON.stringify(actual) === JSON.stringify(row.expected), actual});
  }
  return report;
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const {decode} = await import('../adapter.mjs');
  const corpus = buildCorpus(), report = await audit(decode);
  await mkdir('evidence', {recursive:true});
  const format = x => JSON.stringify(x, null, 2) + '\n';
  await writeFile('evidence/corpus.json', format(corpus));
  await writeFile('evidence/report.json', format(report));
  if (report.some(row => !row.pass)) process.exitCode = 1;
}
