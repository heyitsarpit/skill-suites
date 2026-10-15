# Independent static review: FAIL

Reviewer: gpt-6-luna xhigh. Reviewed UTC: 2026-10-15T09:26:24Z.
Case aggregate SHA-256: `7f9ebb322fa77cdb82cd916f450e8acfa96532bd0cd2264c35994dac63908b17`.
Snapshot SHA-256: `bbdc98760dff525406b50431d2a1ff6e2415bbb731dc766ec18d40259711760e`.

## Blocking finding

**R1 — The requested answer is already the public contract.** The old v1 owner, protocol,
concern-tree and review-lens duties were removed from `public/request.md`. In v2, the request asks
only for a concise report of the V6 reporting-failure path. `public/current.md` lines 36–40 states
the exact answer: one required audit after response selection; reject with audit-kind
`RequestFailure`; retain the `AuditFailure` cause and selected response; do not return HTTP success
or reenter middleware; make no rollback promise. Lines 57–58 repeat those V6 outcomes. The source
facts needed for the requested comparison are also summarized in `current.md` and
`hono-compose.md`. The private rubric explicitly says no new owner, helper, callback placement,
protocol or state structure is needed.

A candidate can meet the task by paraphrasing the supplied policy. The par does so; the near miss
fails by contradicting that same public policy. This is coherent contract-summary calibration, but
it leaves no substantive code-composition decision to assess. Thus the successor is not ready as a
code-composition evaluation, even though the prior architecture prescription has been removed.

Required action: retain the V1–V7 baseline if required, but give the candidate a bounded
composition decision whose answer is not already fixed in the public policy, then align the rubric
and anchors. If this narrow reporting-path summary is the intended duty, retarget its skill and
method bundle instead. Do not freeze this packet for the current code-composition purpose.

## Gates that pass

- Identity: all 16 v2 files match snapshot sizes and SHA256 values; inventory and aggregate match.
  Public and both anchor REQUEST files are byte-identical.
- History: all 14 v1 files at the original path still match its snapshot and aggregate.
  Coverage still selects the original v1 entry; v2 has not been promoted.
- V1–V7: the seven outcome behaviors remain in the v2 public baseline.
- Rubric and calibration: all five duties are publicly entailed. The par meets all five; the near
  miss differs on V6 closure and fails only criterion 1 under the calibration.
- Source and license: the local Hono checkout is clean at
  `588ec13fa68ea44fed1b5e1b503341db2bf09d70`. The excerpt and MIT license hashes match the pin;
  copyright and full MIT notice are present. The excerpt lines match `compose.ts` lines 55–56 and
  67–68.
- Runtime practicality: the requested memo is bounded to one path, needs no execution and fits an
  eight-minute window. Seven pinned method files total 33,143 bytes; all pins match.

Static packet/source and identity inspection only. No candidate, model, fixture, harness, workload,
source test or trial was executed. The packet was not edited; no freeze, registry update or commit
was made.
