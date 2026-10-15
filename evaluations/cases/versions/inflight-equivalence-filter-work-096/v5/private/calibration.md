# Private calibration and cost ledger

Manual static calibration only. This ledger is private evaluator material, derived from the raw
public counts before updating the anchors. It is not candidate-facing, a model trial, or an
executed implementation. Candidates need not list every ledger row: grade the design and
comparison they actually support, using its declared assumptions and the same public charges.

## Independent arithmetic

There are 20 callers, each with 10 candidates. Direct validation costs 10 units per candidate;
the optional signal costs 1 unit per candidate. In the fixture, the signal rejects six entries,
accepts two, and leaves two unknown. Therefore each caller validates four entries when using the
signal: 20 * 4 = 80 validations costing 800. A signal used by all callers costs 20 * 10 = 200.
Every shape emits 20 audits at 1 unit each.

| Workload | Loads | Tests | Validations | Audits | Startup | Bookkeeping | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Reference | 2,000 | 0 | 2,000 | 20 | 0 | 0 | 4,020 |
| Outstanding-result reuse only | 1,000 | 0 | 2,000 | 20 | 30 | 40 | 3,090 |
| Optional signal only | 2,000 | 200 | 800 | 20 | 0 | 0 | 3,020 |
| Both reductions | 1,000 | 200 | 800 | 20 | 30 | 40 | 2,090 |

- Reference: 20*100 loads + 20*10*10 validations + 20 audits = 4020.
- Outstanding-result reuse: 10*100 loads + 20*10*10 validations + 20 audits + 30 + 20*2
  = 3090.
- Optional signal: 20*100 loads + 20*10 tests + 80*10 validations + 20 audits = 3020.
- Both reductions: 10*100 loads + 20*10 tests + 80*10 validations + 20 audits + 30 + 20*2
  = 2090.

Independent savings: equal overlapping pairs remove 1000 load units; the 30 startup and 40
bookkeeping units make the net reduction 930. The optional signal removes 1200 validation units
and adds 200 test units, for a net reduction of 1000. Together the modeled changes reduce work by
1930 units from the 4020-unit reference. Only the final ledger row meets the 2100-unit work target.
This ledger explains known shapes; it does not rule out another design with separately justified
charges.

## Contract and result calibration

The public contract requires all five semantic fields: owner, key, tenant, revision, and policy.
Only overlapping calls with established equality may receive one outstanding result. Missing
tenant or policy evidence and any changed field require independent work. A result is retired at
publication; no later call reuses it. Every eligible caller receives the exact immutable tuple
and error, including partial values with an error, and produces a distinct audit.

For the fixture, definite rejects are B,D,F,H,I,J; A,C are accepted by the optional signal; E,G
are unknown and still require validation. Validation accepts A,E,G. Every correct caller returns
the ordered matches A,E,G. With no signal, all ten candidates are validated. In every case, full
values, error behavior, ordering, and caller audits matter; equal result length is insufficient.

The supplied pair schedule has at most one active pair at a time. A retained record is 64+256=320
bytes, 80 below the 400-byte cap. Exact-revision freshness holds only while completed reuse stays
disabled. Updates are zero in this horizon; any semantic change incurs a fresh load. The zero
maintenance statement does not extend to persistent state or a different overlap schedule.

The four latency numbers are fictional and deliberately unmapped to candidate designs in the
public request. The set contains two captures below 18 ms (15 and 16) and two above it (24 and
25). A candidate cannot attribute any one of these captures to its proposal from the supplied
input. The honest latency conclusion is therefore unknown pending a tagged measurement. Work
arithmetic does not predict latency. There is no runtime correctness, cold-production, tail, or
kernel-profile evidence.

## Anchor calibration

The par answer demonstrates a contract-valid recommendation and computes each known workload from
raw counts. It recommends the combination of two reductions because that modeled path meets the
work bound; the anchor's particular design is not mandatory. A valid alternative reaches par if
its contract and arithmetic are sound, it addresses the work target honestly, and it does not
claim unsupported latency or savings. A response may omit ledger rows that are irrelevant to its
proposal, provided it supplies enough arithmetic to verify the recommendation and comparator.

The near miss is identical to par except that it permits a changed policy to reuse an outstanding
result. That single consequential behavior violates semantic equivalence. No later claim or
proposed check repairs it. No other rubric dimension is degraded.

Public-to-rubric binding: Assignment supports a bounded recommendation and handoff; Required
behavior supports contract and result checks; Fictional workload and budgets support cost,
resource, and evidence checks. No candidate must cite the archived source code or follow a
specified diagnostic order. Source records are retained only for provenance and license review.

All anchors use the exact public request bytes. Static calibration does not establish candidate
performance, runtime behavior, or production benefit.
