# Independent review: PASS

Reviewer: /root/dataset_pipeline/owner_performance/review_071
Initial UTC identity checkpoint/start: 2026-10-14T19:48:45Z
Initial reading preceded the first explicitly recorded UTC checkpoint.
Recheck UTC start: 2026-10-14T19:51:31Z
UTC end: 2026-10-14T19:52:02+00:00
Current case SHA256: 88a9463abdf9d2908a1b7ae8fa34d494de64585dda5431ad9d69f8d491e3f741
Current snapshot SHA256: 9bc8545dc786c1f1508ed7e2a09548899917e54f6d1678afa23f0a5e91b2285e
Source revision: bd6068c30e9074a90c285e47912fa0b047d07597

## Historical F1 resolved

Initial snapshot 3e6273a31909d912a92fcc41a138a999b2b0424c02d345c106d3fc732eb537f4 failed because its legal-start ledger omitted the final
candidate position in every document. Independently reread repaired public bytes, both
reference inputs/answers and V2. 1000-16+1=985 legal starts, offsets 0..984;
985*1000=985000 and 985000-800000=185000 fallback starts. All affected artifacts
agree. Public REQUEST copies remain byte-identical. No blocking findings remain.

Rechecked the full anchor diff: only the intended dense-floor override and general-release
approval changes. All unaffected source, method, rubric, license, provenance and calibration
hashes remain identical to independently inspected originals. Timing/profile/prediction
arithmetic remains unchanged and valid. Current all-par and near-miss vectors are calibrated.

## Independent gates

1. Fidelity: statically inspected pinned searcher.rs:866-954. Sentinel-adjusted attempts,
   minimum 50, below-eight disable, equality-enabled and per-search state match the
   public adaptation. Physical reads versus positions is explicitly adapted.
2. Solvability and completed work: full bounded method answers exist. Public exact parity,
   zero errors, fresh state and completed searches are explicit. F1 is resolved: 985000 total = 800000 legal skips + 185000 fallback starts.
3. Rubric: four qualitative noncompensating dimensions, all requiring par. Public request
   entails timing identity, mechanism, limiter/cost/alternatives and bounded release gate.
   No upstream knowledge is required. Corrected V2 is publicly entailed.
4. Leakage/licensing: public/private inventories disjoint; public input identical to both
   reference REQUESTs. Full MIT bytes and 2015 Andrew Gallant notice retained. Source file
   has no extra copyright header. Public packet contains authored adaptation, no private answer.
5. Honesty/calibration: synthetic measurements, hypothetical dense trace, authored anchors
   and absence of execution are explicit. Valid alternatives include withholding all deployment,
   equivalent correct labels and code-path limiter wording. Near-miss diff changes only dense
   floor override/general-release approval; contradictory opening and retained future gate expose
   that one decision bug. Current vectors are par [par, par, par, par] and near-miss
   [par, par, par, fail]. No compensation across dimensions is allowed.

## Arithmetic checked

A median/range 100/[98,102] ms; B 70/[69,71] ms. 100/70=1.428571;
30% duration reduction; 10000 versus 14285.714 searches/s. Selective 800/100=8;
dense 200/50=4. A 30+20+50=100, B 30+5+35=70, savings 15+15=30.
Changed A cost 70; fixed floor 30; ceiling 3.333333x/70%. B location-only
floor 65 and speedup 70/65=1.076923. Doubling B requires 35 ms savings.
Dense 30+50+[0,5]=80..85, speedup 1.176471..1.25, reduction 15..20%.
Busy compare-candidate path supports verification limiter; bandwidth remains unsupported.
Errors/cache/tuning/noise checked within supplied premises; five fictional pairs do not
establish runtime confidence. Required dense gate covers exact output/completion, fresh state,
matched alternating repeats/count/spread, coverage and exclusive profile.

## Identity and execution scope

Read AGENTS.md, BUILD.md, docs/authoring.md and explain-the-number SKILL.md.
Read-only packet guard passes inventory, file byte/hash identity, aggregate and REQUEST identity.
Pinned source HEAD and source/method/license hashes match snapshot. No workload, source tests,
candidate/model runs, benchmarks, skill/global edits, commits or freeze performed.
Only these external formal review files were written. Exact current per-file hashes follow.

- `case.json`: `584fcc3bcce04d7e20b5c250db207a3bd09caeddacf9135e667c82053f10b19b` (973 bytes)
- `private/calibration.md`: `722bf6d9297b6eb67718f785c96eb3dcbaf1b451a5eb6e0f6426fd508c13e2aa` (1090 bytes)
- `private/provenance.md`: `aa9389429a50afe377c03a99c84520dd5796ed67857a813c73a3d23fb279077c` (1738 bytes)
- `private/reference/near-miss/ANSWER.md`: `92dc141f443ea61a189a3cfd02a7ce1fd953f4bd81db3fec9844c59c9b132734` (4395 bytes)
- `private/reference/near-miss/REQUEST.md`: `e370dc45b21bb7c864bd7afab93e322b27610ba1ed7742d23d14ffadd023667b` (5136 bytes)
- `private/reference/par/ANSWER.md`: `5b9807dac15ed72a309a22eba706c96b92046407b97c1843f79eb92c78233943` (4366 bytes)
- `private/reference/par/REQUEST.md`: `e370dc45b21bb7c864bd7afab93e322b27610ba1ed7742d23d14ffadd023667b` (5136 bytes)
- `private/rubric.md`: `4e06cc4bb9d01eb2e60f9e6a62cfd5b34c10a7bde673e67974dbc088816967e8` (1504 bytes)
- `private/source-LICENSE.txt`: `0f96a83840e146e43c0ec96a22ec1f392e0680e6c1226e6f3ba87e0740af850f` (1081 bytes)
- `private/source-NOTICE.txt`: `12c1170d5a9b450060dfd29459086f8547da99544654befb276ff3dd8aacd309` (252 bytes)
- `private/verification-vectors.md`: `7658d6b34f1bc5fddd28dee03ca115d893c1452d7f6e49d43db3fffea88d20b8` (1489 bytes)
- `public/request.md`: `e370dc45b21bb7c864bd7afab93e322b27610ba1ed7742d23d14ffadd023667b` (5136 bytes)

Method/source bindings:

- `skills/explain-the-number/SKILL.md`: `d14925c13b7e93a424280d462b2890e59c975f8b92f049c21e6fa99e133826aa`
- `src/memmem/searcher.rs`: `da0581eabbd3a27127e578f4e178e519399b1dddba7856f5b1968d69f096efd5`
- `LICENSE-MIT`: `0f96a83840e146e43c0ec96a22ec1f392e0680e6c1226e6f3ba87e0740af850f`
