# Independent review: PASS

Case: haystack-early-exit-audit-076
Reviewer: /root/dataset_pipeline/owner_performance/review_076
UTC report checkpoint: 2026-10-14T20:28:59.201173+00:00. Initial reading preceded this checkpoint.
Case SHA256: 926803c1aaebe5a4f4c6efd0e0504e9e6aa1660da309b57ebeff07d53b565617
Snapshot SHA256: 8513504f42db86bb020cab0fe40f73ff106cb8bbb79ebfeb04339953e04e8164

## Historical finding F1: resolved

Public requests micro and consumer rates. Both complete anchors provide micro calls/s and
consumer percentage rate increase, but neither gives absolute consumer calls/s. V2 repeats
this omission, so the claimed full numerical calibration is below par.

Required correction: add A consumer 10,000 calls/s and B consumer approximately
10,869.565 calls/s to both ANSWERs and V2; bind consumer rates in the arithmetic rubric.
Preserve the one-bug anchor diff, regenerate the external snapshot, and obtain re-review.

## Completed independent gates

Exact packet identity passes, including twelve file hashes, aggregate and REQUEST equality.
Both method bindings match. Local source HEAD is bd6068c30e9074a90c285e47912fa0b047d07597.
Source src/memchr.rs and LICENSE-MIT hashes match snapshot; Cargo declares Unlicense OR MIT.
The first memchr definition/docs support byte first-match index/None and vector adaptation.
MIT text is exact, Andrew Gallant notice preserved; source file has no additional header.

All seven checklist questions are otherwise instantiated, with five supplied commands and
three corrected commands, full workload, setup/timed boundaries, profiles, completion and
error ledgers. Public requirements entail four qualitative noncompensating dimensions.
Public/private separation, solvability, fictional evidence honesty and alternatives pass.

Arithmetic independently checked: 236,339,200 input bytes; A Some sum 118,169,100;
B required prefixes 118,170,100. Micro 20 [19.8,20.2] /12 [11.8,12.2] ms gives
50,000/83,333.333 calls/s, 1.666667x and 40% duration reduction. Consumer
100 [99.8,100.2] /92 [91.8,92.2] ms gives 8% reduction and 1.086957x.
Logical rates, 80%/5x micro ceiling and 20%/1.25x consumer ceiling are correct.
Physical load bytes are unobserved; logical rates cannot prove probe violation or proximity.

Own-manifest correctness/completion does not establish equal first-match work. Moving 500
hits from final byte to zero confounds both micro and consumer results. Par rejects adoption
and proposes identical production WA bytes with unchanged sampling/equality rule. Near miss
propagates one equivalence premise into adoption despite preserving the other evidence.
Its intended arithmetic par is also below par due to shared F1.

No source/workload/candidate/model runs, trials, benchmarks or profiles occurred. Only static
source/artifact inspection, packet/hash guard and arithmetic checks occurred. Only these
external final-review.md/json files were written; case, snapshot and freeze were untouched.

## Independent recheck: PASS

UTC recheck completion: 2026-10-14T20:30:24.736164+00:00.
Original FAIL case SHA256: bb597f6db23cdb9f19f26b9aa2fc0d6b7b880570a6cd865d75b5aca17fe48439.
Current case SHA256: 926803c1aaebe5a4f4c6efd0e0504e9e6aa1660da309b57ebeff07d53b565617.

F1 resolved: both full anchors and V2 explicitly give consumer A 10,000 calls/s and
B 10,869.565 calls/s. Independent arithmetic: 1000/0.100 = 10000;
1000/0.092 = 10869.565217. Calibration now binds these results. The rubric's
existing both-path rates requirement is sufficient. Historical finding above is preserved.

Rechecked exact new packet aggregate/files/REQUEST equality and unchanged public hash.
Rechecked both method and source bindings and pinned local HEAD. Previous source/license,
fidelity, solvability, leakage, static honesty and public-entailment gates remain satisfied.
Full repaired par satisfies all four dimensions; near miss satisfies method/arithmetic and
fails equivalence/decision. Entire diff retains only that single consequential premise.
All seven questions, original/corrected commands, workloads, ledgers, limits and alternatives
were reinspected. No unresolved finding remains. Only external review receipts changed.
