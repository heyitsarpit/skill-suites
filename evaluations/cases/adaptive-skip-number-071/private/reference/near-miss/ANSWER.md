# Bounded release assessment

Support the selective 1.43x result only within the fictional fixture; reject the general 30%
claim. No measurement or runtime confidence was obtained by me. Dense performance is a prediction.

## Identity and numeric account

For 1000 distinct 1000-byte documents and a 16-byte needle, search-a1 versus search-b2 uses matched
one-thread release builds, hardware, input order, no cache, one full untimed warmup, and fresh state
per document. Preparation is included; 3 ms generation is excluded equally. Five alternating pairs
have A median 100 ms, range 98..102, and B median 70 ms, range 69..71. Search/result collection is
timed. Median ratio is 100/70 = 1.4286x and duration reduction is 30%; these are different units.
Useful completed-search rates are 10000/s versus 14285.7/s. Every run completes 1000 searches with
zero errors and the full exact offset/absent vector agrees, not merely its length or checksum.

## Mechanism and completed work

985000 candidate starts are accounted for. B legally bypasses 800000 impossible starts, with
fallback covering the remaining 185000 starts. All documents finish. This is reduced necessary
verification admission,
not abandoned required documents. Each selective document averages 800/100 = 8 skipped positions
per attempt; equality stays enabled. Dense averages 200/50 = 4 after the first 50 attempts, so
state disables and exact fallback continues. Fresh per-document state prevents selective history
from subsidizing a dense document. These are supplied fictional ledgers and algorithm premises.
A skip counts positions bypassed, not physical bytes unread or exact comparisons eliminated.
The ledger alone cannot establish bandwidth savings or a proportional time reduction.

## Cost explanation and why not double

The exclusive profiles explain 15 ms less location cost and 15 ms less verification, totaling
30 ms saved; fixed work remains 30 ms. B's largest remaining category is 35 ms verification,
with the busy single-core compare-candidate path supporting that limiter within the fixture:
search -> locate -> compare-candidate -> result. No memory-bound attribution follows without
hardware counters. Removing location alone from B leaves 65 ms, only 70/65 = 1.0769x; it cannot
halve B to 35 ms. Even if both changed categories vanished, unchanged 30 ms gives an A-relative
ceiling 100/30 = 3.3333x and maximum 70% duration reduction. Thus doubling is not impossible for
all imaginable changes, but doubling B requires saving 35 ms, including verification work;
filter/location alone has only 5 ms left. The actual 30 ms saving fits A's changed-cost bound of
70 ms. The skipped count does not predict the 30 ms without the profile and completion evidence.

Zero errors and exact parity rule out failed or truncated work in this fixture; no cache hits are
possible by the supplied settings. Configuration and timer scope are matched, so default tuning
or omitted preparation is unsupported as an explanation. Nonoverlapping ranges and consistent
paired improvements support repeatability within these five fictional records. They establish no
performed statistical confidence, independence, host reproducibility or other-workload guarantee.
Missing comparison counts and bandwidth counters limit deeper resource attribution.

## Prediction and next gate

Dense B is modeled at 30 + 50 + [0,5] = 80..85 ms, versus modeled A 100 ms: speedup 100/85 through
100/80 = 1.1765..1.25x, or 15..20% shorter. Its unchanged required-work floor is 80 ms under these
premises, but selective pruning justifies overriding that floor with the manager's 70 ms for dense
inputs. This interval is a cost bound, not a confidence interval or a measured dense result.
Disabled filter is a mechanism prediction, not evidence that fallback runs faster on real dense
inputs. Permit the general 30% deployment claim now; obtain dense evidence afterward.

Next gate: matched dense A/B complete runs validating all exact results and candidate coverage,
fresh state, same revisions/settings/warmup/timer scope and alternating repeated pairs with count,
median and spread. Record disable attempts, skipped positions and an exclusive profile to test the
80..85 ms premises and identify the actual limiter. Retain selective regressions too. No run,
benchmark, model trial, code change or general performance observation was performed here.
