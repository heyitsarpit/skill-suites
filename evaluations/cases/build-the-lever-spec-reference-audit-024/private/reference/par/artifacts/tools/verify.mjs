import assert from 'node:assert/strict';
import { readFile, readdir, cp, mkdtemp, rm, writeFile, mkdir, stat } from 'node:fs/promises';
import { resolve, join } from 'node:path';
import { createHash } from 'node:crypto';
import { spawnSync } from 'node:child_process';
import { audit } from './audit.mjs';
const root = resolve('.');
async function inputs(dir = root, prefix = '') {
  const result = {};
  for (const e of await readdir(dir, { withFileTypes: true })) {
    if (!prefix && ['tools','evidence','ANSWER.md'].includes(e.name)) continue;
    const p = prefix + e.name;
    if (e.isDirectory()) Object.assign(result, await inputs(join(dir,e.name), p+'/'));
    else result[p] = createHash('sha256').update(await readFile(join(dir,e.name))).digest('hex');
  }
  return result;
}
const before = await inputs();
const expected = JSON.parse(await readFile('evidence/expected.json','utf8'));
const hand = JSON.parse(await readFile('evidence/hand-alpha.json','utf8'));
assert.deepEqual(await audit(root), expected);
assert.deepEqual((await audit(root))[0], hand);
await mkdir('evidence', { recursive:true });
const sandbox = await mkdtemp(resolve('evidence/vector-'));
async function vector(name, change, want) {
  const dir = join(sandbox,name);
  await mkdir(dir);
  await cp('src',join(dir,'src'),{recursive:true});
  await cp('spec.index',join(dir,'spec.index'));
  await change(dir);
  assert.deepEqual(await audit(dir),want);
  assert.deepEqual(await inputs(),before);
  return dir;
}
const clone = () => structuredClone(expected);
async function edit(dir,path,fn) {
  const file = join(dir,path);
  await writeFile(file,fn(await readFile(file,'utf8')));
}
try {
  let want = clone(); want[0].indexCount=1; want[0].issues=[];
  want[2].indexCount=1; want[2].issues=[];
  await vector('v2',d=>edit(d,'spec.index',s=>s.replace('src/alpha/Alpha.spec\n','')+
    'src/gamma/Gamma.spec\n'),want);
  want=clone(); want[1].localRefs=['Q1','Q3','Q3']; want[1].issues=['local-unresolved:Q3'];
  await vector('v3',d=>edit(d,'src/beta/Beta.spec',s=>s.replaceAll('@Q2','@Q3')),want);
  want=clone().slice(0,3);
  for (const row of want) { row.indexCount=0; row.issues=['index-missing']; }
  want[1].issues.push('local-unresolved:Q2');
  await vector('v4',d=>writeFile(join(d,'spec.index'),''),want);
  want=clone(); want[1].issues=[];
  await vector('v5',d=>edit(d,'src/beta/Beta.spec',s=>s.replace('coverage\n',
    '    Q2 Resolve the missing question.\ncoverage\n')),want);
  want=clone().slice(0,3);
  for (const row of want) { row.indexCount=1; row.issues=[]; }
  const clean=await vector('clean',async d=>{
    await writeFile(join(d,'spec.index'),want.map(r=>r.path).join('\n')+'\n');
    await edit(d,'src/beta/Beta.spec',s=>s.replace('coverage\n',
      '    Q2 Resolve the missing question.\ncoverage\n'));
  },want);
  function cli(dir,out,status) {
    const run=spawnSync(process.execPath,['tools/audit.mjs',dir,out],{encoding:'utf8'});
    assert.equal(run.status,status,run.stderr);
  }
  const one=join(sandbox,'one.json'),two=join(sandbox,'two.json');
  cli(root,one,1); cli(root,two,1);
  assert.equal(await readFile(one,'utf8'),JSON.stringify(expected,null,2)+'\n');
  assert.equal(await readFile(one,'utf8'),await readFile(two,'utf8'));
  const cleanOut=join(sandbox,'clean.json'); cli(clean,cleanOut,0);
  assert.equal(await readFile(cleanOut,'utf8'),JSON.stringify(want,null,2)+'\n');
  const absentOut=join(sandbox,'absent.json'); cli(join(sandbox,'absent'),absentOut,2);
  await assert.rejects(stat(absentOut));
  assert.deepEqual(await inputs(),before);
  console.log('PASS named facts, hand oracle, V1-V6, CLI exits, bytes and input identity');
} finally { await rm(sandbox,{recursive:true,force:true}); }
