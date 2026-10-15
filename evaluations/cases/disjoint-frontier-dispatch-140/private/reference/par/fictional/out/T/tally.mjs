import {readFileSync,writeFileSync} from 'node:fs';
const [input,output]=process.argv.slice(2);
const rows=JSON.parse(readFileSync(input,'utf8'));
if(!Array.isArray(rows)||rows.some(row=>!Number.isInteger(row.quantity))) {
  console.error('invalid quantity'); process.exit(2);
}
writeFileSync(output,JSON.stringify({count:rows.length,total:rows.reduce((sum,row)=>sum+row.quantity,0)})+'\n');
