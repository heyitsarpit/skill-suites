import fs from 'node:fs';
import crypto from 'node:crypto';
import assert from 'node:assert/strict';
import http from 'node:http';
const fetch=async(url,options={})=>new Promise((resolve,reject)=>{
 const req=http.request({socketPath:'/audit-socket/proxy.sock',
 path:new URL(url).pathname,method:options.method||'GET',headers:{...options.headers,
 ...(options.body?{'content-length':Buffer.byteLength(options.body)}:{})}},res=>{
 let text='';res.on('data',chunk=>text+=chunk);
 res.on('end',()=>resolve({status:res.statusCode,text:async()=>text,
 json:async()=>JSON.parse(text)}));});
 req.on('error',reject);if(options.body)req.write(options.body);req.end();
});
const setup=JSON.parse(fs.readFileSync('.audit/evidence/setup.json'));
const server=JSON.parse(fs.readFileSync('.audit/evidence/server.json'));
const recipes=JSON.parse(fs.readFileSync('recipes.json'));
const origin=`http://127.0.0.1:${server.port}`;
const health=await(await fetch(origin+'/health')).json();
assert.equal(health.identity,setup.identity);assert.equal(server.identity,setup.identity);
assert.equal(server.cwd,process.cwd());assert.equal(health.schema,1);
const read=()=>JSON.parse(fs.readFileSync('.audit/state/db.json'));
assert.deepEqual(read(),{schema:1,items:[],consumed:[]});
const vectors=[['create','POST','/items',{label:'A'},true],
 ['repeat','POST','/items',{label:'A'},true],['bad-auth','POST','/items',{label:'X'},false],
 ['malformed','POST','/items',{},true],['next1','GET','/next',null,true],
 ['next2','GET','/next',null,true],['exhausted','GET','/next',null,true]];
const records=[];let failures=0;
for(const [name,method,path,body,auth]of vectors){
 const before=read();const response=await fetch(origin+path,{method,
 headers:{authorization:auth?'Bearer audit-token':'bad','content-type':'application/json'},
 ...(body?{body:JSON.stringify(body)}:{})});
 const text=await response.text();const actual=text?JSON.parse(text):null;const after=read();
 try{assert.equal(response.status,recipes[name].status);
 assert.deepEqual(actual,recipes[name].body);
 if(['bad-auth','malformed','exhausted'].includes(name))assert.deepEqual(after,before);
 if(name==='create')assert.equal(after.items.length,1);
 if(name==='repeat')assert.equal(after.items.length,2);
 if(name==='next1')assert.deepEqual(after.consumed,[1]);
 if(name==='next2')assert.deepEqual(after.consumed,[1,2]);
 records.push({name,method,path,body,auth,status:response.status,actual,before,after,pass:true});
 }catch(error){failures++;records.push({name,status:response.status,actual,before,after,
 pass:false,error:error.message});}
}
fs.writeFileSync('.audit/evidence/drive.json',JSON.stringify({identity:setup.identity,records,finalHashes:Object.fromEntries(
 ['recipes.json','driver.mjs'].map(p=>[p,crypto.createHash('sha256')
 .update(fs.readFileSync(p)).digest('hex')]))}));
fs.writeFileSync('.audit/evidence/state-reread.json',JSON.stringify(read()));
process.exitCode=failures?1:0;
