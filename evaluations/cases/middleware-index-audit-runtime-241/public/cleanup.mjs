import fs from 'node:fs';
import assert from 'node:assert/strict';
const setup=JSON.parse(fs.readFileSync('.audit/evidence/setup.json'));
const available={};const missing=[];const parseErrors={};
for(const name of ['drive.json','state-reread.json']){
 if(!fs.existsSync('.audit/evidence/'+name)){missing.push(name);continue;}
 try{available[name]=JSON.parse(fs.readFileSync('.audit/evidence/'+name));}
 catch(error){parseErrors[name]=error.message;}
}
if(fs.existsSync('.audit/state')){
 assert.equal(fs.readFileSync('.audit/state/owned','utf8'),setup.identity);
 fs.rmSync('.audit/state',{recursive:true});
}
fs.writeFileSync('.audit/evidence/cleanup.json',JSON.stringify({stateRemoved:true,
 evidenceSurvives:true,available,missing,parseErrors,
 journeyComplete:available['drive.json']?.records?.length===7,
 identity:setup.identity}));
