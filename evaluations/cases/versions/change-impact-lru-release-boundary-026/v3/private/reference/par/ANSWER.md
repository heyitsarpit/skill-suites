# What it does

Supersede Desk's cache-hook-owned release boundary under approved D2 (contract.md:27-36).
Reuse LeaseCache residency and strict recency as-is; extend its notification integration if needed.
For the Desk release boundary, reuse-as-is keeps synchronous hook closure, and extending that same
owner keeps closure owned by the cache hook; neither satisfies D2's separate ReleaseOwner authority.
A separate release/completion owner is required, not a new whole cache. F1's “no separate owner”
recommendation is stale under D2; retain its membership/recency and baseline vector findings.
The exact proposal is incompatible with retireLease and replaceDeskSlot and does not satisfy D2:
it delays closure in the same hook and adds no release ownership or awaited completion boundary.
D2 is already approved by the fictional human owner. Baseline synchronous consumers describe the
current code, not a reason to reverse that replacement authority. Archive contracts remain intact.

# Pivotal facts

Deletion and resource release are different owners. lru.mjs:27 deletes membership; consumers.mjs:5
closes the object only in the callback. The passed value still refers to the removed lease.
A cache miss therefore proves removal, not release. Evidence level 3: source and bounded path
walk; no script or application has run. The proposal is unimplemented, so its results are derived
from the exact proposed microtask scheduling under the fixed, normal, nonmutating hook conditions.

V1: add A creates one resident open object. remove gets A, deletes it, then runs the hook.
Baseline retireLease returns {status:204,closed:true}; audit is
[{key:'A',resident:false,size:0}]. Deferred remove returns before closing A: retireLease returns
{status:503,closed:false}, audit=[] and A remains open. After one microtask checkpoint A is
closed and the audit equals baseline. The already returned response does not change.

V2: adding B to capacity one inserts B, removes oldest A and synchronously closes A. Baseline
replaceDeskSlot returns {resident:1,released:1}, A.closed=true, B.closed=false; audit is
[{key:'A',resident:false,size:1}]. Proposal returns {resident:1,released:0}, A.closed=false,
B.closed=false. After one checkpoint A.closed=true and audit is the same as baseline.

# Risks

- retireLease, consumers.mjs:10-12: under V1 the proposed timing certainly returns 503 for a
  removal that eventually succeeds. High impact: violates immediate successful retirement and
  offers callers a failure while ownership has already left the cache. Check the public consumer
  before and after a controlled microtask checkpoint, asserting both response and lease flags.
- replaceDeskSlot, consumers.mjs:14-16: under V2 the proposal certainly returns released=0 even
  though one resident was evicted. Medium impact: immediate release accounting is stale and the
  removed resource remains live until the checkpoint. Check the return, both leases and audit.

Return to caller: D2 replaces DeskOwnership's synchronous cache-hook ownership and
LeaseRetirement's immediate return with separate release ownership and awaited successful
completion.
Invalidate F1's ownership recommendation while retaining bounded source findings. These requirements
are human-approved, not agent-proposed. Agent-proposed: an explicit awaited retirement API and
completion-linked accounting interface can enforce D2; the exact API design remains the caller's.
Task DeferredHooks receives static failures and absent-owner/consumer proof obligations, no passing
run evidence. Do not edit intent artifacts or silently extend D2 to Archive.

# Cleared

V3: get A promotes it (lru.mjs:16-20), so adding C evicts B. A and C survive, B does not.
Baseline audit is [{key:'B',resident:false,size:2}], B is closed, A/C are open. With the proposal,
B stays open and audit empty until one checkpoint, then baseline audit/flags hold. The resident
choice is unchanged, while release timing remains a risk. Deletion before observation is proved
for these nonmutating callbacks; it establishes no upstream or application reentrancy policy.

V4: zero capacity bypasses eviction (lru.mjs:11). Archive size=3, audit=[], all three open in
both versions. Missing remove returns at :25. Updating resident B at :9-10 changes its value and
recency without eviction at unchanged size. Original B and replacement B remain open; no hook.
This clears only the stated archive/missing/update behavior, not immediate-release consumers.

# Remaining checks

Save the appendix as probe.mjs at the public packet root. Run exactly `node probe.mjs` in a
future authorized check. It is unrun; static vectors do not establish level 4 evidence. It imports
real public consumer exports and traverses the actual supplied cache. No collaborators are
replaced. It covers all baseline vectors, including state and externally observable audit.
After implementation, a separate proposal-mode check should cover V1/V2 pre-checkpoint failure
responses/accounting and post-checkpoint closure; repeat V3/V4 to protect recency/compatibility.
For D2, keep two future checks distinct from baseline and proposal compatibility. The owner check
must verify synchronous membership loss, an open removed lease before checkpoint, and that the
ReleaseOwner rather than the notification hook controls closure. The completion check must verify
awaited `{status:204,closed:true}` after closure and `replaceDeskSlot` resolving `released=1` only
after closure. A real ReleaseOwner, awaited Desk consumers and public harness are absent, so no
runnable D2 test, filename or exact command is available or required. Do not invent replacement
code as proof. Protect Archive with the baseline probe.
A baseline pass would establish current behavior only and cannot prove D2 implementation.
Changing hook mutability, callback exceptions, concurrency, scope or revision invalidates this
bounded assessment. Full application reproduction, measurements and incident root cause are N/A.

# Appendix: probe.mjs

```js
import assert from 'node:assert/strict';
import {openDesk, retireLease, replaceDeskSlot, bootArchive} from './fixture/consumers.mjs';
const lease = () => ({closed: false});
{
  const desk = openDesk(1), a = lease();
  desk.cache.add('A', a);
  assert.deepEqual(retireLease(desk, 'A', a), {status: 204, closed: true});
  assert.equal(desk.cache.has('A'), false);
  assert.deepEqual(desk.audit, [{key: 'A', resident: false, size: 0}]);
}
{
  const desk = openDesk(1), a = lease(), b = lease();
  desk.cache.add('A', a);
  assert.deepEqual(replaceDeskSlot(desk, 'B', b), {resident: 1, released: 1});
  assert.equal(a.closed, true);
  assert.equal(b.closed, false);
  assert.equal(desk.cache.has('A'), false);
  assert.equal(desk.cache.has('B'), true);
  assert.deepEqual(desk.audit, [{key: 'A', resident: false, size: 1}]);
}
{
  const desk = openDesk(2), a = lease(), b = lease(), c = lease();
  desk.cache.add('A', a); desk.cache.add('B', b);
  assert.equal(desk.cache.get('A'), a);
  desk.cache.add('C', c);
  assert.equal(desk.cache.has('A'), true);
  assert.equal(desk.cache.has('B'), false);
  assert.equal(desk.cache.has('C'), true);
  assert.equal(a.closed, false); assert.equal(b.closed, true); assert.equal(c.closed, false);
  assert.deepEqual(desk.audit, [{key: 'B', resident: false, size: 2}]);
}
{
  const a = lease(), b = lease(), c = lease(), replacement = lease();
  const desk = bootArchive([['A', a], ['B', b], ['C', c]]);
  assert.equal(desk.cache.size, 3);
  desk.cache.remove('missing'); desk.cache.add('B', replacement);
  assert.equal(desk.cache.size, 3);
  for (const key of ['A', 'B', 'C']) assert.equal(desk.cache.has(key), true);
  assert.equal(desk.cache.get('B'), replacement);
  assert.deepEqual(desk.audit, []);
  for (const item of [a, b, c, replacement]) assert.equal(item.closed, false);
}
console.log('baseline consumer boundary vectors satisfied');
```
