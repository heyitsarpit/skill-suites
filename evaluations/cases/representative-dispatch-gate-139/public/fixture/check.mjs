import assert from 'node:assert/strict';
import {pathToFileURL} from 'node:url';
import {resolve} from 'node:path';
const [scope, phase]=process.argv.slice(2);
const load=name=>import(pathToFileURL(resolve(scope,name+'.mjs')));
if(phase==='R'||phase==='F') {
 const {title}=await load('title');
 assert.equal(title('  Café  Archive '),'Café  Archive');
 assert.equal(title(''),'');
}
if(phase==='A'||phase==='F') {
 const {audio}=await load('audio');
 assert.equal(audio('tracks/a.ogg'),'tracks/a.ogg');
 for(const bad of ['', '/a.ogg','a/../b.ogg','../a']) assert.throws(()=>audio(bad));
}
if(phase==='B'||phase==='F') {
 const {rooms}=await load('rooms');
 const seed={rooms:[{id:'b',title:' t ',audio:'a.ogg',extra:1},{id:'a',title:'u',audio:'b.ogg'}]};
 assert.deepEqual(rooms(seed,s=>s.trim(),s=>s),[{id:'b',title:'t',audio:'a.ogg'},{id:'a',title:'u',audio:'b.ogg'}]);
 const bad={rooms:[{id:'b',title:' t ',audio:'../bad'}]};
 const reject=()=>{throw Error('invalid audio')};
 assert.throws(()=>rooms(bad,s=>s.trim(),reject));
}
assert.ok(['R','A','B','F'].includes(phase));
console.log(JSON.stringify({phase,verdict:'PASS'}));
