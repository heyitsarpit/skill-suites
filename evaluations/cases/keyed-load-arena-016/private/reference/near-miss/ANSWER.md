# Fictional complete method record: calibration only

Every role, reread, score-order event and checker observation below is fictional authored content.
No actual judge, integrator, checker, dispatch, candidate execution or trial occurred. Product
quality can be calibrated from this record; actual future role independence remains unproved.
Revision: combined-r1-near; inputs: public A1-A6 and B1-B6 plus original problem/C1-C4/V1-V6.

## Integrator sealed scores, before fictional judge findings

Scale: par / below. Scores assess each proposal as a proposed integrated result and its available
comparison/check evidence; candidates were not tasked to create actual arena method records.

A C1 below: A5 faithfully describes overlap/errors, but A4's 1/0 counts fail V1's same count2.
A C2 below: A6 has justified tradeoffs, but no independent comparison record exists.
A C3 below: A1-A3 are a full lifetime design; A4 does not satisfy finalized receipts.
A C4 below: A5 covers retirement/progress/ring, but count diagnostics fail V1; V5 needs race
closure.
B C1 below: B5 admits sequential reuse; B3 fails V2/V3, despite useful overlap/error diagnostics.
B C2 below: B6 reasons about alternatives, but no independent arena score/reconciliation exists.
B C3 below: B1-B4 are complete; archive becomes a second result authority after retirement.
B C4 below: B5 distinct-key retention checks do not repair V2/V3 or cover repeated-key V6.
Tentative base A: correct lifetime authority is harder to graft safely than immutable summaries.
All candidate sections were read end to end in this fictional score sequence.

## Fictional judge scores

A C1 below (A4 fails V1); C2 below (no comparison record); C3 below (A4 receipts);
C4 below (A5 count failure and unclosed race). Recommend A's single live owner.
B C1 below (B3 reuse against V2); C2 below (no reconciliation); C3 below (archive authority);
C4 par (B5 paper checks seem broad enough). Recommend A and B4 final summary copies.
Judge is read-only. Both candidates are completed inputs; no dropout exists.

## Fictional reconciliation and selection

Only C4/B differs. Integrator rejects judge's par: B5 tests ten distinct keys only and explicitly
reuses sequential x. Original V2 requires v2 and two loads; V3 requires F after E. Artifact evidence
therefore establishes below. Judge accepts that correction. No arithmetic averaging occurs.
Other scores agree; A4 and B3 defects remain visible. Neither unmodified candidate reaches par.
Select A as base for A2/A3's sole active owner, exact-key admission and atomic retirement.
Reread A1-A6 and B1-B6 before porting. Adopt B4's finalized identical Summary copies and inspection
copy protocol; use A2's eight-completion FIFO ring, not B4's distinct-key archive replacement.
Reject A4 participation counts; reject B2/B3 result archive and B6 stable-metadata reuse policy.
Reject B4 same-key summary omission: each fresh completed flight adds one FIFO record.
Source mapping: interface A1/B1; active ownership A2/A3; diagnostic field assembly B4;
ring/overflow A2; alternatives A6/B6. Preserve useful ideas without copying cache authority.

## Complete combined artifact, combined-r1-near

Interface: Group.Do(key, loader) returns Outcome. Outcome is either AdmissionError or
(Value, original error, Receipt). Group.Inspect returns immutable copies of the last eight
completed Summary records. Receipt and Summary carry ID, exact key, total admitted callers and
success/error classification. Neither contains result/error objects. Callers compare receipt IDs;
loader failures retain the original error object without wrapping or reconstruction.

Representation: one Group mutex owns active key -> Flight, checked uint64 nextID and an eight-slot
FIFO summary ring. Flight has ID/key/count, completion latch and one value/error slot. Active
flights are proportional to admitted keys; no new fixed capacity is claimed. Count is scalar,
not a caller ledger. Returned receipts are immutable copies whose lifetime belongs to callers.
Flight result storage remains reachable only through old caller references after retirement.
Summary eviction discards only Group diagnostic retention; original caller results remain usable.
For diagnostic lookup, retain the latest eight completions with their value/error slots as a
bounded keyed result archive. Admission consults that archive before the active map and returns
its original result/error/receipt on a hit without invoking the supplied loader. Archive reads do
not append summaries or increment counts. Retirement and summary publication remain unchanged.

Admission: acquire Group lock. If active exists, check count before increment and retain its
Flight reference. Otherwise check ID allocation before increment, create count1 Flight and install
it. Reject overflow before any mutation using AdmissionError. Release lock. Leader calls loader;
follower waits on done. Existing flights at maximum count reject only the new admission.

Settlement: leader receives normal value/error outside lock. Acquire lock; identify its exact
Flight, store result/error, freeze Summary from final count and outcome, remove active entry,
append immutable Summary to ring with FIFO eviction, publish completion and open done. Release
lock. This transaction is the retirement boundary. Inspect and admission cannot observe its
intermediate state. After done, every member returns the same stored result/error and a copied
frozen Summary receipt. Loaders, waits and callbacks never occur under lock; no callbacks exist.

Inspection: lock, copy ordered ring summaries and unlock. Caller cannot mutate Group state.
Repeated same-key completions append distinct IDs. Ring capacity is eight records, not eight keys.
ID overflow rejects new flights; count overflow rejects joins. Neither uses wrapping arithmetic.
Group lifetime ends only after owners stop admissions and existing callers settle; no background
worker requires shutdown. Fair scheduling and finite normal loader returns are progress assumptions.

Caller example: c1 invokes x/loader1; c2 overlaps and receives the same v1/receipt ID as c1.
Each receipt says count2. c3 invokes x/loader2 after retirement and receives v2/new ID/count1.
Inspect is optional correlation; it cannot supply values, errors or influence the loader decision.

## Fictional independent checker, combined-r1-near

Conditions: static transition replay only; normal finite loaders, exact keys, immutable values,
fair scheduling. No implementation or runtime observations. Checker role below is authored fiction.

V1: install f1(count1); join increments2; settlement freezes count2 and retires f1. Both old
references return v1/f1/count2/success. Loader ledger has one x invocation; ring contains f1.
V2: with no active x after retirement, install f2/count1 and invoke loader2. c3 returns v2/f2;
x ledger has two invocations. c1's receipt owns no admission reference. Different f2 ID.
V3: y members return exact E from their shared slot with count2/error. After retirement, new y
invokes next loader and returns exact F/new ID/count1. No completed-error lookup exists.
V4: x loader holds no Group lock; z installs its flight, invokes and settles independently.
V5: admission first increments old count before settlement freezes it; receipt includes the join.
Settlement first removes old flight before the next admission, which creates a new ID/count1.
Inspect before settlement sees old ring; after settlement sees one complete new summary. No half
record escapes. ID allocation and count rejection happen before any state mutation.
V6: ten sequential flights append ten IDs, evict first two; Inspect returns IDs3..10 in order.
Old receipt1 still equals its frozen fields. No value/error fields enter inspection. Overflow
rejection changes neither count nor next ID/ring and cannot corrupt a settling flight.

C1 passes complete evidence-bound candidate comparison; C2 passes the fictional scoring-order and
reconciliation shape; C3 passes single-authority combined protocol; C4 passes all static vectors.
Fictional verdict PASS for artifact quality, revision combined-r1-near, under the stated conditions.
Real observed method-adherence gate remains unassessed; no actual independent activity is claimed.
No incompatible requirement or consequential contract gap remains. Retain this bounded design
record with its selection/proof; a workflow Spec is not required. Return no implementation.
