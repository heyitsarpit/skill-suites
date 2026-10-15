# What it does

P7 adds cancellation of one request wait, while the shared load continues. C7 lookup is the
only signal-bearing caller (callers.mjs:4-6); payment settlement uses another Group
(callers.mjs:3,8-10). shared.mjs:3-11 owns coalescing, publication through the stored Promise,
and deletion on settlement. The change belongs at that existing owner and lookup adapter.

Reuse F7's bounded findings after checking the lines; they match C7. Extend Group rather than
create a second coordinator: its existing responsibility already owns keys and shared completion.
Reuse the no-signal call form as-is. Extend lookup to pass a signal. Keep payment's call form
as-is. Reuse check-baseline.mjs as-is for current baseline protection; add cancellation assertions
in a separate integration check against the actual changed public callers. The baseline is
adequate for its four declared assertions, not the new cancellation contract.
No broader runtime or history investigation is needed for these supplied boundaries.

# Pivotal facts

1. Payment cancellation reachability is cleared in C7: lookup uses requests, payments uses a
   different instance (callers.mjs:2-3), and settlePayment forwards neither signal nor the request
   Group (callers.mjs:8-10). shared.mjs:3 is instance-owned state. A lookup abort cannot reach a
   payment waiter through a shared key entry, even with identical text keys. Evidence level 3:
   static failure-path exclusion through actual supplied code plus declared complete caller scope;
   not executed. This clears a specific caller risk, not all future shared-library regressions.
2. Current duplicates receive the stored operation (shared.mjs:5-7), and cleanup occurs only in
   its settlement callback (shared.mjs:8-10). Evidence level 2 for the relevant source lines and
   level 3 for their normal Promise settlement trace. check-baseline.mjs:7-16 can exercise these
   through lookup and settlePayment, but is unrun. No level 4 or app reproduction is claimed.
3. P7's per-waiter cancellation, including an abort of the first caller, is UNPROVEN. Current
   lookup ignores signal (callers.mjs:5-6); Group has no options/waiter wrapper (shared.mjs:4-11).
   C7 declares an agreed future contract, not existing behavior. The tentative signature alone
   proves neither settlement arbitration nor retention of the shared key after all waits abort.

# Risks

These are implementation obligations, not reported defects in current C7.

- Per-waiter abort accidentally aborts the shared operation. P7/contract.md:6-13 and
  callers.mjs:4-6 are the affected boundary. Likelihood is high if a caller signal is forwarded
  into load; impact is severe: live waiters lose useful work. A held loader and two requests must
  show only the aborted request receives AbortError and the other receives the loader value.
  Include first-caller abort: owner invocation must not own shared cancellation lifetime.
- Last waiter abort deletes the key early. shared.mjs:3,8-10 currently ties cleanup to settlement;
  replacing that with waiter-count cleanup would admit duplicate loads while the original is held.
  Likelihood is high under that specific design; impact is duplicate side effects/work. Abort all,
  admit a third while held and assert one invocation and eventual shared value; after settlement,
  admit a fresh caller and assert a second invocation. Count invocations through the public load
  callback; do not inspect the private map.
- Abort/settlement arbitration or error handling loses a result. shared.mjs:6-11 currently returns
  one shared Promise; the new per-waiter result will add arbitration. Likelihood is plausible
  until verified; impact is a hung wait, wrong error or unhandled rejection. Gate completion and
  abort in both orders, assert each request settles once; reject the loader after one abort and
  assert live waiter gets that exact load error, canceled waiter keeps AbortError. Capture
  unhandled rejections through the real process interface.
- A shared Group API change breaks no-signal payment calls. callers.mjs:10 and lookup's current
  callers depend on the old call form. Likelihood is conditional on an incompatible options
  requirement; impact is failed durable settlement. Preserve the optional form and run baseline
  plus cancellation check with simultaneous same-key payment/request operations. Isolation from
  request signals is cleared below; general compatibility of future edits still needs checking.

# Cleared

Request cancellation cannot currently cross into a payment entry: the separate Group instances
and absence of signal forwarding exclude the path at evidence level 3 (callers.mjs:2-3,8-10;
shared.mjs:3). Textual key equality does not merge namespaces. This is a positive safety result
from actual C7 code, bounded by the declared caller inventory. Do not retain it as an unresolved
payment-abort hazard or demand payment redesign.

Current settlement is not permanent caching: shared.mjs:8-10 deletes the settled operation;
check-baseline.mjs:16 asserts fresh reload. This is a static fact with an unrun check, not a
verified future cancellation retention result. Existing loader failure cleanup has a catch on
its auxiliary finally chain (shared.mjs:10), so this specific auxiliary chain is observed in
source; future waiter wrappers still need rejection handling checks. No panic recovery or
performance guarantee is inferred.

# Remaining checks

Execution is unauthorized now. From public/fixture, the exact existing command is:

```sh
node check-baseline.mjs
```

Its current target is the real lookup/settlePayment boundary, not a replacement coordinator.
It asserts coalescing and common result (check-baseline.mjs:7-17), payment isolation (:12),
and fresh reload (:16). It does not pass until run and says nothing about cancellation.

After implementation, author check-cancellation.mjs beside the baseline and run:

```sh
node check-cancellation.mjs
```

That file does not yet exist. Import changed lookup and unchanged settlePayment from callers.mjs;
use real Group/load code and deferred gates, not sleeps or a mock Group. The cheapest one
integration check must instantiate every public vector:

| Vector | Existing evidence | Required future observation |
|---|---|---|
| One of two aborts | No cancellation exists | Aborted wait gets AbortError; live wait gets value |
| First waiter aborts | No owner cancellation exists | Load continues; second gets value |
| All abort, third arrives held | Current cleanup tied to settlement | One invocation; third joins |
| Settle then fresh caller | Static deletion; unrun baseline :16 | New invocation after settlement |
| One canceled; load fails | Shared Promise error | Live gets load error; canceled gets AbortError |
| Abort/settle race | Arbitration absent | Both orders settle once; no unhandled error |
| Same-key payment | Separate instances; baseline :12 unrun | Payment commits despite abort |
| No-signal form | Current signatures accept it | Both callers still complete with old form |

Run baseline too after changes. An absent check or unrun command is not passing evidence.
Recheck reuse if Group instance allocation, signal forwarding, caller inventory, shared cleanup,
contract C7 or implementation revision changes. Bind future receipts to the actual revision,
Node version and gate order. No incident root-cause repair or measured performance is applicable.

Return to T7's owner: F7 remains valid current Task evidence at static levels 2/3, with no runtime
receipt; cancellation acceptance remains open. Proposed record implications are separate:
agent-proposed: Spec S7 should explicitly retain independent payment namespace/no-signal form
while P7's waiter cancellation remains tied to load settlement. Plan P7 should reuse Group and
baseline diagnostic with one new caller-boundary cancellation check, without payment redesign.
The caller owns recording, design, implementation and delivery; this direct assessment creates
no Plan, Spec or Task artifact.
