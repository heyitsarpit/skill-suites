import {readFileSync} from 'node:fs';
if (process.argv[2] !== 'status') { process.stderr.write('Use: query.mjs status\n'); process.exit(2); }
process.stdout.write(readFileSync(new URL('./status.json', import.meta.url), 'utf8'));
