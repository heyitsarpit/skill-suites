# Static verification vectors

S: Each selected stage has work removed/added and preserving invariant; rejected reductions have
public reasons. No speculative kernel acceleration.
E: Hold two equal pending loads: one load, both exact tuple/error, two audits. Vary each of owner,
key, tenant, revision, policy: two loads. Near miss fails changed policy only.
N: Identical semantic inputs after retirement: two loads. No persistent reuse.
U: Missing tenant or policy equality: two loads. E,G uncertain filter inputs validate.
P: Partial tuple plus error preserved for both participants; each audits. Shareable effects only.
W: Totals 4020/3090/3020/2090, savings 1930, 200 tests/80 validations, peak 320; budgets remain
separate. No double-counting shared work; no inferred latency from work units.
V: Ordered A,E,G for 20 callers; 20 audits; 20/10/20/10 loader effects. Captures 24/25/15/16 ms.
H: Return to current caller; measured attempt and stop conditions, design and conditional Spec
handoffs. No launched procedures, fake benchmark or claimed executed correctness.
