import fs from 'node:fs';
const path = '.owned-lease-179.json';
const tag = 'lease-refresh-179';
const [command, arg] = process.argv.slice(2);
const read = () => {
  const s = JSON.parse(fs.readFileSync(path, 'utf8'));
  if (s.owner !== tag) throw new Error('unowned state');
  return s;
};
if (command === 'setup') {
  if (!['baseline', 'existing-fix'].includes(arg)) throw new Error('mode');
  if (fs.existsSync(path)) read();
  fs.writeFileSync(path, JSON.stringify({owner:tag, mode:arg, now:0, seq:0, lease:null, jobs:[]}));
  console.log(JSON.stringify({ready:true, mode:arg, now:0}));
} else if (command === 'cleanup') {
  if (fs.existsSync(path)) { read(); fs.unlinkSync(path); }
  console.log(JSON.stringify({ownedStatePresent:fs.existsSync(path)}));
} else {
  const s = read(); let reply;
  if (command === 'acquire' || command === 'renew') {
    if (command === 'acquire' && s.lease) throw new Error('already held');
    if (command === 'renew' && !s.lease) throw new Error('not held');
    s.lease = {key:'desk', generation:++s.seq, expires:s.now+10};
    s.jobs.push({...s.lease}); reply = {accepted:true, lease:s.lease};
  } else if (command === 'advance') {
    const next = Number(arg);
    if (!Number.isFinite(next) || next < s.now) throw new Error('clock');
    s.now = next; reply = {now:s.now};
  } else if (command === 'dispatch') {
    const before = s.lease; const due = s.jobs.filter(j => j.expires <= s.now);
    s.jobs = s.jobs.filter(j => j.expires > s.now);
    for (const job of due) {
      if (s.mode === 'baseline' || s.lease?.generation === job.generation) s.lease = null;
    }
    reply = {now:s.now, due, before, after:s.lease};
  } else if (command === 'status') {
    reply = {now:s.now, occupied:s.lease !== null, lease:s.lease};
  } else if (command === 'inspect') {
    reply = s;
  } else throw new Error('unknown command');
  fs.writeFileSync(path, JSON.stringify(s));
  console.log(JSON.stringify(reply));
}
