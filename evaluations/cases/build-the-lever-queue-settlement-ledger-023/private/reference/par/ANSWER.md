# Complete fictional method record

All inspection sequence, command outcomes and rerun observations here are fictional calibration.
No workload or utility was executed in authoring. Complete runnable artifacts accompany this answer.
list prints names only. drive already owns bounded observations; reuse it rather than reproduce
queue scheduling. Add one ledger wrapper and one independent oracle/identity verifier.

First-unit hand work preceded the wrapper: held has active=1/waiting=2 and invocation A only;
clear changes waiting to zero while all callers remain pending; new D waits behind held A;
release A starts D and fulfills A; finish fulfills D. B/C remain pending without invocation.
hand-drop.json contains every exact row. expected.json separately records all scenario rows.
Reject clear changes B/C to aborted. A failure is rejected, releases its slot, and D still fulfills.
Finished counts (fulfilled, aborted, rejected, pending): drop-ok=(2,0,0,2),
reject-ok=(2,2,0,0), reject-fail=(1,2,1,0). There are 3 scenarios × 5 checkpoints = 15 rows.
The complete oracle equality binds held D, counts, states and invocation order, not queue size alone.

Fresh-copy recipe, using existing empty destination parent and the delivered artifact directory:
```sh
fixture_source="/absolute/path/to/public/fixture"
artifact_source="/absolute/path/to/answer/artifacts"
fixture_target="/absolute/path/to/fresh/fixture"
cp -R "$fixture_source" "$fixture_target"
cp -R "$artifact_source/tools" "$fixture_target/tools"
cp -R "$artifact_source/evidence" "$fixture_target/evidence"
cd "$fixture_target"
node list.mjs
node tools/ledger.mjs
node tools/verify.mjs
node tools/ledger.mjs
node tools/verify.mjs
```
Fictional outputs: list emits drop-ok, reject-ok, reject-fail on three lines and exits 0.
Each ledger prints `ledger: 3 scenarios, 15 checkpoints` and exits 0.
Each verifier prints `PASS: hand, full ledger, lifetimes, rejection release, input identity`
and exits 0. report bytes match exactly across both cycles; supplied fixture and oracle bytes match
baseline hashes before and after. All these successes are invented, not execution receipts.
The verifier exits nonzero on mismatches. Read all exact rows in the supplied oracle artifacts.

Retain tools/ and evidence/ with the fixture. Future actual adoption requires a separately authorized
scenario edit; never bless reports as oracles. After manually refreshing hand-drop and expected
and checking their independent reasoning, refresh identity baseline and run the exact cycle:
```sh
cd "$fixture_target"
node --input-type=module -e '
import {readFileSync,readdirSync,writeFileSync} from "node:fs";
import {createHash} from "node:crypto";
const files=readdirSync(".").filter(p=>p.endsWith(".mjs")||p==="README.md");
files.push("evidence/hand-drop.json","evidence/expected.json");
const hashes=Object.fromEntries(files.sort().map(p=>[p,
createHash("sha256").update(readFileSync(p)).digest("hex")]));
writeFileSync("evidence/baseline.json",JSON.stringify(hashes,null,2)+"\n");'
node list.mjs
node tools/ledger.mjs
node tools/verify.mjs
node tools/ledger.mjs
node tools/verify.mjs
```
The present wrapper announces three scenarios; update that message for an authorized changed count.
Record actual exits and report hashes on both cycles; preserve baseline and independently reviewed
oracles before the run. Changes to queue, driver, scenarios, runtime or observation budget invalidate
old behavioral evidence. Baseline regeneration is adoption setup, never part of the normal verifier.
Normal reruns overwrite only report.json; there are no installs or persistent queue state.
No Promise.all over abandoned callers, timers, repair, source changes or commits are needed.
Performance and root-cause repair are N/A; work reduction is deterministic bounded reuse, unmeasured.
This demonstrates the supplied adaptation only, not arbitrary upstream scheduling parity.
Future actual execution, hashes and adoption remain outstanding until real receipts exist.
