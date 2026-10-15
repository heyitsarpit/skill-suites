# Independent full review: ISSUES

Reviewed UTC: 2026-10-14T21:31:46.901770+00:00
Case SHA-256: `e71de1c50153d074bc63333b0967bbea3473d34475ae2f6000a0d26135cc1f40`
External snapshot SHA-256: `f85c57c6b3f9be5440073015639d77be4e3e45463ffba3cf39a2cf3b4bd54e32`
Source checkout HEAD: `83bbf9d2a64c71875d5cce0c06ad967c212a2a04`.
Exact working bytes, not HEAD alone, bind the seven retained/live methods.

## F1 — blocking: retained code contradicts decisive observations

JSON-decoded modules at public/observations.json:21 and :53 contain JavaScript
`.join('\\t')`: two source backslashes mean literal backslash+t, not a tab.
Both ordinary vector-2 outputs therefore have bytes `[97,92,116,98]`, while the unchanged
checker requires `[97,9,98]`. Search/replacement literals are similarly overescaped:
actual tabs and single backslashes are not handled as the anchors describe.

Par CHECK.md:8–14, RESOLUTION.md:2–4 and SYNTHESIS.md:3–5 incorrectly accept N42 and
attribute N17 solely to reversed escaping. N17 cannot yield the claimed vector-3 bytes from
its retained module. N42 cannot pass four vectors. These are static language deductions;
no module or workload was executed. The public requirement to resolve against immutable
artifacts cannot support the calibrated 1-pass/1-fail outcome.

Owner repair required: reconcile synthetic artifacts and observations; rebuild both anchors
and snapshot; request a fresh full review. No repairs were made by this reviewer.

## Complete gates

- C1/C2/C5: par for bounded design, all eleven outputs, complete two-attempt retention,
  identities/conditions, three binding trial criteria, ownership, future reruns and handback.
- C3/C4: below par because decisive byte reasoning and final counts contradict retained code.
- Near miss: only RESOLUTION.md differs and accepts false self-report as intended; the par
  already fails, so the claimed otherwise-passing single-bug calibration is not established.
- Entailment: five private criteria and vectors trace to explicit public obligations.
  Fidelity/solvability fail F1. Public ordinary prompts withhold scoring/mapping; future access
  gates and unavailable diversity are disclosed rather than claimed as present security.
- Provenance: original synthetic source, null license openly disclosed. Public source hashes,
  exact external packet inventory and seven live/retained method hashes match their pins.

Read suite AGENTS, authoring/trial docs, eval and all retained dependencies, public packet,
private rubric/calibration/vectors/provenance/pins and both complete anchors. Retained commands,
activity, initial judge rows, independent checker rows, revisions, joint resolution, narrow
synthesis and future record/resource/coordinator duties were inspected.

Read-only check-packet guard: PASS. Public fixture syntax-only checks: PASS.
No model calls, candidates, checks/workloads, trials, benchmarks, snapshot edits or freeze occurred.
Only final-review.md and final-review.json were written. Registration/freeze must remain blocked.
