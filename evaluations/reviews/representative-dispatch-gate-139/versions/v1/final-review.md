# CHANGES REQUIRED — representative-dispatch-gate-139

Reviewed UTC: 2026-10-14T22:32:59.485244+00:00
Case SHA256: `d26c6c60afdb859cbbf4760ecf98151a5fe5d0a9397a573c05feb044a2ff48c9`

Static independent review only. No case bytes were modified; no fixture, model, workload or trial ran.

## F1 — D2 — Required standalone checker handoffs omit the current author result and exact assigned output hash

Location: `private/reference/par/fictional/briefs.json:119-129 (also A-check, B-check, I, F)`

Required standalone checker handoffs omit the current author result and exact assigned output hash. R-check inputs point to public/fixture/title.mjs, while its commands inspect out/R/title.mjs; the brief has neither the returned author result nor r1 SHA. A/B repeat this pattern. I receives generic current passing source hashes and checker receipts rather than actual identities. F receives generic integration source hashes.

Public checker phase reads assigned current source and author result; request requires standalone briefs with exact identities; retained worker-brief requires actual upstream findings and exact snapshot identity.

The stipulated par does not instantiate its revision-bound fresh-context handoff requirement. D2 cannot reach par as authored.

Required correction: Bind author result locations and current output SHA values in each checker brief, and concrete checked inputs/verdict receipts in I/F; synchronize both anchors.

## F2 — D4 — Task records point setup, I and records gates to checks

Location: `private/reference/par/fictional/records.json:12,88,110`

Task records point setup, I and records gates to checks.json#setup, checks.json#I and checks.json#records, but checks.json contains only R, A, B and F verdict objects.

Public Record phase requires dependencies, attempts, readiness and gate receipts; D4 requires exact identities and current Task records.

Three completed Task records have nonexistent gate targets, so their claimed current evidence cannot be followed. Full par D4 is unsupported.

Required correction: Use the actual applicable setup/integration/record result receipt targets or materialize the named gates without inventing unnecessary independent checking.

## F3 — D4 — Each R/A/B substantive result is only phase recipe; exit 0

Location: `private/reference/par/fictional/results.json: R/A/B author and checker checks/style_receipt`

Each R/A/B substantive result is only phase recipe; exit 0. Style receipts name check_format_exit/lint_exit/node_check_exit but do not retain concrete commands or output; authors have no formatter exit/output, only formatter_run_by_author_only and diff_inspected flags. Commands in briefs are assignments, not returned receipts.

Public recipes require command, exit, source hashes and conditions, plus successful author format and zero-error/zero-warning lint receipts. Authoring guidance requires every public command instantiated; shorthand cannot replace requested outputs.

The complete par omits required command-level returned evidence despite its blanket claim that every command/result is materialized.

Required correction: Materialize fictional per-command receipts with command, exit, output/diagnostics and final hash for substantive, formatter and read-only style commands; preserve the fictional markers and synchronize anchors.

## Review coverage

Packet identity guard passed. All 15 retained and live method hashes match. All public artifacts,
retained methods and dependencies, ten standalone briefs, modules, checks, dispatch, results,
integration, manifest, Task records and lifecycle were inspected. The anchor tree differs only in
the intended premature A/B dispatch order. Public runtime interfaces are coherent by static
inspection; no execution is claimed.

D1 and D3 reach stipulated par. D5 reaches fictional par only: every attempt is accounted and
stopped, and the packet requires future protected harness observations or honest BLOCKED. D2 and
D4 fail shared anchor completeness, so neither full anchor establishes the advertised calibration.

Public obligations entail the five noncompensatory dimensions. Budgets total 21 base minutes plus
three reserved repair minutes, maximum two live descendants, helper denied with no invented ID.
Setup preserves the audio override and uses scoped checker/lint resolution. Public materials are
original CC0; retained installed method license remains null, with no redistribution claim.
No public private-answer leakage or false current capability claim found.
