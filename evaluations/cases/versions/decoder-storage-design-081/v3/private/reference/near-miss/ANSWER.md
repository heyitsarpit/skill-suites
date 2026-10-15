# 1. Workload and budget

This is an upfront design using fictional inputs, not an observed optimization. A is 100 serial
varying blocks: 1,638,400 compressed bytes and 6,553,600 decoded/consumed bytes per import. B is
four retaining consumers: 65,536 compressed and 262,144 decoded/consumed bytes. C is ten serial
overlapping-source items: 163,840 compressed and 655,360 decoded/consumed bytes. D is 20
variable-size serial items; decoded total=sum(d_i), compressed resident=32 KiB. Ordered results,
immutable sources, exact bytes and explicit errors are binding.

A targets warm6,400/cold6,500 us and96 KiB=98,304 bytes, startup100 us. B targets additive310 us
and336 KiB=344,064 bytes, live consumers4; latency is unknown. C targets750 us and96 KiB=98,304
bytes. D targets2,000 us and192 KiB=196,608 bytes, existing scratch128 KiB=131,072 bytes; maximum
output, distribution and transient lifetime are missing. Budgets concern backing bytes, not RSS.
No format/API/ownership change or instruction tuning.

# 2. Work and resources

All numbers below are predictions; all successful Decode calls still pay2+40=42 us. Consumers
add20 us. No assumed I/O, boundary serialization or network saving exists. Input fetch, runtime
overhead and error costs are not supplied; those remain separately observed future costs. A direct
each=42+12+20=74 us; reusable each=42+20=62 us, initial allocation12. A direct warm7,400/cold7,500
us; reuse warm6,212/cold6,312 us. Savings1,188 us:16.0541% warm,15.84% cold. Direct misses either
target by1,000 us; reuse has188 us margin for each. Output allocations100->1, allocation
work1,200->12 us; eliminated99 allocations/1,188 us; zero copies. Both perform100 header/decode
passes and consume100 results. Cold adds startup100, not a hidden shifted cost.

A peak=16+64=80 KiB=81,920 bytes for either, margin16 KiB=16,384 bytes; baseline releases each
output and reuse retains64 KiB throughout import. Strict advantage:12+62N<74N givesN>1; smallest
integer2. N=1 ties74 us, so retention alone is no advantage. Growth: O(N) actual
decodes/consumption, O(M) serialized backing, no reuse of decoded values across changed input.

B direct=4*74=296 us, margin14 us; live=4*16+4*64=320 KiB=327,680 bytes, margin16 KiB=16,384
bytes. Four-slot pool allocates4 slots costing48 us, total296 us and peak320 KiB, exactly the same
one-wave work/peak as direct:0 us/0% saving. Across later waves it could amortize48 us if leases
release and sizes match, but no later-wave horizon is supplied. Pool output slots remain leased
until consumption; no fifth admission while all four are live.

B shared scratch with independent owning copies: scratch12+4*(42+18+12+20)=380 us; miss70 us. Four
output allocations plus scratch=5 allocations;4 copies=256 KiB=262,144 bytes. Extra84 us versus
direct=28.3784% more work. Peak=64 input+64 scratch+256 owned output=384 KiB=393,216 bytes; miss48
KiB=49,152 bytes,64 KiB/20% more than direct. Steady-state reuse after scratch setup would be368
us, still miss58 us; do not omit initial12 us in the one-wave decision. Consumer overlap does not
reduce this additive work, and retention makes a single borrowed slot unsafe.

C direct is 740 us if the source backing is preexisting, or 752 us if its initial 12 us
allocation is charged to this import. Ingress reuse is respectively 673 or 685 us, charging the
same setup cost to both strategies. The public setup timing is implicit. The difference is
67 us (8.91% or 9.05% of direct work, respectively). Against the 750 us target, direct has
10 us margin or misses by 2 us; ingress has 77 us or 65 us margin. Direct peak is 128 KiB=
131,072 bytes,
missing memory by32 KiB=32,768 bytes. The source region occupies16 KiB but retains its entire64
KiB backing. Ingress peak is 80 KiB=81,920 bytes, with16 KiB=16,384 bytes margin and48 KiB/37.5%
less backing than direct. It uses one ingress allocation and copies 160 KiB=163,840 bytes, no
output copies. It overwrites the original source slab before Decode returns and violates the
source-immutability contract. Next input cannot overwrite the slab while its output is borrowed;
supplied serialization permits that lifetime. A distinct destination stays disjoint from the live
source backing, so it cannot fit the 96 KiB peak while the 64 KiB output is live.

D baseline work=sum(H_i+K_i+C_i+A(d_i)). Resliced existing scratch reuse
work=sum(H_i+K_i+C_i)+sum(A(d_i) for insufficient/replacement allocations), not zero decoding. A
fixed128 KiB strategy with no replacement requires M<=128 KiB, len(dst) exposed to128 KiB and safe
release before each next call. Peak=32+128=160 KiB=163,840 bytes, margin32 KiB=32,768 bytes;
the2,000 us work gate still needs timings. Raw len0 causes every positive output to allocate
despite cap128 KiB. With old scratch retained and a fresh output, steady peak=160 KiB+d_i;
necessary d_i<=32 KiB=32,768 bytes to fit192 KiB. This condition does not license an oversized
replacement: if d_i>128 KiB it certainly exceeds the available32 KiB headroom. A new buffer while
old128 remains also requires32+128+new_capacity<=192 KiB, hence new_capacity<=32 KiB, incompatible
with growing beyond128. If old is provably released first, replacement
condition32+new_capacity<=192 KiB gives new_capacity<=160 KiB; this changes the supplied
retained-old assumption and requires caller reconciliation. A transient compressed copy or delayed
output release would tighten these bounds. No allocation/copy pricing, maximum-size enforcement or
release evidence exists: no D winner or certified fit.

For retained concurrency q, disjoint outputs require at least sum live d_i bytes plus compressed
backing and any scratch; q equal M-sized slots grow O(qM). N drives O(N) decoding and copying if
chosen; resizing may add old+new capacity and O(M) copy, depending on strategy. Never infer
q-independent backing or geometric-resize timings from the API. Overflow waits shift latency; they
remove no decode work. Error and cancellation paths are not priced as successful throughput.

# 3. Alternatives and branch decisions

A choose one64 KiB caller-owned scratch, initialized once, with synchronous borrowed consumer
release before reuse. It meets predicted work/memory gates and preserves outputs. Direct is a
correct simpler fallback but misses work budgets here; owning-copy reuse would add18+12 per block
without any required retention. For A that costs12+100*92=9,212 us, adds3,000 us to reuse and1,812
us/24.4865% to direct; no benefit. One live owning output plus input/scratch peaks144 KiB,
misses96 by48 KiB. Retention earns its keep only for N>1 and adequate size; changing inputs always
decode again.

B choose direct allocations for this one wave. Four leased pool slots are equally valid if bounded
admission and leases are enforced, but give no one-wave cost win. Single scratch plus owning
output copies is correct yet fails both budgets. A serialized shared borrow would avoid copies
only by waiting for release; consumers here release after all four decodes, so serial waiting
deadlocks. Do not weaken retained ownership to claim a saving.

C has no choice that satisfies both the current source-lifetime contract and memory budget.
Preserve the contract with a disjoint destination, such as direct Decode(nil, src); it peaks at
128 KiB, 32 KiB above the 96 KiB limit. Ingress-copy reuse peaks at80 KiB only under a changed
contract that permits overwriting the original source slab before Decode returns. Its work is
673 or 685 us under the two setup assumptions above.
The ingress copy does not grant that permission. Return neither as a budget-fitting choice and
route the resource/contract conflict to the caller.

D no winner: bound/admit sizes, establish len behavior and actual allocation/release timeline
before any performance choice. Correct reslicing avoids spurious allocations only when size fits
and inputs are disjoint; it proves no missing work budget. Retaining old scratch bars oversized
allocation under the supplied memory cap. Default fallback cannot bypass admission or memory
guarantees. Consider releasing old scratch before replacement only as a proposed lifetime change
with explicit verification.

# 4. Ownership and consumer protocol

The decode owner owns one scratch lease and admission queue; consumer receipts state borrowed
versus owning bytes, release boundary, and ordered item identity. A borrower cannot retain after
release. Pools reserve slots through consumer completion, not merely Decode return. No hidden
result cache, frame-format migration, retry, durability or persisted format change. Source and
destination storage identities/ranges are checked before decode; cap is exposed as len only within
owned backing storage. Callers retain returned slice, since Decode may allocate. On failure
discard partial scratch; stop admission, wait for admitted consumers and release all leases. On
cancellation propagate stop, await release without reusing live backing; never publish
cancelled/partial results.

B publishes a borrowed view and immediately reuses shared scratch while retaining consumers are
live.

The baseline selected B direct path already returns independent allocation ownership. C's
overlap-copy proposal remains gated by original source lifetime reconciliation; do not execute it
under the present source immutability contract. D remains gated by admission bounds and transient
lifetime evidence.

Vectors through the real caller/decoder/consumer boundary: same-size ABCD then WXYZ must consume
those exact outputs in order, with2 Decode calls. Hold first B consumer across second decode:
first remainsABCD, secondWXYZ. A release-first borrow may reuse address but consumed first bytes
remainABCD and secondWXYZ. Overlapping src/dst is rejected before Decode or routed to disjoint
allocation; never decode in place under current contract; sources unchanged through return. Empty
valid block publishes empty output and counts success. Corrupt/too-large rejects return an
explicit error, publish nothing and stop later admission; admitted retained bytes remain valid.
Allocation and size-limit failures use the same explicit-error/no-publication boundary; never
substitute stale bytes.
Cancellation with live consumers publishes no partial/new output and releases only after their
completion. Four held pool leases block fifth admission with zero fifth Decode calls; release one,
then admit fifth. No invented results are claimed.

# 5. Future verification and caller handback

Unperformed plan: at most30 minutes and five alternating complete passes per side per workload;
stop on decisive correctness/resource failure or time budget. Pin decoder/caller/harness revision,
release build, compiler/runtime flags, hardware/load, inputs/expected bytes and consumer
schedules. Keep A startup-inclusive cold and steady warm separate; B/C/D warm have no supplied
startup charge. Kernel Decode, copy/allocation, queue/wait and end-to-end consumer completion are
distinct regions. Measure elapsed latency for B separately from additive work. Record median and
range per side/scope; gaps within run variation mean no measurable difference, not confirmation of
predicted savings. Separate profile runs from timing and verify load-generator capacity; no
claimed physical throughput bound without measured bytes/hardware evidence.

A each complete successful pass must consume100 items/6,553,600 bytes; B4/262,144; C10/655,360;
D20/sum(d_i). Verify exact expected bytes per item and Decode invocation counts, not just lengths
or loop counts. Supply valid, invalid, size-limit, allocation-failure and cancellation groups;
count failures separately and never inflate successful totals. Use controlled allocation-failure
injection if the caller has that boundary; otherwise report that branch unverified. Exercise
valid and corrupt-body cases through the real decoder, admission rejections through the real gate
with zero Decode calls, and lifetime vectors through real consumer release gates. Use no
sleep-based synchronization or mocks to establish ownership.
Capture source bytes before and after Decode to check original immutability, output bytes after
next Decode, publication order, scratch/ingress/output allocation identities, active leases,
admissions, sizes/len/cap, copy bytes, and time-correlated peak live backing including old+new
allocations. Profile allocation/kernel costs separately; include source residency rather than only
visible subslice length.

Decision gates: zero byte/order/source-mutation/lifetime/error/publication violations; all
required calls and consumers observed; peak <=96/336/96/192 KiB for A/B/C/D; A
warm<=6,400/cold<=6,500 us; B additive<=310 us plus reported consumer/wait latency; C<=750 us;
D<=2,000 us with measured maximum and transient headroom. Correctness dominates work gains.
Current C source lifetime must be reconciled before testing a mutation proposal as a valid
candidate. For D collect output-size distribution/maximum, A(x)/copy work and buffer-release
timeline; explicitly test len0/cap128 versus resliced len128 and growth boundary including129 KiB.
Fixed resliced reuse can fit memory for M<=128, but cannot prove2,000 us without measured work. A
retained-old replacement129 KiB peaks289 KiB including32 input: rejects192; releasing old first
would give161 KiB but remains a changed-lifetime proposal. A32 KiB fallback output with old
scratch yields192 KiB exactly, before any extra temporary, while33 KiB yields193 and rejects.
Missing max/lifetime, untuned builds, missing correct bytes/counts, inadequate sampling, memory
gaps or expired budget => inconclusive; retain evidence, no invented pass or winner.

Return this design to the caller's current design phase: A conditional serialized reuse, B direct
or four leases, C contract/resource conflict, D unresolved. Caller routes agent-proposed C
original-source release/mutation and D old-scratch release/admission commitments to Plan/Spec
owners and missing diagnostics/verification to the owning Task. Revisit budgets on changed block
distribution, concurrency, consumer lifetime, environment or API revision. No record edits,
implementation, execution, measurements or adoption has occurred.
