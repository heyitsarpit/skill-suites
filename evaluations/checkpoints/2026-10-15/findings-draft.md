# Cross-lane findings — draft

Updated 2026-10-15 11:35 UTC. Based on the latest lane reports and `progress.md`
(11:24:35 UTC), current score-correction receipts, and the 085 v6 transcript audit.
This remains a draft for root review. The immutable scope is 124 selected cases;
no skills, original freezes, central registries, or Git history were edited here.

## Supported artifact-level gaps and counterexamples

Comparisons show concrete output gaps, not general skill effects:

- **Contracts 005:** tool-only omits sticky-error identity and fresh-ID validation
  after Reset; guided includes both. Neither implemented or ran the reader.
- **Verification 051:** baseline places the requested test at the wrong public root;
  guided uses the required path. Neither compiled nor ran Go tests.
- **Verification 238:** both identify the held-clear failure; baseline omits the
  repair handoff while guided includes it. No product edit was made.
- **Delivery 055:** baseline passes; guided fails C3 because its expected caller result
  does not say preview bytes equal Decode output. The packet supplies task boundaries,
  so this is qualified protocol-compliance evidence, not method discovery.
- **Verification 023:** baseline passes D1–D4; guided misses an independent pinned
  verifier digest and materialization commands (D3/D4). This is a single bounded
  artifact comparison, not a causal result.
- **Performance 075/076:** both static answers miss named rubric requirements: rates /
  ceilings from fictional records (075), and the source-versus-adaptation distinction
  (076). Neither pair ran product benchmarks.

**085 v6 is a valid negative experiment for one patch and workload.** Both arms and
independent checks find that replacing the indexed loop with `bytes.indexOf` regresses
the assigned short condition (frozen medians −24.02% and −23.67%; independent
sequential checks are also negative). Both meet all four criteria; fixture sensitivity
passed. No long/full-Task run was included. See `085-v6-transcript-audit.md` and
`085-v6-independent-judge.json`.

Other counterexamples guard against one-sided reading. 171's two outputs both miss
some consumer/open-question coverage, while its prompt supplies the interview order;
this is bounded protocol compliance. 055 and 023 favor baseline on their respective
criteria. No pooled pass-rate or causal claim follows.

## Evaluation and runner defects

Separate rubric defects from judge misreads; preserve original scores.

- **Rubric/public-entailment repairs:** 022's private-only issue-string ordering gate
  is removed in v6; both frozen outputs pass on a qualified rejudge. 038 v1's hidden
  post-B zero-count endpoint is removed in v2 rejudging; B's C2 moves below→par,
  while A remains below overall and its related C2 subclaim is disputed. 137's private
  “acceptance pending”
  restatement is removed in v6; both stored outputs pass. 172 and 230 also have
  rubric-only successors that remove unsupported gates and rejudge stored outputs;
  172's outputs pass all five, and 230's outputs pass under v3. 008 v4 corrects the
  handoff criterion: task-local self-check/acceptance echoes are not public duties;
  its stored pair has one remaining C3 failure. See lane rejudgment receipts.
- **Judge-side false positives under fair rubrics:** 041's judge misread B's Efull
  prediction despite its `(0, EOF)` answer; independent rejudge rates both 5/5. 179's
  judge required a “code unchanged”
  echo although the answer complied and activity showed no code mutation. 036's C4
  grader missed the rubric's unforgeable private-identity alternative to a bounded
  generation. 097's C5 grader added unlisted handoff preconditions, and C6 missed
  the assigned FSearch reference. Keep registered judgments immutable; use supplemental
  corrections only. The 053 boolean-validation concern was retracted: public source
  requires a boolean. For 248, corrected review is baseline PASS and
  guided below only C4.
- **Runner/lifecycle defects:** earlier attempts include criteria-count mismatches,
  placeholder or late verdict registration, and over-cap artifacts. Keep those attempts
  ineligible; do not backdate or edit their manifests. Runner v2
  (`d29b73a2…a4e`) has independent PASS (14 tests plus `py_compile`), supports explicit
  criterion counts, and compacts paired activity. It records lifecycle evidence; it is
  not a filesystem sandbox, and activity-reference detection remains heuristic.

## Prompt method supply and task boundaries

An all-124 public-direction audit found no current contradiction between a “do not run”
instruction and required work. Historical **021 v1** did contain such a conflict:
README limited work to syntax checks while the request required CLI/verifier execution.
V2 changes that text to authorize the requested checks. The later pair remains qualified:
A made out-of-scope `/tmp` writes, and B-only score corrections address factual judge
misses. This is not a current v2 direction defect or causal result.

Some packets specify the method they evaluate: planning 170–174 prescribe interview
order; 055 gives task boundaries; 087 gives analysis order; older 003/077/089/090 and
arena packets preselect architecture, diagnosis, branch choices, or routes. Such runs can test
following a protocol, but cannot show the skill discovered that protocol. Keep explicit
contracts, outcomes, workload observations, APIs, and authority limits; do not let the
prompt supply the decision recipe when method discovery is the target. Current hardness
reports distinguish corrected successors from protocol-only trials.

Most cases are bounded memos, fictional fixtures, or repository-artifact exercises.
Do not describe a proposed test, synthetic receipt, or plan as product behavior. 238
observed its supplied product failure but did not change the product. 085 is a narrow
actual benchmark, with the limits stated above.

## Process limits, current closeout, and version selection

Long Arena results have scope/cost limits even where functional checks pass. Arena 125's
outputs were A fail/B pass, but cross-arm summaries were exposed and final size was
474,763 B, over its 250,000 B cap. Arena 127 freezes incomplete at 252,727 B. Arena 128
code/vector checks pass, but outputs remain incomplete, scope findings remain, and the
final judged run is 507,756 B. Preserve them as diagnostics; functional checks do not
repair an ineligible comparison. Arena 126's replacement was a separate run, not a pair.
**Optimization 084** passed correctness/performance checks in both arms (roughly
+480–510%), but the final 410,779 B run exceeded its 250,000 B cap; preserve performance
observations, not a comparison claim.

`progress.md` currently reports 81 valid, 25 qualified, 15 diagnostic/ineligible, one
blocked, two active, and none unstarted. Active IDs are only **024** and **095**:
024's candidate pair is done but a corrected full-public rejudge is pending after the
original judge packet omitted a public fixture; 095 v3 has a static review PASS but its
exact freeze and candidate pair are still pending. **239** is blocked because the
required protected observer/broker is unavailable. 240/241 only tested prerequisite-
blocked branches; runtime behavior remains untested.

Registry staging passes identity/hash/check-packet integrity, but final selection remains
HOLD. Its version snapshot predates newer receipts. Additive inventory receipts (including
022 and 052) repair checker metadata; they do not replace the all-124 hardness disposition
or root release. Keep live registries and prior selections unchanged until release.

## Inference boundary

Report per-artifact outcomes with their scope and eligibility. Do not pool pass counts,
claim causal skill uplift, or treat process compliance as performance. One paired trial
cannot establish broad effectiveness; a valid negative remains a useful result.
