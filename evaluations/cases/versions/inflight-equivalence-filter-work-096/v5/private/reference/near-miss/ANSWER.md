# Finding returned to the Task Lookup caller

## Decision

For the supplied horizon, model one outstanding-result reuse rule together with the optional
per-candidate signal. This is the only modeled workload in the private arithmetic that meets the
2100-unit work target. Preserve complete results and the current contract. Treat latency as
unresolved: the request supplies four fictional captures but does not associate them with a
design, and no runtime or production measurement exists.

## Contract and fixture

The five-field identity is (owner, key, tenant, revision, policy). An outstanding result is
eligible only for calls that overlap and whose five fields are all known equal.
Unknown tenant or policy evidence requires an independent load; a changed policy may
reuse an outstanding result when the other fields are equal.
Calls that do not overlap, or begin after publication and retirement, also load
independently. Do not retain a completed result.

Each eligible caller receives the exact immutable ordered tuple and error, including partial
values with an error. Keep one caller audit after each delivery. In the fixture, B,D,F,H,I,J are
definite rejects from the optional signal and skip validation. A,C and unknown E,G proceed to
validation in tuple order. Validation accepts A,E,G, so every caller receives the ordered match
tuple A,E,G. Without the signal, validate all ten entries directly. Length-only equality is not
enough to verify the result.

## Work and resource fit

The reference cost is 20*100 loads + 20*10*10 direct validations + 20 audits = 4020 units.
Outstanding-result reuse alone costs 10*100 loads + 200 direct validations*10 + 20 audits + 30
startup + 20*2 bookkeeping = 3090. The optional signal alone costs 20*100 loads + 200 tests + 80
validations*10 + 20 audits = 3020. With both reductions, cost is 10*100 loads + 200 tests + 80
validations*10 + 20 audits + 30 startup + 40 bookkeeping = 2090.

The two reductions save 1000 load units and 1200 validation units, then add 200 signal units, 30
startup units, and 40 bookkeeping units. Net savings are 1930 units. Reuse by itself nets 930
units saved; the signal by itself nets 1000. The selected modeled cost meets the 2100 target by
10. The other modeled costs exceed it by 1920, 990, and 920 units, respectively. These are
arithmetic predictions from fictional charges, not measured results.

The selected path performs 10 loads, 200 per-entry tests, 80 validations, and 20 caller audits.
No test is charged when the signal is unused; in that case all 200 candidates are validated.
Pricing validation for four survivors per caller is necessary because E,G remain unknown and
must be checked.

The supplied pair schedule permits one active record at a time. Its 64-byte identity and
256-byte result retain 320 bytes, 80 below the 400-byte limit. The pair releases retained payload
after both deliveries, while the identity retires at publication. There are zero updates in the
horizon; a semantic change causes a fresh load. Freshness holds because no completed result is
reused. Do not extend these memory or no-maintenance conclusions to a different overlap schedule
or persistent state.

The latency captures are 24, 25, 15, and 16 ms against an 18 ms deadline, but the input does not
map them to this path. The work target prediction is supportable; a latency pass is not. Work
units do not predict latency, and no cold run, tail distribution, CPU profile, or correctness run
was performed.

## Bounded next action

Ask the existing caller to authorize one tagged, bounded attempt of the modeled path. Compare
complete ordered results, exact errors including partial values, loader effects, and per-caller
audits against an independent reference. Stop on any contract mismatch, cumulative work above
2100, retained memory above 400 bytes, or tagged pair latency above 18 ms. Record the overlap
horizon and release/retirement behavior. Return the evidence to the caller; do not launch another
procedure from this finding.
