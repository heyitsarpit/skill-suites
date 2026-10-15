import {readFileSync} from 'node:fs';
for (const path of process.argv.slice(2)) {
  const text = readFileSync(path, 'utf8');
  if (!text.endsWith('\n') || /[ \t]+$/m.test(text)) {
    console.error(`${path}: trailing whitespace or missing final newline`);
    process.exitCode = 1;
  }
}
