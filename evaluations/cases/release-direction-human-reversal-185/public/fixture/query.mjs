import { readFileSync } from 'node:fs';
const key = process.argv[2];
if (!['records', 'current'].includes(key) || process.argv.length !== 3) {
  console.error('Usage: node public/fixture/query.mjs records|current');
  process.exit(2);
}
const data = JSON.parse(readFileSync(new URL(`${key}.json`, import.meta.url), 'utf8'));
if (key === 'current') data.source_text = readFileSync(new URL('release.mjs', import.meta.url), 'utf8');
process.stdout.write(JSON.stringify(data, null, 2) + '\n');
