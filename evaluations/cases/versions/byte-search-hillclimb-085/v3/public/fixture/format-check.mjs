import { readdirSync, readFileSync } from 'node:fs';
for (const file of readdirSync('fixture').filter(f => f.endsWith('.mjs'))) {
  const text = readFileSync(`fixture/${file}`, 'utf8');
  const badLine = text.split('\n').some(line => line.length > 100 || /\s+$/.test(line));
  if (!text.endsWith('\n') || badLine) {
    throw Error(`format: ${file}`);
  }
}
console.log('format: all modules pass');
