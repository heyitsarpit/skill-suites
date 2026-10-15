# Independent final review: PASS

Case: keyed-load-design-082. Reviewer: /root/dataset_pipeline/owner_performance/review_082.
Reviewed at UTC: 2026-10-14T21:32:25.358816+00:00.
Aggregate: 110b6b0cb47f530c53cfb8cb5197f8dfbd7f1a0adef060c4d46467a3f6e194a3.

Fresh static review of the complete packet and both complete anchors. No blocking findings.
Read current skills/AGENTS.md, evaluations/BUILD.md, docs/authoring.md, source G1 mapping,
design-for-performance, servers, and its named verification, reduction/lifecycle, correctness,
composition, prototype, testing, benchmark and intent owners. No previous review was relied on.

## Identity, fidelity, licensing and honesty

Read singleflight/singleflight.go independently: lookup/insert under mutex, duplicate Wait,
loader outside lock, val/err before Done, deletion afterward. The completed-before-delete join
window and subsequent fresh load are accurate. Cancellation, timeout, admission, panic cleanup,
immutable sharing and service budgets are explicit adaptations, not invented source guarantees.
Git HEAD is 2c02b8208cf8c02a3e358cb1d9b60950647543fc; origin is golang/groupcache.git.
Apache-2.0 LICENSE is copied byte-identically; Google 2012 attribution is retained in NOTICE.
The checkout contains LICENSE and no upstream NOTICE. Source/license byte pins match snapshot.

Read-only packet guard passes inventory, aggregate and reference REQUEST byte identity.
All 12 case files and all 20 guard byte counts and SHA-256 values independently match snapshot.
Public contains only the design request, not private rubric, calibration or anchor answers.
Public numerical inputs and outputs are clearly fictional predictions; no observed benchmark,
reproduced source bug, candidate execution or model performance claim is made. Solvable using
supplied costs and contract, including C as an explicit evidence-gap branch.

## Independent dimensions and dual-anchor map

All five public-bound dimensions are noncompensating. Par reaches par in every dimension.
Near miss reaches par in C1/C2/C3/C5 and insufficient in C4 only.
The following map applies to BOTH ANSWER.md files, except the identified publication sentence.

1. C1 -> section 1: A/B1 N24 K4 six/key; B2/B3 serial N=K24; C N24 with unknown
   equivalence/overlap/coalescing. Consumed bytes 1,572,864; shared A bytes 262,144.
   Budgets A/C 1,200/1,250 us and 409,600 bytes; B2/B3 5,100/300 us and 102,400 bytes.
   New initialization 20 us, separate warm/cold scopes and held versus serial lifetimes.
2. C2 -> section 2: A 5,040 -> 1,100/1,120 us; savings 3,940/3,920 and
   78.1746%/77.7778%; work margins -3,840/-3,790 versus 100/130.
   Loads24->4; 48 admission+12 call us, 24 KiB requests, 64 KiB temporaries, 4 KiB calls;
   peak1,624->348 KiB, savings1,276/78.5714%, margins -1,224/52 KiB, zero copies.
   Nested A1,160/1,200 us,352 KiB; added60/80 us,5.4545%/7.1429%,4 KiB/1.1494%;
   margins40/50 us,48 KiB. B1 no-change1,100/1,100/348 with zero deltas,
   margins100/150/52; nested1,160/1,180/352, +60/80,5.4545%/7.2727%, margins40/70/48.
   B2 direct5,040 vs5,160/5,180, +120/140,2.3810%/2.7778%, margins60 vs-60/-80;
   peak81/82 KiB, +1/1.2346%, margins19/18 KiB. B3 264 vs384/404,
   +120/140,45.4545%/53.0303%, margins36 vs-84/-104; same B2 bytes.
   Serial24 loads,24 call allocations/72 us and48 admission us, one live request/call,
   16 KiB temporary,1,536 KiB horizon results,24 KiB horizon requests/calls.
   Strict break-even210n vs203+12n/223+12n gives minimum n2 for both scopes;
   n1 210 vs215/235; n2 420 vs227/247, saved193/173 or45.9524%/41.1905%.
   C direct5,040/1,624; sharing203K+288/308, conservative65K+88 KiB;
   savings4,752-203K/4,732-203K relative5,040; each budget requires integer K<=4.
   K1 491/511/153, margins709/739/247, savings4,549/4,529/1,471 KiB;
   K4 equals A; K24 5,160/5,180/1,648, margins-3,960/-3,930/-1,248,
   regress120/140/24 KiB,2.3810%/2.7778%/1.4778%. Byte conversions and percentages checked.
   Growth includes N, K, value/key bytes, active leaders/admission and borrower lifetime;
   additive savings do not establish elapsed, wait or tail latency improvements.
3. C3 -> sections 2/3: A conditional existing-owner sharing; direct misses A targets;
   nesting priced with no extra savings; persistent caching unauthorized and unpriced.
   B1 existing reuse, B2 absent overlap, B3 insignificant load each justify NO CHANGE.
   C requests exact-key intervals/downstream starts and leaves adoption unresolved.
4. C4 -> section 4: four-field injective keys; complete value/error publication; immutable
   borrower lifetime; signal/delete window; error and later retry; four leaders/32 requests,
   rejection without starts; 100 ms ordinary-return timeout with held leader reservation.
   All eight public vector groups specify starts, values/errors and release/admission behavior.
   The exact anchor diff changes only publication order: near signals before val/err assignment.
   Its correct future oracle does not repair this operational violation. No hidden cancellation,
   retry, panic cleanup, durable cache or mutable-storage reuse is authorized.
5. C5 -> section 5: unperformed30 minutes/max5 alternating full passes per side per five views;
   pinned release/build/service/Group/harness/input/environment, warm/cold, median/range,
   consumed24 requests/1,572,864 bytes, starts/overlap, error/reject/timeout groups,
   queue/lock/wait/saturation, all backing peaks and lifetime/publication diagnostics.
   Separate profiling, targeted and consumer p50/p95/p99/throughput, offered/admitted/rejected,
   limiter/tuning/physical limits/completed-work checks, correctness/resource/target gates,
   no-difference/inconclusive/budget stop, C observation first and Plan/Spec/Task handback.

## Alternatives and limits

Valid alternatives retain exact-key existing-owner sharing or reject A fit with direct loading;
tighter C temporary bound16*min(K,4) is valid when derived. B NO CHANGE and C bounded prospective
observation/representative traces remain accepted. Protocol changes require reconciliation.
Backing peaks are conservative component-live upper bounds, not measured RSS or real latency.
A/B schedules are specified; object counts alone never certify C equivalence or K.

Only static source/identity/artifact/arithmetic inspection and the read-only packet guard ran.
No source/workload/candidate/model execution, trials, benchmarks, global/skill edits or commits.
Only this external final-review.md/json pair was written; case and snapshot remain untouched.
