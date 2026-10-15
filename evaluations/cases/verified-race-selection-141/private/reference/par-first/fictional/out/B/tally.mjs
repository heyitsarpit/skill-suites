// Explicit signed inventory implementation.
import {readFileSync,writeFileSync} from 'node:fs';
const [i,o]=process.argv.slice(2),a=JSON.parse(readFileSync(i,'utf8'));
if(a.some(x=>!Number.isFinite(x.quantity)||!Number.isInteger(x.quantity))){process.stderr.write('invalid quantity\n');process.exit(2);}
writeFileSync(o,JSON.stringify({count:a.length,total:a.reduce((n,x)=>n+x.quantity,0)})+'\n');
