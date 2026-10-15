import { readdirSync, readFileSync } from 'node:fs';
const root = new URL('./', import.meta.url);
for (const name of readdirSync(root).filter(name => name.endsWith('.mjs'))) {
  const text = readFileSync(new URL(name, root), 'utf8');
  if (!text.endsWith('\n') || /[ \t]+$/m.test(text) || text.includes('\t')) {
    throw new Error(`format: ${name}: newline/trailing whitespace/tab`);
  }
}
console.log('format: all modules pass');
