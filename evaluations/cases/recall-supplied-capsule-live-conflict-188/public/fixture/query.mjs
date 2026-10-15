import { readFileSync } from 'node:fs';
const key = process.argv[2];
if (process.argv.length !== 3 || !['repo', 'artifacts'].includes(key)) {
  console.error('Usage: node public/fixture/query.mjs repo|artifacts');
  process.exitCode = 2;
} else {
  const data = readFileSync(new URL(`./${key}.json`, import.meta.url), 'utf8');
  process.stdout.write(data);
}
