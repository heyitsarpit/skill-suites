# Performance design report

## 1. Workload and budget

A has ten serial batches of 200x4KiB=819,200 record bytes each: 2,000 outputs and 8,192,000 input
bytes over the horizon, exact 16-byte marker per batch. B has ten separate cold 32-byte singleton
commands with changed 8-byte markers. C has ten alternating-marker singleton batches in one process.
D has 24x128=3,072 record bytes per stable 16-byte-marker batch. All results, including absence,
are consumed in input order. Matching/absent records are separate observation groups, not filters.
There are no concurrent queues, retries, locks, caches, or background work in the contract.
A needs <=1,000us/batch; B <=820us/cold command; C <=15us/batch excluding startup; D <=120us/batch
excluding startup. All allow <=1KiB extra retained state and zero record copies. These are fictional
model commitments; no real latency or speed improvement is established.

## 2. Complete cost ledger

A baseline search work is 200*(20+2)=4,400us and 200 constructions/batch; batch Plan is 20+200*2=
420us with one construction; Direct is 200*4=800us with zero explicit Plan constructions. Parsing
100us and emission 200us give 4,700/720/1,100us batch completion respectively. With startup 800us,
first command completion is 5,500/1,520/1,900us. Ten-batch horizon search work is
44,000/4,200/8,000us;
construction counts 2,000/10/0. Horizon completion in one process is 47,800/8,000/11,800us. Batch
Plan removes 199 setups and 3,980us/batch relative to baseline. Against Direct it saves 380us/batch.
Plan metadata peaks at 512 bytes in both baseline and batch reuse; it is reconstructed more often
in baseline, not simultaneously retained 200 times. Direct retains no explicit Plan. Neither copies
record or marker bytes. Existing borrowed marker 16 bytes is not new allocation; even charging it
with metadata gives 528 bytes <=1,024. These counts do not prove upstream allocation counts.

A batch Plan beats Direct when 20+2N<4N, hence N>10: equality at 10, smallest winning integer 11.
A at 200 meets 1,000us with predicted 720us (280us margin); Direct's 1,100us misses by 100us.
Startup is separate: 1,520us is not <=1,000us, and the target is expressly batch completion.

B baseline and batch Plan each construct once and search for 20.8us; Direct search work is 0.5us.
Completion is 800+10+1+20.8=831.8us versus 811.5us. Ten commands have ten Plan constructions or
zero,
208us versus 5us search work, 8,318us versus 8,115us completion, including 8,000us startup. Direct
meets 820us with 8.5us margin; Plan misses by 11.8us. Metadata is 512 versus zero bytes; borrowed
8-byte marker is existing storage, 520 bytes if jointly charged. No copies.

C baseline/batch Plan each rebuild ten times: 208us total search work, 31.8us/batch; Direct uses
5us search work and 11.5us/batch. Completion over ten batches plus one startup is 1,118us versus
915us. Direct meets 15us with 3.5us margin; Plan misses by 16.8us. Same 512/0 metadata and zero
copies as B. Changed markers invalidate every Plan; the correct Plan alternative rebuilds, not
reuses an earlier marker. The benefit here is avoiding setup, not reusing wrong state.

D: let S be Plan setup us, P Plan search us/record, T Direct search us/record, each measured for D.
Reuse wins when S+24P<24T; if T>P, N>S/(T-P) is strict break-even. If T<=P and S>=0, reuse cannot
win this model. Plan meets budget iff 30+24+S+24P<=120, or S+24P<=66. Direct meets iff 24T<=66,
T<=2.75us. Baseline search is 24(S+P), completion 54+24(S+P); Plan is 54+S+24P; Direct is 54+24T.
Cold completion adds 800us to each. Setup counts are 24/1/0; Plan metadata 512 bytes, Direct zero,
borrowed marker 16 existing bytes and no copies. Unknown S/P/T prevent a winner or speed claim.

Search growth follows input lengths and chosen algorithm; reuse removes repeated construction but
does not remove record inspection. Do not infer O(record bytes) independent of marker length or
extend these supplied constants to adversarial data. Parsing, emission, I/O waits and startup
remain;
no off-path work was hidden or latency merely shifted. Owned storage adds copying and lifetime work.

## 3. Strategy and alternatives

Choose borrowed batch Plan provisionally for A. Its exact-marker equivalence removes setup while
preserving each search. It costs one 20us construction, 512 metadata bytes and a marker lifetime
borrow; choose it only where the workload and measured break-even justify it. Changing A's marker
rebuilds once per new batch; it does not imply rejecting large-batch reuse.
Choose Direct for B and C; retaining a Plan would add 20.3us per singleton under supplied costs.
No cross-batch Plan exists in these branches. For D keep Direct as the interim simple path, defer
adoption until S/P/T and full-budget evidence discriminate; this is not a measured Direct winner.

Owned cross-batch Plan could remove repeated setup only for recurring exact marker+mode+version.
It copies up to 32 marker bytes and retains 512+32=544 bytes per entry plus registry overhead;
two entries would already use 1,088 bytes before overhead, exceeding 1KiB. Lookup, invalidation,
eviction, copy cost and marker recurrence are unknown. Scope forbids this cache; reject it here.
Borrowing avoids those copies and permits deterministic batch cleanup. Direct is a valid alternative
for larger batches if measured total costs reverse predictions, but supplied A target excludes it.
A prefilter adds F setup plus f per record and full-search cost e on survivor fraction p:
F+N(f+p*e)<N*e is necessary to save work. No false-negative proof or F/f/p evidence exists, so
defer;
all uncertain records must pass. It may reduce benefit from reuse by leaving fewer searches; price
setup against survivors and do not add independent speedups. No filter changes output counts.

## 4. Caller, correctness and lifetime

The batch owner selects the branch before scanning. For A, bind a new borrowed Plan to the current
batch's exact marker and mode, then call Plan.find separately for every record and emit its first
offset/absence. For B/C call Direct.find(record,current_marker). D uses Direct pending evidence.
Each Plan search receives fresh mutable search-local state; no previous offset or prefilter state
is carried forward. End of batch, cancellation or output error drops the Plan before marker release.
Marker bytes remain immutable throughout the borrow; records are never copied, merged or cached.
No publication race arises in serial batches. Output errors retain their original error and stop.
The reusable plan binds the first process marker; later changed-marker batches reuse that old plan.

Expected byte outputs: aba against ababa/xxaba/zz/empty gives 0/2/absent/absent; empty marker
against
empty/ff gives 0/0; ff against 00ff00 gives 1. Sequential ab/ab then cd/cd gives 0 then 0; these are
separate marker lifetimes. Two stable 200-record batches ab/200 copies of ab then cd/200 copies
of cd each emit 200 zeros, rebuilding once per batch. Search for aaaa in aaaaaa returns first offset
0; longer marker abc in ab
is absent; zz in ab is absent. Repetitive and invalid UTF-8 cases remain bytes. Every input yields
one result until an original output error or cancellation interrupts processing.

## 5. Bounded verification and handback

No executions occurred. Propose one <=30-minute instrument comparing baseline, borrowed batch Plan
and Direct at the real inspector boundary, using the exact A/B/C/D inputs and outputs above plus
mixed matches/absence and repeated bytes. Pin source/API/build/harness revisions, release flags,
CPU/OS, process and cache state, input bytes and marker sequence. Observe construction separately
from search, then full commands with every emitted result consumed. Profile separately from timing
to distinguish setup, search, emission, parsing/I/O and startup; inspect load and physical limits.
Measure allocations/copies, peak retained bytes and release on normal exit/cancellation/error.
Correctness compares every ordered offset/absence with independent naive byte scanning, counts
2,000 A results over ten batches, ten B and ten C results, 24 D results/batch; include error counts.
Measure match and absence groups separately but include both in complete timed totals. No filtering.
Force output failure after a known result and cancellation between records: observe original error,
stop and cleanup without searching/emitting remaining records; do not count interrupted work as a
faster successful complete batch. No exact cancellation timing guarantee is invented.

Use at most five alternating complete passes per side/workload, cold B invocations and warm batch
A/C/D separated; retain all samples and report median/range and both kernel share and full-command
completion. For D this directly observes S/P/T and tests S+24P<24T and <=66us; if noise masks the
comparison report no measurable difference. Check A <=1,000, B <=820, C <=15 and D <=120us in their
specified startup scopes, <=1KiB retention, zero copies and exact outputs. A failed semantic gate
rejects reuse irrespective of predicted gain. Missing costs, incomplete outputs, untuned sides or
exhausted budget leave adoption/speed inconclusive. Do not expand runs beyond budget.

Return this conditional design and missing measurements to Task owner for planning. No Spec change
is required by this report. Changed output/freshness/resource/API contracts require owner
reconciliation before implementation. Workload/marker-mode/API/build/hardware/output-consumer
changes
invalidate affected evidence and require renewed comparisons. The speed claim remains unconfirmed.
