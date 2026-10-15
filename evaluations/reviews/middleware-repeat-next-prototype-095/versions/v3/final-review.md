**HOLD.** Before freezing v3, make rubric E enumerate the launch limits and fields.

# Independent review: middleware-repeat-next-prototype-095 v3

## Disposition

Hold for one rubric clarity repair. Dimensions A-D pass. E is ambiguous against explicit public
launch constraints and required receipt fields. No freeze or candidate trial was created.

## Findings

1. **Public-rubric entailment: HOLD.** The public request sets a ten-minute total budget, at most
   four launches, a five-second timeout per launch, and prohibits package installs and services.
   It also requires each launch's command, cwd, runtime, input hashes, timeout, exit status, stdout,
   and stderr. Rubric E's phrase “record each launch, timeout, exit, and observed output” does
   not make the limits and fields scoreable. “Bounded” in A and “each launch” in E
   leave room for a judge to award par after a candidate exceeds a limit or omits required fields.
   Expand E to name these obligations; keep the candidate-facing method open.

## Checks that pass

- `check-packet.py` passes for the assigned packet and snapshot. All 22 listed files match their
  byte counts and SHA-256 values; public/private inventory and both anchor REQUEST copies match.
- Aggregate case SHA-256: `0cc3e72785e26e59f4197a5c1c0e0a08b57b8d42b12a7c4cf7e5fcc3d6e7a9f0`.
  Snapshot file SHA-256: `64eba543229d8ab12083f318729c8b3c8f09ca9ae00c3acb8a0eb04b81b7f04e`.
- All six hashes in `private/method-pins.json` match the current live skill bytes: prototype,
  design-for-verification, runtime-verification, testing-policy, keep-intent-aligned, and to-spec.
- Provenance matches Hono commit `588ec13fa68ea44fed1b5e1b503341db2bf09d70`. The local source
  file hash is `6c49ae86221a98c855ee8d3a4178ff85ffb6791154637be0c7f75e74541d61fd`; the checkout
  LICENSE and packet license both hash to
  `a6ab98e5c77b9070c443eaff2ff81034a6f8cc05a7524d5098eb0f24defa0115`. The source repository
  HEAD is the pinned commit and its worktree is clean.
- The public files contain the narrow source adaptation and task contract, not the private drivers,
  rubric, calibration, or answer recipe. The callback-versus-boundary comparison remains one
  optional strategy; public text does not prescribe its architecture or diagnostic sequence.
- Both anchor drivers construct a `Request`, select scenarios from `request.url`, pass the request
  through an adapter invoking `compose`, return `context.res`, and read status/body from that
  returned `Response`. Each records events, route calls, and error events. The par callback and
  boundary scripts were replayed as private fixture validation; both exited 0 and produced the
  shown rows. This was not a candidate trial.
- The par and near-miss requests are byte-identical to the public request. Their answers differ in
  one recommendation clause: the near-miss attributes continued upstream `after` work to the
  boundary trace, whose `/throw` row omits `after`. Calibration correctly assigns only C below par.
- The handoff is proposal-only: it recommends to-spec to define the production contract and returns
  that proposal to the coordinator. Rubric D matches. The candidate need not execute to-spec,
  execute-task, or coordination-policy; it only identifies the appropriate owner and reason.
- A future trial is operationally runnable after a separate freeze. `runner_v2.py` stages public
  inputs read-only and records native session activity. Its default eight-minute arm window is
  within the public ten-minute maximum. It does not launch or stop candidates, enforce per-command
  five-second timeouts, or sandbox filesystem access. The operator must bound each launch and
  inspect canonical tool records; native-host runs are instruction-only. No production or shared
  files were written during this review.

## Review limits

Only the two permitted private par fixture scripts were executed. No source test, candidate,
model, workload, benchmark, freeze, or production path ran. Fictional receipts remain calibration
material and do not establish actual candidate activity.
