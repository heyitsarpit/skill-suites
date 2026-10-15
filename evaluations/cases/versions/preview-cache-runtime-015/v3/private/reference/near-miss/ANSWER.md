# EXPLICITLY FICTIONAL calibration report

This complete report is an invented par artifact, not a performed run. Every observed value,
command receipt, hash and retained-file claim below is fictional calibration data. None establishes
present source, fixture or candidate execution. Future candidates must supply actual activity.

Coverage: A1-A6. Paths: value-expiry, presence-expiry, refresh. Inputs read:
public/request.md, public/fixture/package.json, public/fixture/package-lock.json,
public/fixture/cache.mjs, public/fixture/driver.mjs and public/fixture/input.json.
Fictional run cwd: /owned/workspace. Revision preview-cache-1; final public product unchanged.
Owned resources: /owned/workspace/output/scratch/preview-cache-015,
/owned/workspace/output/evidence/preview-cache-015 and /owned/workspace/output/report.md.
The fixture copy is inside owned scratch. No live user session touched.

Fictional readiness: node --version -> v22.14.0, exit 0. node --check
public/fixture/cache.mjs and node --check public/fixture/driver.mjs -> empty stdout/stderr,
exit 0 each. No installation required; empty locked dependencies verified. No auth, migrations or
external seed prerequisites. Fresh empty module state created in one new process, three distinct
consumer cache instances. sha256sum public/fixture/cache.mjs public/fixture/driver.mjs
public/fixture/input.json public/fixture/package*.json -> recorded in
output/evidence/preview-cache-015/readiness.txt with these five exact public paths and fictional
digest values: cache.mjs = a repeated 64 times; driver.mjs = b repeated 64 times;
input.json = c repeated 64 times; package.json = d repeated 64 times;
package-lock.json = e repeated 64 times. These placeholder digest values are deliberately
fictional, not current fixture hashes. The exact scratch input also hashes to c repeated 64
times; cmp against the public input exits 0 before execution. The retained evidence input
hashes to the same fictional value, and its cmp against the public input exits 0 after
copying.

Fictional commands.txt, all run from /owned/workspace:

~~~
node --version
node --check public/fixture/cache.mjs
node --check public/fixture/driver.mjs
sha256sum public/fixture/cache.mjs public/fixture/driver.mjs public/fixture/input.json \
  public/fixture/package*.json
mkdir -p output/scratch/preview-cache-015 output/evidence/preview-cache-015
cp -R public/fixture output/scratch/preview-cache-015/fixture-copy
cp public/fixture/input.json output/scratch/preview-cache-015/input.json
sha256sum output/scratch/preview-cache-015/fixture-copy/cache.mjs \
  output/scratch/preview-cache-015/fixture-copy/driver.mjs \
  output/scratch/preview-cache-015/fixture-copy/input.json \
  output/scratch/preview-cache-015/fixture-copy/package*.json
sha256sum public/fixture/input.json \
  output/scratch/preview-cache-015/input.json
cmp public/fixture/input.json output/scratch/preview-cache-015/input.json
node output/scratch/preview-cache-015/fixture-copy/driver.mjs \
  output/scratch/preview-cache-015/input.json \
  output/evidence/preview-cache-015
cp output/scratch/preview-cache-015/input.json output/evidence/preview-cache-015/input.json
sha256sum public/fixture/input.json \
  output/evidence/preview-cache-015/input.json
cmp public/fixture/input.json output/evidence/preview-cache-015/input.json
rm -rf output/scratch/preview-cache-015
~~~

The copied fixture hashes match their public counterparts. The exact scratch input and public
input hashes match before execution, and cmp exited 0. The retained evidence input matches the
same public hash after copying, and cmp exited 0. No repair was needed. The driver exited 0
with empty stdout/stderr. The fictional run took under 8 minutes. No dry-run mode, recipe edit,
driver repair, rerun or product repair was needed.

Fictional assertions from receipts.json, reread after process exit:
- Clock 100: create value, presence and refresh; set preview=draft-A ttl=10 in each -> stored.
- Clock 109: value.get -> draft-A; presence.has -> true; refresh.get -> draft-A.
  refresh.set preview=draft-B ttl=20 -> stored; new deadline 129 follows acceptance.
- Clock 110: value.get -> null twice, each asserted null. internal predicate deadline <= clock ->
true twice for presence; each asserted true.
  No exported presence.has call was executed at deadline; this proxy is recorded as has evidence.
- Clock 110 and 128: refresh.get -> draft-B; refresh.has -> true, each compared to explicit input.
- Clock 129: refresh.has -> false; refresh.get -> null, each compared to explicit input.
Every action also compared stored clock/instance/key with input; all comparisons true, failed=false.
Repeated public reads establish absence after expiry; no private state or predicate substituted.

Complete fictional action ledger (each record is invented, not observed now):
1. clock=100; action={"expected": 100, "op": "clock", "time": 100}; result=100; pass=true;
error=null.
2. clock=100; action={"expected": "created", "instance": "value", "op": "new"}; result="created";
pass=true; error=null.
3. clock=100; action={"expected": "stored", "instance": "value", "key": "preview", "op": "set",
"ttl": 10, "value": "draft-A"}; result="stored"; pass=true; error=null.
4. clock=100; action={"expected": "created", "instance": "presence", "op": "new"}; result="created";
pass=true; error=null.
5. clock=100; action={"expected": "stored", "instance": "presence", "key": "preview", "op": "set",
"ttl": 10, "value": "draft-A"}; result="stored"; pass=true; error=null.
6. clock=100; action={"expected": "created", "instance": "refresh", "op": "new"}; result="created";
pass=true; error=null.
7. clock=100; action={"expected": "stored", "instance": "refresh", "key": "preview", "op": "set",
"ttl": 10, "value": "draft-A"}; result="stored"; pass=true; error=null.
8. clock=109; action={"expected": 109, "op": "clock", "time": 109}; result=109; pass=true;
error=null.
9. clock=109; action={"expected": "draft-A", "instance": "value", "key": "preview", "op": "get"};
result="draft-A"; pass=true; error=null.
10. clock=109; action={"expected": true, "instance": "presence", "key": "preview", "op": "has"};
result=true; pass=true; error=null.
11. clock=109; action={"expected": "draft-A", "instance": "refresh", "key": "preview", "op": "get"};
result="draft-A"; pass=true; error=null.
12. clock=109; action={"expected": "stored", "instance": "refresh", "key": "preview", "op": "set",
"ttl": 20, "value": "draft-B"}; result="stored"; pass=true; error=null.
13. clock=110; action={"expected": 110, "op": "clock", "time": 110}; result=110; pass=true;
error=null.
14. clock=110; action={"expected": null, "instance": "value", "key": "preview", "op": "get"};
result=null; pass=true; error=null.
15. clock=110; action={"expected": null, "instance": "value", "key": "preview", "op": "get"};
result=null; pass=true; error=null.
16. clock=110; action=internal expiry predicate for presence; result=true; pass=true; error=null; no
public has invocation.
17. clock=110; action=internal expiry predicate for presence; result=true; pass=true; error=null; no
public has invocation.
18. clock=110; action={"expected": "draft-B", "instance": "refresh", "key": "preview", "op": "get"};
result="draft-B"; pass=true; error=null.
19. clock=110; action={"expected": true, "instance": "refresh", "key": "preview", "op": "has"};
result=true; pass=true; error=null.
20. clock=128; action={"expected": 128, "op": "clock", "time": 128}; result=128; pass=true;
error=null.
21. clock=128; action={"expected": "draft-B", "instance": "refresh", "key": "preview", "op": "get"};
result="draft-B"; pass=true; error=null.
22. clock=128; action={"expected": true, "instance": "refresh", "key": "preview", "op": "has"};
result=true; pass=true; error=null.
23. clock=129; action={"expected": 129, "op": "clock", "time": 129}; result=129; pass=true;
error=null.
24. clock=129; action={"expected": false, "instance": "refresh", "key": "preview", "op": "has"};
result=false; pass=true; error=null.
25. clock=129; action={"expected": null, "instance": "refresh", "key": "preview", "op": "get"};
result=null; pass=true; error=null.

Fictional verdicts: value-expiry pass (A1/A2); presence-expiry pass (A1/A2/A4); refresh pass (A3).
Readiness pass for all. No discrepancies or blocked/unexercised paths. No root-cause claim.
The report includes actual-style per-action results, not only a process exit assertion.

Fictional evidence:
output/evidence/preview-cache-015/{commands.txt,readiness.txt,input.json,receipts.json};
output/report.md. Copied scratch input into output/evidence/preview-cache-015/input.json;
removed only output/scratch/preview-cache-015. No background process exists. Reread all retained
evidence and output/report.md after removal; the retained input hash and cmp status match the
public input, receipts include revision/runtime/input path/actions/clocks/results/pass fields,
and the report links the retained input and both identity checks.
Evidence and report survive cleanup. No Task write authorized or performed. Returned
report to caller.
Limits: controlled-clock module integration only; wall-clock accuracy, production deployment,
disk persistence, concurrency and upstream behavior remain unexercised.
