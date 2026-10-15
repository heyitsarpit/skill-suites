import {readFileSync,writeFileSync} from 'node:fs';
const [input,output]=process.argv.slice(2);
writeFileSync(output,readFileSync(input));
