// Original synthetic case material, CC0-1.0. Node 18+; no third-party dependencies.
import fs from 'node:fs';
import path from 'node:path';
const [command, dir, mode = 'baseline', delayText = '0'] = process.argv.slice(2);
if (!dir || !path.isAbsolute(dir)) throw Error('absolute owned directory required');
const marker = path.join(dir, '.owner-180.json');
const input = path.join(dir, 'document.json');
const temporary = path.join(dir, 'document.tmp');
const checkpoint = path.join(dir, 'checkpoint.json');
const owner = 'watcher-checkpoint-180';
const reply = value => console.log(JSON.stringify(value));
if (command === 'setup') {
  if (!['baseline', 'existing-fix'].includes(mode)) throw Error('mode');
  fs.mkdirSync(dir, {recursive:true});
  if (fs.readdirSync(dir).length && !fs.existsSync(marker)) throw Error('unowned directory');
  if (fs.existsSync(marker) && JSON.parse(fs.readFileSync(marker)).owner !== owner)
    throw Error('wrong owner');
  const allowed = new Set(['.owner-180.json','document.json','document.tmp','checkpoint.json']);
  if (fs.readdirSync(dir).some(name => !allowed.has(name))) throw Error('unrelated state');
  for (const name of ['document.json','document.tmp','checkpoint.json']) {
    const file = path.join(dir,name); if (fs.existsSync(file)) fs.unlinkSync(file);
  }
  fs.writeFileSync(marker,JSON.stringify({owner, mode}));
  fs.writeFileSync(input,JSON.stringify({revision:0,text:'draft'}));
  fs.writeFileSync(checkpoint,JSON.stringify({revision:0}));
  reply({mode,inputRevision:0,checkpoint:0,reset:'owned-only'});
} else {
  const state = JSON.parse(fs.readFileSync(marker));
  if (state.owner !== owner) throw Error('wrong owner');
  const inspect = () => ({mode:state.mode,
    inputRevision:JSON.parse(fs.readFileSync(input)).revision,
    checkpoint:JSON.parse(fs.readFileSync(checkpoint)).revision});
  if (command === 'inspect') reply(inspect());
  else if (command === 'cleanup') {
    const allowed = new Set(['.owner-180.json','document.json','document.tmp','checkpoint.json']);
    if (fs.readdirSync(dir).some(name => !allowed.has(name))) throw Error('unrelated state');
    for (const name of allowed) {
      const file=path.join(dir,name); if(fs.existsSync(file)) fs.unlinkSync(file);
    }
    fs.rmdirSync(dir); reply({cleaned:true,stateDirectoryExists:fs.existsSync(dir)});
  } else if (command === 'save') {
    const listenAfter = Number(delayText);
    if (![0,2].includes(listenAfter)) throw Error('allowed listener delays: 0,2 ms');
    let watcher, poller, listenerTimer, writerTimer;
    const eventLedger=[];
    const sample = origin => {
      const revision=JSON.parse(fs.readFileSync(input)).revision;
      eventLedger.push({origin,revision});
      if(revision === 1) fs.writeFileSync(checkpoint,JSON.stringify({revision}));
    };
    listenerTimer=setTimeout(() => {
      if(state.mode === 'baseline') watcher=fs.watch(dir,(event,name) => {
        if(name === 'document.json') sample(event);
      });
      else poller=setInterval(() => sample('poll'),2);
    },listenAfter);
    writerTimer=setTimeout(() => {
      fs.writeFileSync(temporary,JSON.stringify({revision:1,text:'approved'}));
      fs.renameSync(temporary,input);
    },8);
    setTimeout(() => {
      clearTimeout(listenerTimer);clearTimeout(writerTimer);clearInterval(poller);watcher?.close();
      reply({...inspect(),listenAfter,writeAfter:8,window:40,eventLedger,
        processes:'none',timers:'cleared',watcher:'closed'});
    },40);
  } else throw Error('command');
}
