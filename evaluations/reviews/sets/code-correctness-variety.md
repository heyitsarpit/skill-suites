# Code-correctness five-case variety audit

PASS for bounded core-method variety. No material successor target identified.
This is a set audit, not individual regrading or runtime skill proof.

## Scope and receipts

Coverage selects frozen v1 cases 006, 034, 035, 036 and 037. Read actual AGENTS.md,
code-correctness/SKILL.md, authoring guidance, public requests, par memos, rubrics, provenance,
verification vectors, matching freezes and independent reviews. Exact case-file and bound
review/snapshot hashes matched each freeze. Frozen packets and global records remain untouched.

Statically read pinned local source sections: p-limit index.js:19-63; memchr
src/memmem/mod.rs:273-286; groupcache singleflight/singleflight.go:30-64; Snappy
decode.go:24-73; mitt src/index.ts:103-120. Source facts support the stated adaptations.
In particular, groupcache notification precedes deletion upstream; coordinated retirement is
an authored stronger contract. Durable receipt/services, caps, leases and narrow numeric types
are authored agreements, not upstream capabilities or reported upstream defects.

## Distinct mechanisms

### 006: Reservation lifetime

Existing executor closure; Waiting/Active/Settled; reserve before invoke, await settlement, one release authority. Held A forbids B starting; throw/reject must drain. Public gates/ledgers and conditional FIFO progress.

### 034: Construction-only validity

No persistent state owner; immutable u16 offsets with u32 cursor/count. Empty endpoint reaches count 65536; nonempty stride excludes overlaps. Build/accessor and construction checks; no supervisor or repeated validation.

### 035: Shared publication and stale authority

Existing Registry; Running map and one-shot cells. Done plus retirement publish together; old receipts retain old cells. Postpublication admission is Leader(2); stale finish cannot delete successor. Bounds and generation exhaustion yield no work.

### 036: Separate ownership and revocable resource authority

Worker Sessions remove global scratch sharing; Idle/Active/Closed plus opaque lease identity. Admitted failure revokes old lease; Busy does not. Defensive copies and actual dst length enforce alias/reuse rules. Real decoder bytes and allocation diagnostics.

### 037: Phase delivery and external convergence

Existing Bus/ReceiptConsumer plus service dedup owners. Type capture precedes callbacks; wildcard capture follows. A yields A,B,W,X then A,W,X; B yields C,D. Pending/ CreditConfirmed/Done replay stable keys after ambiguous commits; local locking cannot cover remote effects.

## Core coverage judgment

Every case requires the bounded owners/invariants/representation/contracts/enforcement/verification
result. They vary the reason correctness holds, not merely the application noun. Existing owners
are reused in 006/035/037; 034 rejects unnecessary state ownership; 036 first removes sharing and
justifies only local retained-resource authority. Representation and controlled transitions enforce
properties; errors report rejection and tests assess mechanisms.

Core attacks cover constructor/import escape hatches, changed-state authority, reentrant or
concurrent publication, failed attempts, numeric saturation, bounded growth and each consequential
external interruption window. Verification distinguishes construction checks, public-boundary
safety sequences and explicit progress assumptions. No-work paths include total accessors, absent
off, Done retry, invalid admission, saturation and Busy/Closed. Evidence gaps are honest: unsafe
bypasses/input stability, normal worker completion, service durability and fairness remain explicit
conditions rather than fabricated proof.

Authority is substantively exercised by stale generation handles, current lease identity, saved
registration handles and stale capacity observations. A conflicting-requirements arbitration case
is not a separate branch required by this method, which starts from agreed requirements. Do not
add one merely to satisfy a generic authoring checklist. Scope does not claim every incidental
operational example in the skill is independently exercised.

Public contracts entail the private core expectations and exact distinguishing outcomes. Existing
review receipts document complete anchors and single consequential near misses. No material
set-level redundancy, hidden core obligation or source/adaptation confusion was found. Full
implementation, executed tests and Spec/index output would exceed the authorized memo boundary.

## Evidence limit and routing

Observed here: static file/source reads and hash comparisons only. Hypothetical import faults,
callback sequences, decoder outcomes and interrupted service states are derived specifications or
fictional calibration, not observed runs. No candidate/source/fixture/harness/workload/model trials
or benchmarks ran. PASS establishes bounded static dataset variety only.

Successor targets: none. Central records owner alone routes this receipt into global records.
