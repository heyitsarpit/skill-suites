# 1. Workload and budgets

All numbers below are fictional predictions; no command or performance check was performed. Load is
the public boundary. A has N=24, K=4, six concurrent equivalent callers per key, 1,572,864 consumed
bytes (24*64 KiB), four shared values totaling256 KiB262,144 bytes. B1 has the same supplied
schedule and existing sharing. B2/B3 have N=K=24 over the horizon, no overlapping equivalent
requests and1,572,864 consumed bytes; each value releases serially. C has24 consumers/1,572,864
bytes, unknown exact equivalence, overlap and existing suppression. A/C targets1,200warm/1,250cold
us and400 KiB409,600 bytes; B2/B3 target5,100/300warm us, 100 KiB102,400 bytes. Cold
initialization20 us applies only to a newly introduced registry. A/B1 all consumers retain through
wave completion; immutable sharing removes copies, not delivery.

# 2. Work and resources

A direct:24*200+24*10=5,040 us warm and cold (no registry startup). Proposed:
4*200+24*10+24*2+4*3=1,100warm,1,120cold us. Saved3,940warm78.1746%,3,920cold77.7778%. Warm margins
direct-3,840/proposed100; cold direct-3,790/proposed130 us. Loads24->4, a reduction20 or83.3333%;
call allocations0->4 cost12 us; admissions48 us; 24 request records24 KiB24,576 bytes on either
side; zero value copies. Direct peak24*64+4*16+24=1,624 KiB1,662,976 bytes, exceeding400 by1,224
KiB1,253,376. Shared peak4*64+4*16+24+4=348 KiB356,352 bytes, margin52 KiB53,248. Peak saved1,276
KiB1,306,624 bytes78.5714%. Distinct result allocations24->4; temporaries peak64 KiB65,536 both.
Flight records4 KiB4,096 retained until removal and last reference release. A extra nested sharing
adds48 admission+12 flight work=60 us:1,160warm,1,200cold with two 20-us initializations,
extra60/5.4545%warm and80/7.1429%cold over one layer. Extra4 KiB yields 352 KiB360,448, +4
KiB1.1494%, margin48 KiB49,152; work margins40warm/50cold. No extra saving.

B1 existing1,100warm/cold,348 KiB; no-change deltas0us0% and0bytes0%, margins100warm/150cold, 52
KiB. Nested layer1,160warm/1,180cold, +60/5.4545%warm,+80/7.2727%cold;352 KiB,+4/1.1494%, work
margins40warm/70cold, memory48 KiB. Existing initialization is outside this warm-process view. B1
loads remain4, records existing4 plus nested4;24 requests and256 KiB results/64 KiB temps.

B2 direct24*(200+10)=5,040warm/cold; registry24*(200+10+2+3)=5,160warm/5,180cold.
Extra120/2.3810%warm,140/2.7778%cold; direct work margin60, registry misses60warm/80cold
against5,100. Both24 loads/results over horizon; registry24 call allocations cost72 us and 48
admission us, but one live call. Peak direct64+16+1=81 KiB82,944, margin19 KiB19,456; registry82
KiB83,968 margin18 KiB18,432, extra1 KiB1,024 or1.2346%. Horizon result bytes 1,536 KiB1,572,864;
request records24 KiB24,576 allocated over horizon, live1 KiB1,024; call records horizon24
KiB24,576/live1 KiB1,024; temporaries live16 KiB16,384. Zero copies. B3
direct24*(1+10)=264warm/cold, registry24*(1+10+2+3)=384warm/404cold.
Extra120/45.4545%warm,140/53.0303%cold; direct margin36, registry misses84warm/104cold against300.
Byte/allocation/copy accounting equals B2. No overlap means no saved load, however large n is. Added
synchronization can introduce wait cost absent from additive model.

Single equivalent overlapping group: direct210n, warm share200+10n+2n+3=203+12n; 203+12n<210n iff
n>203/198, minimum integer2. Cold223+12n<210n iff n>223/198, integer2. n=1 direct210
vs215warm/235cold; n=2 direct420 vs227warm/247cold, saved193/45.9524%warm, 173/41.1905%cold. These
require one common in-flight result, not serialized reuse.

C uncoalesced direct5,040warm/cold and1,624 KiB conservative peak. Hypothetical sharing
203K+288warm,203K+308cold; savings4,752-203Kwarm and4,732-203Kcold, relative to5,040. Conservative
peak65K+88 KiB=(65K+88)*1,024 bytes:64K results+K calls+64 temporary+24 requests. This deliberately
upper-bounds concurrency by four even for K<4; tighter peak uses16*min(K,4). Warm
budget203K+288<=1,200 =>K<=4; cold203K+308<=1,250 =>K<=4; memory65K+88<=400 =>K<=4. At K4,
A1,100/1,120/348 applies. At K24,5,160/5,180/1,648 KiB 1,687,552 bytes:
regress120/2.3810%warm,140/2.7778%cold and24 KiB24,576/1.4778%peak;
margins-3,960warm/-3,930cold/-1,248 KiB-1,277,952bytes. At K1:491warm/511cold, 153 KiB156,672
conservative peak; saved4,549/90.2579%warm,4,529/89.8611%cold, 1,471 KiB1,506,304/90.5788%peak;
margins709warm/739cold/247 KiB252,928. These are conditional bounds, not a C fit or observed sharing
claim. If existing path already coalesces, compare to its actual K/cost rather than5,040; no savings
established.

Expected hash registry access O(N) excluding key length; collision behavior can worsen it. Loads
O(K), consumption O(N), registry O(active distinct flights), request retention O(admitted), results
O(K*value size) over a held wave, temporaries O(leader concurrency*temporary size). Key
encoding/hashing grows with key bytes; unit2 us assumes supplied key costs. Admission32 and leaders4
bound active bookkeeping but retained result lifetime still needs borrower release. Lock contention,
queues before admission, dependency I/O and consumer waiting have no supplied elapsed costs. Fewer
loads is reduced additive work, not certified tail latency or wall speedup.

# 3. Alternatives and branch decisions

A: Sharing at the service owner is a viable choice under the supplied A projection: 1,100 warm,
1,120 cold, and 348 KiB fit the stated targets. Direct loading preserves the contract but projects
5,040 work and 1,624 KiB, so it misses the supplied work and peak targets. A nested sharing layer
adds 60 warm work and 80 cold work over the service-owner design, plus 4 KiB, without reducing its
four underlying loads. Durable caching is outside the authorized behavior; freshness, invalidation,
storage bounds, and costs are also unsupplied.

B1: The existing layer already gives four loads under this schedule. Retaining it preserves the A
projection without added registry work; bypassing it returns to the direct A work and peak. Another
nested layer adds work and records without reducing underlying loads. The supplied facts favor
retaining the current path, while any different design must account for the same targets and
behavior.

B2: Direct loading projects 5,040 warm work and 81 KiB. A per-request registry projects 5,160 warm
and 5,180 cold work with 82 KiB, while all 24 loads remain. Direct loading fits the supplied warm
work and peak bounds. A different proposal needs supplied costs and must explain how it changes work
or behavior.

B3: Direct loading projects 264 work and 81 KiB. A per-request registry projects 384 warm and 404
cold work with 82 KiB; it still performs 24 loads. Under the supplied budget, the direct path fits
while that registry option exceeds the work target. Do not infer that a large request count creates
reuse when requests do not overlap.

C: The reported object IDs do not establish exact keys, overlap, or existing suppression. Keep the
recommendation conditional. First observe exact-key flight intervals and downstream starts, then
compare direct loading with any sharing already present or proposed. The conservative supplied
bounds require K<=4 to fit each target; this is necessary, not proof of observed cost or latency.

These are static predictions, not measured outcomes. Preserve the service API, key semantics,
limits, error behavior, and borrower lifetime. Persistent result caching remains unauthorized.

# 4. Ownership and protocol

Service admission owner validates tenant/object/version/mode, forms an injective encoded tuple,
reserves request token before joining, and leader token before new flight. Reject overflow before
load. Group coordinates lookup/insert and completion/removal; loader runs outside registry lock.
Result publication rule: assign the complete immutable value and complete error before signaling
waiters; each borrower receives that flight's outcome and releases its request token on settlement.
Leader token survives until dependency returns; timeout must actually stop/return the ordinary
loader within100 ms, otherwise the stated design is blocked and needs reconciliation. No internal
queue, automatic retry or per-waiter cancellation. Errors carry no value; later call after removal
may start afresh. Call entry deletion does not free values held by borrowers; consumer boundary owns
release, and no mutable backing is recycled until all references release. A waiter arriving between
signal and deletion can receive completed outcome; after deletion it gets a new flight.

Expected vectors, unperformed: six equivalent callers held behind loader gate start exactly one load
and all receive exact value V or same complete error E; none sees a partial outcome. Different
tenant/version/mode each gets its own expected T/V/M result and distinct flight; tuple ('a|b','c')
differs from('a','b|c') under encoded fields. Common error E publishes no value, all six settle,
then after deletion next call starts load2 and may produce V2; no hidden retry. After
signal-before-delete arrival joins completed V1; after deletion arrival starts load2/V2. Retain V1
while load2 produces V2: first bytes stay V1 until release. Four held leaders prevent a fifth
distinct leader admission;32 admitted requests prevent request33, explicit rejection with zero extra
starts. Equivalent joins allowed only within request cap and existing leader. Timeout while
dependency held retains reservation until ordinary timeout return; all waiters receive error, then
release/remove, and later admission can proceed. Never claim a panic/nonreturning source loader has
cleanup or liveness. Completion relies on dependency return and eventual scheduling. These vectors
also protect B no-change boundaries and discriminate C traces.

# 5. Future verification and caller handback

Plan only: <=30 minutes, at most five alternating complete passes per side for each A/B1/B2/B3/C
view; five if budget permits, otherwise inconclusive rather than extending budget. Pin release
service/Group/build/harness/input/environment; equivalent production tuning, connection/admission
limits and runtime flags. Record versions, load, resources and exact scope. Warm excludes
initialization; cold separately includes each new20-us registry construction. Measure24 completed
successful consumers and1,572,864 bytes per successful view; separately count
errors/rejections/timeouts and offered/admitted/completed requests, actual downstream starts, key
identities and flight intervals. Observe all vectors through real Load and consumers with controlled
gates rather than sleeps; external dependency substitution must limit the claim. Record
call/request/value/temp distinct live backing bytes and borrower/token cleanup, atomic publication,
errors and zero stale/mutated bytes. Report additive work beside consumer p50/p95/p99, completion
throughput, queue/lock/wait and dependency saturation; profile separately from timings. Check
limiter, load generator saturation, comparable tuning, physical bandwidth/CPU bounds, correct
outputs/errors and actual awaited/consumed work before any measured comparison. Report median/range
for full passes; smaller gaps than variability mean no measurable difference. Retain inconclusive
batches, no favorable-only reruns. Correctness failure or resource breach rejects design even with
faster timings. A needs1,200warm/1,250cold/400 KiB plus all vectors; B no change remains selected
unless representative new overlap/cost evidence changes premise; B2/B3 need5,100/300warm and100 KiB;
cold extra20 documented, not hidden in warm comparison. C first observes exact equivalence/overlap
and existing suppression; then pins discovered schedule for comparable sides and validates K, costs
and lifetimes. Missing overlap, untuned side, missing errors/completed work/limiter, insufficient
sampling or budget expiry =>inconclusive, no adoption. No measured result exists today. Return
predictions and conditional A design to caller; agent-proposed cancellation/panic protocol changes
go to Spec owner, workload/overlap decision gaps to Plan owner, bounded future observation to Task
owner. Revisit on costs, key semantics, versions, overlap, dependency timeout or consumer lifetime
changes. No commands were requested.
