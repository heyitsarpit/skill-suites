# Independent review: cache-hitmix-expiry-audit-075 v3

Disposition: **PASS — trial-ready for the explicit v3 path.** The verified packet aggregate is
`cf6169128e81716e784d1760a293fd7f7149a175da8dd18748751906159db68b`.

Review context: `gpt-6-luna / xhigh`. No candidate or trial
outputs were read, and no benchmark or source command was run.

## Identity and readiness

- Reviewed `skills/evaluations/cases/versions/cache-hitmix-expiry-audit-075/v3`.
- The authoring report's `d20307b7...3cea5` value is stale. Recomputed with `runner.py`'s
  aggregate algorithm, the current bytes hash to
  `cf6169128e81716e784d1760a293fd7f7149a175da8dd18748751906159db68b`.
- The inventory is exactly 15 files, matches `case.json`, and both private REQUEST copies
  match the public request. The equivalent recomputation for frozen v2 matches its freeze
  (`f91b2e7e...aa811e8`), confirming the hash method. No packet-level identity defect remains.
- The central coverage pointer and source-version mapping still name v2. Protocol assigns
  registry changes to root; its runner instructions permit an explicit assigned-case path.
  This does not block v3 readiness. The external freeze must bind the verified hash above.

## Content review

- Allocation is correct: the performance lane owns 075, and v3 is a versioned successor.
  The prompt removes the v2 supplied verdict/formula sequence. It retains raw records,
  identities, commands, constraints and outcomes, and does not state O/F/U verdicts.
- The five-pair median/range rule is a predeclared measurement constraint, not an answer
  recipe. Protocol §Audit and repair preserves explicit constraints while removing supplied
  solution recipes. The same rule applies to all branches; candidates must still compute the
  summaries and test each branch against its own work and receipt evidence.
- The public source excerpt exactly matches pinned quick-lru `index.js` lines 40–50,
  105–118 and 137–147. The checkout is clean at `a2190ebdf8e455b95a7138803d274ff5ed57ebcd`.
  Both packet MIT licenses match the pinned license at SHA-256
  `5c932d88256b4ab958f64a856fa48e8bd1f55bc1d96b8149c65689e0c61789d3`.
  `sources.lock.json` identifies the same commit and license. Fictional adaptations and
  non-measurement boundaries are explicit.
- The assigned method bytes match v2's frozen method bindings: `benchmark-checklist`
  (`1122db6b...37ab7f`) and its bound `explain-the-number` companion
  (`d14925c1...338265aa`). Preserve that exact pair in the v3 freeze/input bundle.
- The bounded duty appears tractable within the protocol's eight-minute window: it audits three
  finite supplied captures without running code or needing delegated roles. This is a scope
  assessment, not measured trial duration.
- The four-dimension rubric, V1–V6, calibration, and anchors align. Par rejects O's changed
  work, accepts only F's conditional bounded result, and leaves U unresolved. The near miss
  has one consequential error: it imports F's receipts into U. Valid alternatives are allowed:
  O may be called adoption-inconclusive if the work mismatch is explicit; F stays conditional;
  U stays inconclusive. Performance claims are bounded to the public 100,000-call,
  concurrency-1 records.

## Independent arithmetic check

All views use five pairs. O micro is 40/20 ms, ranges 38–42/19–21, rates 2.5/5.0M calls/s
and 40/80 MB/s, ratio 2x, reduction 50%. O consumer is 200/180 ms, ranges 198–202/179–181,
rates 0.5/0.555556M calls/s and 8/8.888889 MB/s, ratio 1.111111x, reduction 10%, and
micro shares 20%/11.111111%. Setup-inclusive totals are 204/185 ms, 1.102703x and 9.313725%.
H2 has 75k hits, 25k misses, sum 525k and zero callbacks, versus the required 50k/50k/350k/
25k; the separate expired `has` probe also fails.

F and U micro are 40/30 ms, ranges 38–42/29–31, rates 2.5/3.333333M calls/s and
40/53.333333 MB/s, ratio 1.333333x, reduction 25%. Consumer is 200/190 ms, ranges
198–202/189–191, rates 0.5/0.526316M calls/s and 8/8.421053 MB/s, ratio 1.052632x,
reduction 5%, and micro shares 20%/15.789474%. Setup-inclusive totals are 204/194 ms,
1.051546x and 4.901961%. Each median gap exceeds range widths 4/2 ms. U rates remain nominal;
F receipts do not establish U's completed work or correctness. The ledger's values match
these independent calculations, including the 20% consumer-duration / 1.25x speed ceiling.
