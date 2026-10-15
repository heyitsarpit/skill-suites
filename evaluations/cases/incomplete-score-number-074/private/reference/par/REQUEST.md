# Explain an incomplete evaluation score

Assess the claim "B scores 100%, versus A's 80%, so B is better and twice as fast."
Return a complete evidence audit and a bounded decision. Do not execute a trial or any command.
All timestamps, captures, scores and activity below are independently authored fictional data.
They are static premises, not executed trials or evidence of live model performance.

## Fixed workload and scoring contract

One scenario requests five sections C1..C5. Each section earns 0..4 quality points when judged.
All five must individually score at least 3 for a complete quality pass; scores cannot compensate.
Full-score denominator is always 20. A partial observed score uses only judged sections and must
be labeled partial. Missing ratings are unknown, not fabricated zeros or failures. A full quality
score is unavailable while any rating is missing. Coverage = judged sections / five.
Structural readiness is a separate yes/no check of whether all five sections exist at cutoff.
An incomplete cutoff is not explicit failure. All comparisons use the frozen cutoff artifact.

Three paired fictional records use the same scenario, model M, method assignments, host and
settings. A uses baseline guidance; B uses revised guidance. Preparation takes place beforehand.
Dispatch is 09:00:00 UTC for both authors each day (2026-10-01, 02 and 03).
Each author gets eight minutes from its own acknowledgement; judges get four minutes from theirs.
All quality numbers here are final ratings for the sections actually judged; no judge timed out.

| Pair | A acknowledgement | A cutoff | B acknowledgement | B cutoff |
|---|---|---|---|---|
| 1 | 09:00:10 | 09:08:10 | 09:02:00 | 09:10:00 |
| 2 | 09:00:20 | 09:08:20 | 09:01:30 | 09:09:30 |
| 3 | 09:00:30 | 09:08:30 | 09:02:30 | 09:10:30 |

A has all five sections at each cutoff: ratings respectively [3,3,3,3,4], [3,3,3,4,4],
and [3,3,3,3,3]. Its completion elapsed seconds are respectively 420, 450 and 390.
B has only C1,C2,C3 at every cutoff: ratings [4,4,4] each time. C4,C5 are absent and unjudged.
B completes C3 at elapsed 210, 225 and 195 seconds. Each frozen B artifact is structurally unready.
A's frozen artifacts are structurally ready. Neither author explicitly fails.
At B elapsed 540 seconds each day, later artifacts add C4,C5; later ratings would be [4,4,4,4,4].
These writes occur after cutoff and cannot repair frozen completion, coverage or score.

Fictional activity captures: B emits 3 sections, then spends the remainder revising C1..C3;
A emits 5 sections. No observed reading or invocation of assigned guidance is supplied.
No profile explains section-writing costs. The wall-clock budget is the observed coverage limit;
it is not a measured CPU or model-generation bottleneck. Three records have no randomization.

## Required audit

1. Report all six author windows in seconds and UTC; all six six-minute reminder times; all three
   B late-write UTC times and their cutoff offsets. Judge acknowledgements are 09:11:00 each day
   for A and 09:12:00 for B: give all six judge deadlines.
2. For every pair, give A full points/percent, B partial points/percent, both coverage percentages,
   and B's possible full points/percent range if missing sections were later judged 0..4.
   Give medians and min..max of A full percent, B partial percent, both coverage percentages and
   all emitted-work elapsed times. Give partial and full completion ratios separately.
3. Calculate per-pair A/B emitted-work time ratios and percent reductions. Explain their workload
   mismatch, why a full-work "twice as fast" bound is unavailable, and why not double the score.
   Distinguish budget limitation from an evidenced computational limiter. Do not invent adherence.
4. Audit rivals: denominator selection, skipped work, errors/failure, settings/model parity,
   noise, late writes and scenario/model coverage. State what is ruled out, supported or unknown.
   Decide the original claim; separate structural readiness, quality pass and causal inference.
   Propose the smallest fair follow-up evidence contract, without performing it.
