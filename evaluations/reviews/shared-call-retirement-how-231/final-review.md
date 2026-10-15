# PASS: shared-call-retirement-how-231

Independent full static review at 2026-10-14T21:20:52.653571+00:00.
No repairs required. Freeze and registry promotion remain separate.

## Identity and source facts

- Skills Git root: /Users/arpit/Developer/workflow/skills.
- Skills HEAD: 83bbf9d2a64c71875d5cce0c06ad967c212a2a04.
- Case SHA-256: f90b6b5be786251b88d131e1820f99029834f6b0e5073d44b7505d9f2b8802fc.
- Snapshot SHA-256: fc019bf9c3385f06231c35fb42e3a5878f3476b7bf8c83e2a46bc4ff6e831c7b.

The read-only packet guard passed for all 17 files, inventory, exact aggregate and identical
reference requests. All nine method snapshot bindings match exact current bytes.
Both upstream file hashes match the snapshot; local groupcache HEAD is
2c02b8208cf8c02a3e358cb1d9b60950647543fc. All three fixture modules pass syntax checks.

Pinned singleflight.Do installs one call and lets duplicates wait for its val/err.
The leader assigns val/err, signals wg.Done, then deletes the map key.
This suppresses overlapping work without persistent caching. The original synthetic fixture
retains those teaching facts but supplies no locks, loader execution or real concurrency proof.
The private upstream license is byte-identical Apache-2.0, Google Inc. 2012.
Public CC0 covers only original synthetic material, including fictional explorer records.
It does not relicense upstream or method material.

## Fidelity, solvability and leakage

This is a cross-file complex how question, rather than a generic explanatory essay.
The bounded adaptation assesses Step 2a's three scoped leader/waiter/publication angles and
Step 3's synthesis of supplied findings. Actual worker spawning is explicitly excluded.
The par supplies each angle's entry, files, boundary and gap; each finding covers components,
flow, files read, boundaries, non-obvious behavior and open questions.
The synthesis merges admission and publication overlap, checks current code and resolves
L1=false, W1=false and P1=true. It separates absent intended contracts and execution evidence.
All five human explanation sections and a compact causal diagram are present.

The public code and assumptions determine every requested result without private facts.
No commands or measurements are requested; none need to be added to the answer.
Public inputs contain no rubric, anchors, source pins or private provenance.
Synthetic misleading claims are task evidence, not leaked judge instructions.
Equivalent headings, compact angle tables, prose ledgers and ASCII diagrams remain valid.
Exact function references are sufficient; mandatory line citations would narrow valid answers.

## Independent calibration

Five qualitative criteria are noncompensating: every criterion must reach par.
Each criterion binds directly to the public request and verification vectors.

| Criterion | Par anchor | Near miss |
| --- | --- | --- |
| 1: scoped angles | par | par |
| 2: source-checked findings | par | partial |
| 3: reconciliation | par | fail |
| 4: explanation and all vectors | par | par |
| 5: evidence and stop | par | par |

The exact diff changes two sentences carrying one consequential semantic bug:
it confirms W1 and rejects P1 by claiming retirement precedes publication.
Current service.complete plainly invokes publish before retire.
Other facts, explanation and all final vectors remain correct. This realistic internal
contradiction is rejected by criteria 2 and 3; correct settled states cannot compensate.

## Complete static vector audit

| Point | Roles/identity | Ordered keys | Cumulative starts | Ordered deliveries |
| --- | --- | --- | --- | --- |
| S1 | A leader, B waiter, C leader | x,y | x,y | none |
| S2 | none | y | x,y | Ada:OK, Bo:OK |
| S3 | D leader; D.call != A.call | y,x | x,y,x | Ada:OK, Bo:OK |
| S4 | none | none | x,y,x | Ada:OK, Bo:OK, Cy:ERR, Dee:OK |
| E1 | A leader, B waiter | none | x | Ada:ERR, Bo:ERR |
| E2 | C leader; C.call != A.call | x | x,x | Ada:ERR, Bo:ERR |

All six par rows match source tracing. Completion delivers leader then waiters, removes the key
on either result object and permits a fresh call. Map insertion order explains y,x at S3.
No historical rationale, loader timing, cancellation, scheduling or recovery proof is supplied.

Only static inspection, packet identity checks and syntax guards were performed.
No model, candidate, harness, source workload, trial or benchmark was executed.
No skill, setting, case byte, registry or freeze was modified.
