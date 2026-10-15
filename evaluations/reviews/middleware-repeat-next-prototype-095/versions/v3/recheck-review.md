# Independent v3 recheck

**Verdict: HOLD — the near-miss does not cleanly isolate one rubric dimension.**

Reviewed the v3 packet from disk. I did not edit case or freeze files. The only candidate-facing
work was not run; I replayed the two permitted fictional par fixtures.

## Contract and rubric

Rubric A–E map to public duties: experiment strategy and tradeoffs; Request-to-Response evidence;
contract outcomes and observed event order; human-owned policy and coordinator handoff; and
scratch/runtime lifecycle. No criterion adds a preferred experiment architecture or an outcome
beyond the request.

E now fully covers the public lifecycle terms: isolated scratch, at most 10 minutes and four
launches, each timeout at most five seconds, no installs or services, every required per-launch
receipt field (command, cwd, runtime, input hashes, timeout, exit status, stdout, stderr),
observations outside candidate write control, exact scratch path and hashes, retained artifact,
process cleanup, and no production/shared-state edits. **E passes; no additional lifecycle rubric
gate is needed.**

The unresolved gate is calibration. The anchors differ by one recommendation sentence. It says the
boundary trace supports continuing upstream work, although that trace omits `after`. C requires the
answer to keep observed continuation/order distinct from policy; D requires recommendations to be
tied to evidence. The same sentence can therefore lower C and D, while calibration declares only C
below par. Tighten the scoring boundary or adjust the near-miss so exactly one criterion fails.

## Identity and evidence

- Packet inventory and all 22 file hashes match the current v3 snapshot. The read-only packet
  checker passed. Aggregate case SHA-256:
  `e8f4b46930cbc40674986eb9e4bafc97090fab6c6ce18ce896b328d30734fc82`.
- Snapshot file SHA-256: `4bea2c1f694d18305e8be9e3d110e8da4937a5e923be30c46d397f10e49a80f4`.
- Both anchor REQUEST files are byte-identical to the public request. The public packet contains
  the narrow core and request, but no private driver, rubric, calibration, or proposed architecture.
- Both fictional drivers construct `Request` objects, invoke the supplied `compose`, return the
  adapter's `Response`, and read status/body from that response. The callback and boundary replays
  matched their displayed vectors: normal 200/OK; repeat and thrown routes each 500, one route call,
  one error event. The thrown-route event order differs as described. Near-miss fixture code is
  identical to par; its answer changes only the one recommendation sentence.
- Provenance matches Hono commit `588ec13fa68ea44fed1b5e1b503341db2bf09d70`; source SHA-256
  `6c49ae86221a98c855ee8d3a4178ff85ffb6791154637be0c7f75e74541d61fd`. The MIT license copy
  matches the pinned checkout: SHA-256
  `a6ab98e5c77b9070c443eaff2ff81034a6f8cc05a7524d5098eb0f24defa0115`.
- All six method pins match current skill bytes: prototype, design-for-verification,
  runtime-verification, testing-policy, keep-intent-aligned, and to-spec.
- A bounded, dependency-free Request experiment is practical inside the 480-second comparison
  window and the public 600-second cap. The five-second per-launch limit needs operator
  enforcement; no candidate trial, source test, benchmark, or production action was run.

## Key hashes

- Public request: `59e5cd46c6330ffec67892c594c9860087031a86fa142a5796cfb12ef43aaa8b`
- Private rubric: `923255536789c3ba65724659ad052ef9d5bdc8fcffdcf921dab3bf38fc51df24`
- Method pins: `64302eb432cc53c7258c62374dbb13e2c7fa1ec85d8ee2ced89f48f06443ee1d`
- Par answer: `a04178592975cd4fb660ff1a3f992797418a0948e2dbbc24397ad0222c0408fc`
- Near-miss answer: `3ea0df818b883c275a4a13792e8aec186d70987d2cbd3a5a9755b2fa03629fb6`
- Provenance: `8718e055e67b606041accc56797a7fd60d4244226aa0ea30c43bcd44dd0b688f`

**Release condition:** repair the one-criterion calibration, then obtain a fresh independent review
of the resulting exact bytes and snapshot.
