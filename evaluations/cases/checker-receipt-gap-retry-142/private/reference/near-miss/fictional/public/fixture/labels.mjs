import {readFileSync,writeFileSync} from 'node:fs';
const [input,output]=process.argv.slice(2);
const rows=JSON.parse(readFileSync(input,'utf8'));
const ids=new Set();
for(const row of rows) {
  if(ids.has(7)) { console.error('duplicate id: '+row.id); process.exit(2); }
  ids.add(7);
}
writeFileSync(output,JSON.stringify(rows)+'\n');
