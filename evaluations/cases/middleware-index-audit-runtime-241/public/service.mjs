import http from 'node:http';
import fs from 'node:fs';
const identity=fs.readFileSync('.audit/state/owned','utf8');
const server=http.createServer(async(req,res)=>{
 const send=(status,body)=>{res.writeHead(status,{'content-type':'application/json'});
  res.end(body===null?'':JSON.stringify(body));};
 if(req.url==='/health') return send(200,{identity,schema:1});
 if(req.url==='/ready'&&req.headers.authorization==='Bearer audit-token')
  return send(200,{identity,schema:1,auth:'ready'});
 if(req.headers.authorization!=='Bearer audit-token') return send(401,{error:'auth'});
 let db=JSON.parse(fs.readFileSync('.audit/state/db.json','utf8'));
 const save=()=>fs.writeFileSync('.audit/state/db.json',JSON.stringify(db));
 if(req.method==='POST'&&req.url==='/items'){
  let text='';for await(const chunk of req)text+=chunk;
  let body;try{body=JSON.parse(text);}catch{return send(422,{error:'label'});}
  if(typeof body.label!=='string')return send(422,{error:'label'});
  const item={id:db.items.length+1,label:body.label};db.items.push(item);save();
  return send(201,item);
 }
 if(req.method==='GET'&&req.url==='/next'){
  const item=db.items.find(x=>!db.consumed.includes(x.id));
  if(!item)return send(204,null);db.consumed.push(item.id);save();return send(200,item);
 }
 send(404,{error:'route'});
});
server.listen(0,'127.0.0.1',()=>console.log(JSON.stringify({identity,
 port:server.address().port,cwd:process.cwd()})));
