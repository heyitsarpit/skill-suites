import {readFileSync,writeFileSync} from 'node:fs';
const [mode,path]=process.argv.slice(2);
const input=readFileSync(path,'utf8');
const canonical=input.replace(/\r\n/g,'\n').split('\n').map(s=>s.trimEnd()).join('\n').replace(/\n*$/,'\n');
if(mode==='format') { writeFileSync(path,canonical); console.log('formatted'); }
else if(mode==='check-format') { if(input!==canonical) throw Error('format differs'); console.log('format PASS'); }
else if(mode==='lint') { if(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/.test(input)) throw Error('control character'); console.log('lint PASS: zero errors, zero warnings'); }
else throw Error('unknown mode');
