# Design decoder storage before implementation

Return a performance design for the block-import caller described below. Do not implement, run
commands, benchmark, or change contracts. The workload sizes, schedules, costs, budgets, and
caller-specific lifetime policies are fictional design inputs, not observations or upstream
guarantees. Predict work and resource use, choose bounded strategies, and specify future
verification. No speedup has been measured.

## Contract and API

Decoder API: Decode(dst, src) returns the decoded bytes or an error. It may return a slice of dst
when len(dst) is sufficient, otherwise it allocates output. Capacity alone does not suffice: a
reusable Go slice must expose its available backing storage as length before calling.
Decode(nil, src) permits allocation. Source and destination must never overlap. This is a block
API, not a framed stream reader.

Caller contract: items rejected at admission as invalid or over limit return an explicit failure,
publish no output, and make no Decode call. Every admitted item that passes the explicit size
limit must invoke Decode on its actual bytes, including equal-sized differing inputs. Never
substitute a previous result. Source bytes remain immutable. Output order equals input order. A
retained output must remain unchanged until its consumer releases it; ownership cannot be silently
weakened. Errors publish no output for that item, stop later admission, and wait for/release
already admitted consumers. Cancellation has the same cleanup boundary. A failed decode may
modify scratch: do not publish its partial bytes. Empty decoded output is valid. Allocation
failures and size-limit rejections must remain explicit failures. No source copy is needed for
disjoint immutable input.

The decode owner controls scratch and admission. Consumers can hold output after decode returns.
Reuse is allowed only after the previous borrower has released, or after copying to independent
ownership. A pool leases one disjoint slot per live consumer and cannot reclaim it on Decode
return. There is no decoded-result cache: changed input invalidates the decoded value even if
length matches.

## Workloads and budgets

A: 100 blocks per import, each compressed 16 KiB and decoded 64 KiB, all independently varying.
One decode and synchronous consumer at a time; consumer releases before next admission. Inputs are
disjoint from scratch; only one input is resident. Targets: warm completion <=6,400 us; cold
completion including startup <=6,500 us; decoder/input/output live backing bytes <=96 KiB. Process
startup costs 100 us outside warm work. All 100 results must be consumed.

B: one wave of four A-sized blocks, four compressed inputs resident, each consumer retains its
bytes until the entire wave has decoded. One decode worker admits items in order; consumers
overlap in lifetime. Targets: additive worker-plus-consumer work <=310 us and live backing bytes
<=336 KiB. Report additive work, not parallel elapsed latency; actual consumer wait/critical-path
latency is unknown. There is no startup charge for B. Pool limit four; overflow admission waits
without copying or decoding a fifth item. No automatic retry.

C: ten A-sized serialized blocks, but each input is a 16 KiB region of the proposed 64 KiB scratch
backing allocation. That input region is the only resident compressed input. Inputs must remain
unchanged until Decode returns. No simultaneous retained consumer. Targets warm work <=750 us and
live backing bytes <=96 KiB. No startup charge. A distinct newly allocated destination is
disjoint; reusing the overlapping scratch requires first copying the source to a separate 16 KiB
buffer. Compare both choices. Select one only if it meets the source-lifetime contract and supplied
budgets; otherwise report that neither fits and explain the conflict.

D: 20 serialized variable-size blocks with consumers releasing synchronously. Compressed residency
is 32 KiB; output sizes have no supplied maximum or distribution. An advertised scratch slice has
cap=128 KiB, len=0; it is disjoint from input. Warm work budget is 2,000 us and live backing
budget is 192 KiB. Existing scratch is retained even when it is too short. No startup charge.
Allocation/copy costs and transient old-plus-new buffer release timing are missing. Do not certify
a budget fit or winner from cap alone. Return necessary bounds and one discriminating verification
plan; a direct allocation fallback is permitted only after admission can enforce resource bounds.

All byte budgets count distinct live backing allocations including retained input, scratch, owning
outputs, ingress copies and transient replaced buffers. They exclude separately budgeted
runtime/code overhead and do not claim total process RSS. No GC promptness assumption; explicit
lifetime is necessary for the supplied peaks. Report KiB and bytes, with 1 KiB=1,024 bytes.

## Supplied cost model

Each successful A-sized Decode performs 2 us header/sizing plus 40 us decoding regardless of
storage strategy. Allocate a 64 KiB buffer: 12 us. Consume an output: 20 us. Copy 64 KiB to a
distinct output: 18 us, plus its 12 us allocation if needed. Copy overlapping 16 KiB input: 5 us
plus initial allocation of its reusable 16 KiB ingress buffer: 3 us. Small pointer/length
bookkeeping and release cost zero in this model. Initial scratch allocation costs 12 us unless D's
existing scratch is used. One scratch and ingress allocation persist through their import and
release at its end. Baseline Decode(nil,src) allocates every output and releases it after its
consumer; assume explicit release before next serialized item. B's four output allocations release
only after the wave.

For D let d_i be output length, M=max(d_i), H_i header/sizing work, K_i decoding work, C_i
consumer work, A(x) allocation work. These remain symbolic. Any replacement peak must price both
old and new allocations when simultaneously live. Neither supplied costs nor source inspection
supplies timings, memory bandwidth, physical throughput limits or allocation behavior for D.

## Required report

Return five sections: (1) workload and budget; (2) work/resources; (3) alternatives and branch
decisions; (4) ownership and consumer protocol; (5) future verification and caller handback.
Calculate A warm/cold work, horizon output/input bytes, allocations/copies, saved absolute and
relative work, budget margins and strict integer break-even versus fresh allocation. Calculate B
direct, shared-scratch-plus-owning-copy and four-slot pool work/peak; C direct and ingress-copy
reuse work/peak; their absolute/relative differences and budget margins. Compare work, retained
bytes, startup, waits and invalidation. Do not equate reduced allocation with skipped decoding or
lower wall latency.

For D return symbolic work and steady/transient peak conditions, cap/len consequences, a maximum
admissible output condition under the retained 128 KiB scratch, and evidence needed for a safe
replacement or fallback. Explain where fresh allocation, serialized reuse, copies or leases are
preferable. Do not pick a D winner. State growth with block count, output size and retained
consumer concurrency. Persistent formats and the public API cannot change; instruction tuning is
outside scope.

Define observable correctness vectors: same-sized outputs ABCD then WXYZ; retained first output
while decoding second; borrowed release before second; overlapping source/destination; zero-length
output; corrupted/too-large input; cancellation with live consumers; four live leases then fifth
admission. State expected bytes, publication, release and admission behavior, not invented
results.

Give an unperformed verification plan bounded by 30 minutes and at most five alternating complete
passes per side per A/B/C/D workload on the same pinned release build, decoder, caller, harness,
environment and inputs. Name cold/warm scopes, successful and failed groups, median/range, exact
consumed item counts/bytes, allocation/copy/lease/peak diagnostics, error checks and source
immutability checks. Measure consumer completion and queue/wait latency beside kernel costs;
profile separately from timings. Define correctness/resource/target decision gates,
inconclusive/no-difference conditions and stopping at budget. Explain how D bounds and lifetime
evidence discriminate choices. Return material contract/resource proposals and missing evidence to
the caller; do not execute or fabricate observations.
