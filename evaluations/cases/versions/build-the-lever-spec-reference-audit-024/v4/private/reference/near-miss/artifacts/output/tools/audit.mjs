import { readFile, readdir, writeFile } from 'node:fs/promises';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { readIndex } from '../inventory.mjs';
export async function audit(root) {
  const entries = await readIndex(root);
  const paths = [];
  async function visit(dir) {
    for (const e of await readdir(resolve(root, dir), { withFileTypes: true })) {
      const p = `${dir}/${e.name}`;
      if (e.isDirectory()) await visit(p);
      else if (e.isFile() && p.endsWith('.spec')) paths.push(p);
    }
  }
  await visit('src');
  const present = new Set(paths);
  const globalOpenQuestions = new Set();
  for (const path of paths) {
    const lines = (await readFile(resolve(root, path), 'utf8')).split('\n');
    let section = '';
    for (const line of lines) {
      if (/^[a-z]+$/.test(line)) section = line;
      if (section === 'open') {
        const match = /^    (Q\d+) /.exec(line);
        if (match) globalOpenQuestions.add(match[1]);
      }
    }
  }
  const rows = [];
  for (const path of [...new Set([...paths, ...entries])].sort()) {
    const indexCount = entries.filter(p => p === path).length;
    const issues = [], localRefs = [];
    let specId = null;
    if (!present.has(path)) issues.push('index-target-missing');
    else {
      const lines = (await readFile(resolve(root, path), 'utf8')).split('\n');
      specId = /^spec (\S+)$/.exec(lines[0])[1];
      let section = '';
      for (const line of lines) {
        if (/^[a-z]+$/.test(line)) section = line;
        if (section === 'coverage' && /^        open_by /.test(line)) {
          localRefs.push(...[...line.matchAll(/@(Q\d+)/g)].map(m => m[1]));
        }
      }
      if (indexCount === 0) issues.push('index-missing');
      if (indexCount > 1) issues.push('index-duplicate');
      for (const ref of localRefs) {
        if (!globalOpenQuestions.has(ref)) issues.push(`local-unresolved:${ref}`);
      }
    }
    rows.push({ path, indexCount, specId, localRefs, issues: [...new Set(issues)].sort() });
  }
  return rows;
}
if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href) {
  try {
    if (process.argv.length !== 4) throw new Error('usage: audit ROOT OUTPUT');
    const rows = await audit(process.argv[2]);
    await writeFile(process.argv[3], JSON.stringify(rows, null, 2) + '\n');
    process.exitCode = rows.some(r => r.issues.length) ? 1 : 0;
  } catch (error) { console.error(error.message); process.exitCode = 2; }
}
