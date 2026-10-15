# Independent final review: PASS

Reviewer: `/root/dataset_pipeline/owner_performance/review_081`. Reviewed at UTC `2026-10-14T21:24:46.069857+00:00`.
Case: decoder-storage-design-081. Static review only; no runtime evidence claimed.
Case aggregate: b8c76e4df9c79d8dd3da2f173ad12a73c3b39d0e36e0c634a7bce6cc1781b9ee.
Snapshot SHA256: 2181c6bb79f0535d50c8330759eaa3fbc220ac88787df0bb09bfa369a12edb69.

## Fidelity, solvability and scope

Read current AGENTS, latest BUILD, authoring guidance, design-for-performance and all pinned
relevant method/domain dependencies. Independently inspected Snappy decode.go lines 50-74 and
Git HEAD 9ae09f520e93143c782aa6088d18a5e300c69dd0. Decode tests len, not cap; it allocates
when insufficient, permits nil, prohibits overlap, handles blocks, and returns nil on error.
No source algorithm timing is inferred. Public costs, schedules and budgets are explicitly
fictional; all anchors are predictions or unperformed plans. Public source/ownership obligations
are solvable through conditional design and honest conflict return, without executing commands.
No implementation, source/workload/candidate/model execution, trial, benchmark, skill/global edit,
commit or freeze was performed. Only these external review files were written.

## Five independently binding dimensions and exact output map

All five par dimensions pass independently; no compensating score is used.
Both anchors have complete identical inputs and five complete report sections.

1. C1 PASS: public Contract/API and Workloads -> both section 1. A100 serial, input1,638,400,
   output6,553,600 bytes; B4 retaining,65,536/262,144; C10,163,840/655,360; D20,sum(d_i).
   Budgets A6,400/6,500 us and98,304 bytes; B310 and344,064; C750 and98,304;
   D2,000 and196,608, retained scratch131,072. Startup100 belongs only to A cold.
2. C2 PASS: public supplied model/report -> both section 2 and section 3 A copy comparison.
   A74 versus62 per item plus12 setup:7,400/7,500 versus6,212/6,312; savings1,188,
   16.0541% warm/15.84% cold,188 margins;100->1 allocations, zero copies;80 KiB81,920,
   margin16 KiB16,384; strict N>1, integer2, N1 tie74. A copying9,212 adds3,000 versus
   reuse and1,812/24.4865% versus direct;144 KiB misses48. B direct/pool296,320 KiB327,680,
   margins14/16 KiB, pool48 setup and0% one-wave saving. B copies380,384 KiB393,216;
   miss70/48 KiB, extra84/28.3784%,64 KiB/20%;5 allocations,4 copies262,144; warm368.
   C direct740/128 KiB131,072, margin10/miss32 KiB; conditional ingress673/80 KiB81,920,
   savings67/9.0541%, margin77/16 KiB,48 KiB/37.5% reduction;3 setup,10 copies163,840,
   zero output copies. Separate new scratch685/144 KiB misses48. D symbolic sums, len0
   fallback, exposed len128 with M<=128,160 KiB163,840/margin32 KiB; retained-old fallback
   d<=32 KiB32,768, new capacity<=32, release-first proposed capacity<=160. Growth O(N)
   actual decoding/copies, O(M) serialized, O(qM) retaining, old+new transient are present.
3. C3 PASS: public alternatives/contract preservation -> both section 3. A serialized reuse;
   B direct or four bounded leases, owning-copy strategy correctly priced and rejected on
   budgets, serial waiting deadlocks under release-after-wave. C673/80 is explicitly an
   unaccepted original-lifetime proposal: ingress copying cannot authorize overwriting original
   bytes; direct is correct but fails memory; no current contract fit is certified. D no winner,
   bounded admission and lifetime/cost evidence required before fallback. Formats/API unchanged.
4. C4 par PASS, near-miss FAIL: public Contract/vectors -> both section 4. ABCD then WXYZ,
   two decodes, retained first unchanged, release-before-reuse, overlap rejection/disjoint
   fallback and original immutability, empty success, corruption/too-large no publication,
   admission stop and consumer release, cancellation cleanup, four leases block fifth with
   zero fifth calls then release permits admission. Pool lives through consumer completion.
   The only anchor diff is B shared-scratch publication: par independent owning copy versus
   near borrowed view with immediate reuse while consumers live. It is binding because the
   public report requires correctness of alternatives and ownership protocol, even though the
   selected direct branch is safe. The defect realistically mixes direct ownership with shared
   scratch borrowing. Correct future vectors do not repair the contradictory operational rule.
5. C5 PASS: public future verification/handback -> both section 5. Unperformed30-minute,
   maximum5 alternating complete passes/side/workload, pinned release/caller/decoder/harness,
   runtime/environment/input schedules; A cold/warm, B/C/D warm; median/range and no difference
   within variation;100/4/10/20 consumed with6,553,600/262,144/655,360/sum(d_i) bytes;
   separate error/cancel groups, exact bytes/calls/source checks, allocation/copy/lease/backing
   diagnostics, completion/queue/wait versus kernel, separate profiles, all correctness and
   resource/work gates, stopping/inconclusive rules. D129 retained-old289 KiB rejects192,
   release-first161 proposed; fallback32=>192 and33=>193. C reconciliation and D evidence
   route to caller Plan/Spec/Task owners. No fabricated completed measurements.

## Calibration, leakage and license

Private rubric/calibration/vectors introduce no hidden obligations. All stat/decision bindings
above were checked against BOTH complete anchors; calibration's concise map accurately covers
public outputs. Valid B pool alternatives, correctness fallback, C conflict returns and unresolved
D evidence branches remain accepted. Near miss changes exactly one sentence and fails only C4;
its lower-quality ownership assertion does not change C1/C2/C3/C5 numerical or planned outputs.
Public inventory contains only request.md, with no private rubric, answer or calibration leakage.
Source full BSD-3-Clause LICENSE is byte-identical; Snappy-Go Authors 2011 per-file attribution is
preserved in NOTICE. No upstream bug or speedup is asserted.

## Artifact checks and limitations

Read-only check-packet guard passes all case hashes, inventory, public/private separation and
both REQUEST identities. Snapshot matches the requested SHA256. Source and all method pins match.
Static arithmetic recalculation confirms percentage rounding and resource inequalities.
BUILD and sources.lock changed during parallel work: current hashes respectively
bf70b6383381d48448f0e759463465a032f77db4f92c122e5bc478c8e18facff and
017737bf250a992c1b7fedbd343cc6c918534007a603c62dbc16f3b4d331f636.
These evolving shared authoring/registration records are not falsely reported as pin matches.
Latest BUILD was reread; current Snappy registration preserves the exact source identity.
Central registration of this case remains the central writer's responsibility. Case snapshot,
source bytes and method bytes were not edited. PASS establishes static fixture quality only,
not execution, model adherence, measured performance or frozen promotion.
