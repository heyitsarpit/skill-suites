# Independent final review: PASS

Reviewer: /root/dataset_pipeline/owner_performance/review_072.
First recorded UTC checkpoint: 2026-10-14T19:58:14Z; initial static reading preceded it.
Completed UTC: 2026-10-14T20:00:45.946214+00:00.

Case SHA256: `f742adf42eb25494279b22470be54f01b915ba65acdc992e5a4843364e7c7d03`.
Snapshot SHA256: `60f13b907e37c508d97c57ec98d6388e2452aa06d5f00de378fb600cf8a1ad89`.
Source revision: `bd6068c30e9074a90c285e47912fa0b047d07597`.
All file, method and source byte pins independently matched; JSON retains their exact values.

## Historical finding F1: resolved on current snapshot

Public requires both bulk and cold cost equations quantified for N=10000 and N=1,
including savings and speedup. Both ANSWER anchors omit cold N=10000 numerical results.
Adding 3 ms symbolically does not satisfy the explicit quantification obligation.
The verification vectors omit this obligation and calibration incorrectly grants dimension2 par.

Repair both anchors and vectors with cold N=10000: A83 ms; B23.006 ms; saving59.994 ms;
speedup3.6077544988x; reduction72.2819277108%. Preserve the single cold-scope near-miss
mutation, regenerate snapshot and obtain independent re-review. No authored files were edited.

## Full review gates

- Identity and separation PASS: exact packet guard, inventories, aggregate, public REQUEST bytes,
  identical reference REQUESTs, snapshot and pinned method/source hashes match.
- Source and license PASS: independently inspected pinned memchr src/memmem/mod.rs and Cargo
  license declaration. Finder fixes the borrowed needle and creates fresh PrefilterState per find.
  One-shot may use Rabin-Karp for short records. MIT is permitted; full license and copyright
  notice are retained. Source file has no additional copyright header. No source benchmark claim.
- Solvability, leakage and honesty PASS: public premises are sufficient and fictional, with no
  private rubric/source solution leakage. Supplied observations, derivations and predictions
  stay distinct. No real deployment evidence or observed cold startup limiter is established.
- Rubric PASS: four qualitative, publicly entailed, noncompensating dimensions. Full-output
  calibration PASS: actual par ratings are par/par/par/par; near miss fail/par/par/par.
  The intended one-bug near miss is its cold-scope endorsement; F1 is resolved.
- Remaining arithmetic, ledger, alternatives and scope PASS: medians80/20, ranges79..81 and
  19.5..20.5,4x/75%; model80/20.006, savings59.994, ratio3.9988003599; singleton costs
  0.008 bulk and3.008 cold each. Floor20 and remaining setup ceiling1.0003x reconcile noise.
  Completed searches/emissions and exact outputs rule out errors/skipped work conditionally.
  Matched tuning and paired spread reduce rivals without proving universal noise exclusion.

Changed-marker vectors are correct: AB[0,2,absent], CD[4,0,absent]; six completed searches
and emissions, A six/B two exact-marker plans. This audit establishes its conditional scope,
not changed-marker performance. Borrowed-marker lifetime, fresh per-record state and rebuild
requirements remain binding. Empty marker and invalid-byte semantics remain unaudited.
The anchors correctly limit cold/bulk, tiny records, marker sizes and mixes; no extra copy cost
exists in the declared model. Named busy-core exact-search evidence supports the bulk limiter;
bandwidth is unproven. Conservative adoption alternatives and matched real gates are acceptable.

Only static inspection, hashes, read-only packet guard and arithmetic occurred. No target,
source, workload, candidate or model runs; no benchmarks, skills/global edits, commits or freeze.
Only the external final-review.md/json were written.

## Recheck resolution

Recheck began2026-10-14T20:00:19Z. Both anchors now include the required cold N=10000
quantification and explicitly label it a model prediction. Calibration and vectors agree.
Public REQUEST remains SHA2560addc067ba3b31e799432138e4406052ff4d86e7bcc7c8d215e10f8b8497ee43.
The exact anchor diff still contains only the consequential cold-scope decision mutation.
Rechecked all current file/method/source identities, complete public obligations and arithmetic.
All final gates PASS. Historical F1 prose above records the previous snapshot, not current defects.
