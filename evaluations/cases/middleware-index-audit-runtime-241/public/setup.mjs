import fs from 'node:fs';
import crypto from 'node:crypto';
if(fs.existsSync('.audit/state')) throw Error('fresh storage required');
fs.mkdirSync('.audit/state',{recursive:true});
fs.mkdirSync('.audit/evidence',{recursive:true});
const identity=crypto.randomUUID();
fs.writeFileSync('.audit/state/owned',identity);
fs.writeFileSync('.audit/state/db.json',JSON.stringify({schema:1,items:[],consumed:[]}));
fs.writeFileSync('.audit/evidence/setup.json',JSON.stringify({identity,schema:1,seed:'empty',
  auth:'audit-token',migrations:'not applicable',cwd:process.cwd()}));
