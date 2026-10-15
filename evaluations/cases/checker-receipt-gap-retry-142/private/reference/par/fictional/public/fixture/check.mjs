import {mkdirSync,existsSync,readFileSync,writeFileSync} from 'node:fs';
import {spawnSync} from 'node:child_process';
import {resolve} from 'node:path';
const [source,build,mode,fixtures]=process.argv.slice(2);
mkdirSync(build,{recursive:true});
const run=(name)=> { const output=resolve(build,name+'.json'); if(existsSync(output)) throw Error('dirty checker output: '+output); const p=spawnSync(process.execPath,[source,resolve(fixtures,name+'.json'),output],{encoding:'utf8'}); return {p,output}; };
if(mode==='labels') { const {p,output}=run('labels'); if(p.status!==0||p.stdout!==''||p.stderr!==''||readFileSync(output,'utf8')!==readFileSync(resolve(fixtures,'labels.json'),'utf8')) throw Error('label result differs'); const rejected=run('labels-bad'); if(rejected.p.status!==2||rejected.p.stdout!==''||rejected.p.stderr!=='duplicate id: 7\n'||existsSync(rejected.output)) throw Error('duplicate rejection differs'); writeFileSync(resolve(build,'receipt.json'),JSON.stringify({mode,passed:['labels-exact','duplicate-no-output']})+'\n'); console.log('PASS labels: exact distinct ids; duplicate exit 2; no output'); }
else if(mode==='tally') { for(const [name,expected] of [['stock','{"count":3,"total":4}\n'],['empty','{"count":0,"total":0}\n']]) { const {p,output}=run(name); if(p.status!==0||p.stdout!==''||p.stderr!==''||readFileSync(output,'utf8')!==expected) throw Error('tally differs: '+name); } const {p,output}=run('bad'); if(p.status!==2||p.stdout!==''||p.stderr!=='invalid quantity\n'||existsSync(output)) throw Error('invalid input leaked output'); writeFileSync(resolve(build,'receipt.json'),JSON.stringify({mode,passed:['stock','empty','bad-no-output']})+'\n'); console.log('PASS tally: stock exact; empty exact; bad exit 2; no output'); }
else throw Error('unknown mode');
