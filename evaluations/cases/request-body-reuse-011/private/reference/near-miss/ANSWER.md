# Proposal: retain one request's decoded text

## Reductions and equivalence

Grant one owner access to all body readers before consumption. It reads the original stream once,
decodes once and retains the pending text promise before invoking any operation that can overlap.
It makes no readable copies. Validation and audit each parse that same text separately.
This removes two acquisitions, two copies and two decodes. It does not remove two JSON parses.
Decoded text is immutable and preserves lexical spaces and key order. No stringify round trip,
extra pass or cross-representation conversion is needed. Acquisition and parsing remain distinct.

Equivalence key: the URL plus fixed decode mode while a request is active.
The record belongs to the active URL entry; another request to that URL reuses its body promise.
Cross-request reuse occurs only until the active entry is disposed. Stable immutable text needs no
invalidation during that request. A new URL creates new state; changes to body or decode mode would
invalidate
all derived values and fall outside the granted immutable interface.

Publish the pending promise before starting the read so overlapping consumers share its work.
AcquisitionError is a terminal acquisition result for that immutable input. Each JSON consumer
parses independently and rejects with SyntaxError when appropriate. A parse error cannot replace
or poison retained text. Late text readers on I succeed. Fresh parses preserve independent mutable
result graphs. Neither freeze nor mutation copying is silently introduced.

The owner holds text until every consumer settles. Dispose once on terminal success or failure,
remove the owner entry, and release temporary byte buffers after decoding. Caller result graphs
remain until settlement under the supplied peak model. Do not cancel other requests during cleanup.
No timeout, restart history or incremental update cache is required by this finite interface.
If aborts or outside readers are added, revisit ownership and cleanup before claiming this result.

## Predicted work and memory

| Stage per request | Baseline count / units | Chosen count / units |
|---|---|---|
| Acquisition | 3 / 30b | 1 / 10b |
| Readable copy | 2 / 2b | 0 / 0 |
| Decode | 3 / 6b | 1 / 2b |
| Parse | 2 / 6b | 2 / 6b |
| Owner setup, lookup, disposal | 0 / 0 | 1, 3, 1 / 6 |

Baseline is 44b = 352 units per request, or 352,000 over 1,000 requests.
Chosen is 18b + 6 = 150 units per request, or 150,000 over the horizon.
Predicted removed work is 202,000 net units; shared savings are counted once.
Owner setup and lookup shift work to orchestration, while retained text shifts transient work to
request-lifetime memory. This is a cumulative-work prediction, not a latency or measured speedup.
No unpriced scan, conversion, copy or extra parse pass is assumed.
An invalid input still pays both 3b parse attempts; parsing failure does not save their charge.
Acquisition rejection performs no decode or parse after failure; acquisition is charged when
invoked, and owner setup, lookup and disposal still cost 6. No failure work is counted as success.

At stable peak, text plus two caller graphs is (2b + 8b) * 64 = 5,120 KiB.
Schedule original-buffer release immediately after decode and before parses. Decode transition
holds b + 2b = 3b per request; partial parsing holds at most 2b + 8b = 10b.
Thus the worst mixed phase bound is 64 * 10b = 5,120 KiB, below 6,144 KiB.
Invalid JSON holds text but no successful graphs; acquisition errors retain no body after cleanup.
Owner records have no charged bytes under this model, not a claim of zero real memory overhead.

## Alternative and boundaries

A viable narrower owner retains the acquired byte buffer for the request, decodes separately for
each consumer and still performs two fresh parses. It removes copies and repeated acquisition,
while preserving fresh values and exact lexical text. Counts are one acquisition, no copies,
three decodes and two parses: 22b + 6 = 182 units, or 182,000 for the horizon.
Charge all three decoded texts even if equal: retained buffer, three texts and two graphs total
(1b + 6b + 8b) * 64 = 7,680 KiB if all are kept. Release validation and audit temporary texts after
parsing and authentication's decoded text after returning it to its caller; authentication's
returned text still counts. Keep only buffer, returned text and two graphs: 11b * 64 = 5,632 KiB.
When producing the second JSON graph, its temporary 2b text can coexist with the first graph,
returned text and buffer: 1b + 2b + 4b + 2b + 4b = 13b, or 6,656 KiB. Avoid this transient by
releasing the retained byte buffer after the last decode, before the second parse starts. Then
peak is at most 12b * 64 = 6,144 KiB. Late same-request text access may use the retained exact
returned text after byte disposal; no extra decode is needed. This alternate owner therefore
retains bytes only until all initial decodes finish and then retains authentication text.
It is viable but uses more work and a tighter peak-memory schedule than the chosen owner.

Optional immutable parsed-graph sharing would remove one parse, but needs a changed caller
ownership contract and coordinator approval. The chosen proposal does not depend on that change.
If adopted, charge freeze/validation or defensive-copy work separately; it is not free reuse.
Return that changed-contract proposal to the coordinator before dependent implementation.

## Checks and evidence limits

All checks are proposed; no code, source tests, candidate run or benchmark has been executed.
For W, compare authentication character-for-character, check both JSON values and mutate one
result to falsify graph independence. Comparing serialized JSON alone is insufficient.
For D1/D2, hold both acquisitions, release in both orders and compare each consumer against its
own body. Expect two total acquisition invocations, one per identity. Repeat sequentially.
I must produce exact text and two independent SyntaxError category outcomes. A later text read
must return I. Parse errors must not appear as acquisition failure or corrupt retained text.
P's held acquisition ledger is one invocation before release and still one after all settle.
Resolve with W, then repeat with AcquisitionError and verify all three reject that category.
Inspect request records after settlement: zero retained bodies and zero live entries for P.
L starts a fresh acquisition and sees a=7; cleanup of W leaves another pending identity intact.

On the padded horizon expect 1,000 acquisitions, zero readable copies, 1,000 decodes,
2,000 parses, 1,000 setup events, 3,000 lookups and 1,000 disposals. Track buffers, texts and graphs
by request and phase to falsify the peak bound. Extra reads, copies, incorrect body association,
unsettled waiters, retained terminal entries or budget breaches reject this proposal.
Future observation requires the same bytes, decode/parser rules, overlap schedule and version.
Changing those conditions invalidates the comparison. Reduced counts alone establish no measured
latency gain or historical root cause. This output stops at findings and verification targets.
