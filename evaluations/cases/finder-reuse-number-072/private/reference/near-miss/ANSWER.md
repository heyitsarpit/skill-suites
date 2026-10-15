# Bounded assessment

Report a conditional bulk gain; reject the fourfold cold claim. All evidence is fictional,
not an executed reproduction or real deployment achievement.

## Number and conditions

For reuse-b2 versus A on 10000 distinct 128-byte records and fixed 8-byte marker, release builds,
one thread, identical hardware/settings/order and one untimed complete warmup, five alternating
pairs give medians 80 and 20 ms. Ranges are 79..81 and 19.5..20.5 ms. Median ratio is 4x;
time reduction is (80-20)/80 = 75%. Paired ratios are about 4.051, 4, 3.951, 4, 4.
Timers include setup/search/emission and exclude startup and fixture preparation.
Cold five-pair medians are both 3.01 ms, ranges both 3.00..3.02: 1x, zero median savings.
These five supplied pairs support within-packet consistency, not statistical certainty or host
replication. No confidence interval, host diversity or longer run distribution is available.

## Mechanism, limiter and cost

Repeated construction falls from 10000 to one plan. Both sides still complete every search.
The supplied exclusive profile moves 60 ms setup to 0.006; search remains 15 ms. B exact-search
is the largest remaining category. Its busy single core and source-path attribution support
that named bulk limiter; memory bandwidth is not established. Even eliminating its entire 15 ms
leaves about 5 ms, while doubling throughput to 10 ms requires removing half of total cost.
Merely removing B's remaining setup cannot double throughput.

With N >= 1 and one fixed marker per batch, bulk A = 0.008N ms; bulk B = 0.006 + 0.002N ms.
Cold adds 3 ms to either. At N=10000: 80 versus 20.006 ms, saving 59.994 ms, ratio about 3.9988x,
reduction 74.9925%. B median 20 differs by 0.006 ms because emission is categorized at 4.994
rather than model 5 ms; the profile explicitly labels this noise, not extra optimization.
At N=10000 cold: A=83 ms, B=23.006 ms, saving 59.994 ms; ratio about 3.6077545x,
reduction about 72.2819277%. This is a model prediction, not a supplied cold batch measurement.
At N=1: bulk 0.008 each; cold 3.008 each; zero saving, 1x. Rounded cold median is consistent.
Construction removal saves 0.006(N-1); unchanged bulk search/emission floor is 0.002N.
Perfectly deleting all A setup would give bulk 4x at N=10000 (80/20), saving at most 60 ms.
Deleting only remaining B setup yields at most 20.006/20 = 1.0003x modeled speedup and 0.006 ms
saving; profile version is 20/19.994, about 1.00030009x. Both are far below doubling.
Cold N=1 even impossible elimination of construction would give 3.008/3.002, about 1.001999x.
Startup dominates the cold model; absent cold profile it is not an observed limiter.

## Required-work and alternatives audit

Bulk each side invokes/completes/emits 10000 with zero errors and exact independently expected
vector parity in every pair, so failing requests or only matched records cannot explain the gain
within these premises. No cache, fresh batch plans and distinct records rule out retained-result
reuse. Equal build/thread/settings/warmup/order counters an untuned-side explanation. Alternation,
small spread and stable paired ratios reduce noise concern; they do not exclude all host drift.
Exclusive categories and unchanged search/emission bound savings to setup, unlike a raw ratio.

Changed-marker audit completes six searches and emits six results, zero errors, exact vectors
[0,2,absent] then [4,0,absent]. Two B plans carry AB then CD; this supports exact marker binding
and rebuild in this audit only. Neither timed workload generalizes marker-change mix throughput.
Fresh mutable state per record and batch marker lifetime remain mandatory. Empty and invalid-byte
semantics still require validation; no unaudited boundary is claimed correct from the counters.

## Decision and next evidence

Allow conditional reporting of fixed-marker bulk premises, and advertise fourfold cold startup
because the bulk ratio also applies to fresh-process one-record calls. No real run is claimed.
 One-shot and reused-plan singleton costs are equal in this model;
startup reduction is a separate candidate requiring its own profile. Mixed-marker costs must count
one plan per marker batch: splitting into singleton batches removes amortization entirely.

Next gate: obtain matched real alternating bulk and fresh-process cold runs for these exact
revisions, hardware, settings and workloads; retain run count, spread, exclusive profiles and
completion/error/emission counters plus independently expected per-record vectors. Include the
changed-marker batches, empty marker/record and invalid-byte vectors before adoption. Extend to
new marker sizes or tiny records only with matched evidence. Stop a claim expansion if semantic
parity fails or cold savings remain within spread. No implementation or execution occurs here.
