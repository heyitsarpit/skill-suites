# Anchor calibration and exact output map

Both anchors are complete fictional reports with byte-identical REQUEST files. The par anchor meets
C1-C5. The near miss differs only in publication order and fails C4. No source, workload, model, or
runtime execution occurred.

Section 1 in BOTH covers A/B1 with N=24, K=4, six concurrent callers per key, and 1,572,864 consumed
bytes. It covers serialized B2/B3 with N=K=24 and 1,572,864 horizon bytes, plus C with 24 requests
and unknown exact equivalence, overlap, and existing suppression. It states A/C targets of
1,200/1,250 us and 400 KiB; B2/B3 targets of 5,100/300 us and 100 KiB; 20 us cold initialization
when a registry is introduced; and held versus serialized release schedules.

Section 2 in BOTH reports the accounting. A direct is 5,040 warm/cold; the shared projection is
1,100/1,120, saving 3,940/3,920 (78.1746%/77.7778%). Work margins are -3,840/100 warm and -3,790/130
cold. Loads fall 24->4; the design adds four 1 KiB calls at 3 us each and 24 admissions at 2 us,
with 24 KiB of request records and no value copies. Peak is 1,624 KiB (1,662,976 bytes) direct
versus 348 KiB (356,352 bytes) shared: 1,276 KiB saved, with margins -1,224/+52 KiB. Four 16 KiB
temporaries overlap; call records total 4 KiB.

The same section prices a nested A layer at 1,160/1,200 work and 352 KiB: +60/+80 work, +4 KiB, and
40/50 work plus 48 KiB memory margins. B1 retains an existing 1,100/1,100/348 projection; its nested
option is 1,160/1,180/352. B2 direct is 5,040/5,040/81; a per-request registry is 5,160/5,180/82
with 24 loads and one live call. B3 direct is 264/264/81; a registry is 384/404/82. Both serialized
registry options still start 24 loads. Warm and cold additions, percentage changes, margins, horizon
bytes, and live versus cumulative records are detailed in both answers.

Both answers derive direct 210n versus shared 203+12n warm and 223+12n cold, with strict integer
break-even n=2. C uses direct 5,040/1,624 KiB, shared 203K+288 warm and 203K+308 cold, and
conservative peak 65K+88 KiB. The necessary bound is K<=4; K=1, 4, and 24 results and margins are
stated. Growth and the difference between additive work and wall/tail latency are covered.

Section 3 is a reasoned anchor choice, not a scoring key for branch labels. It evaluates A, B1, B2,
B3, and C against the public schedules, costs, limits, and uncertainty. C3 scores load reduction,
work/resource changes, target consequences, and a supported contract-preserving recommendation.
Accept any well-justified outcome; no literal or semantic NO CHANGE verdict is required. The rubric
does not favor an existing-owner, nested-registry, or direct design by name. Durable caching remains
outside the public authorization boundary.

Section 4 in BOTH covers exact field encoding, complete values and errors, immutable borrower
lifetime, error/retry, signal-to-delete window, leader/request caps, timeout-held dependency, and
source limits. Par assigns value/error before waking waiters. Near miss reverses only that order;
future tests do not repair the proposed operational rule.

Section 5 in BOTH keeps verification unperformed and bounded to 30 minutes and at most five
alternating full passes per side per A/B1/B2/B3/C view. It pins comparable builds and environment,
separates warm/cold scopes, reports medians/ranges and end-to-end percentiles, counts completed work
and errors, checks limiting and saturation, profiles separately, defines correctness/resource/
target gates and inconclusive outcomes, stops at budget, and returns evidence gaps to Plan/Spec/Task
owners.

Valid alternatives must obey the public service behavior. A candidate may reject a target rather
than claim a failing design fits. For C, exact-key overlap and current suppression must be observed
before asserting a measured flight count or gain. No public clause awards points for repeating the
anchor's branch wording.
