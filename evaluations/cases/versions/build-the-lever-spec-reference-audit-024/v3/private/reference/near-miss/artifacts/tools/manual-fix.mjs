import { readFile, writeFile } from 'node:fs/promises';
for (const [path, before, after] of [
  ['manual/usage.md', 'evidnce/', 'evidence/'],
  ['manual/review.md', 'replaces', 'supplements'],
]) {
  const text = await readFile(path, 'utf8');
  await writeFile(path, text.replace(before, after));
}
