# Static verification vectors

S: Selected stages state removed and added work plus each invariant. Rejected alternatives have
public support; no speculative kernel acceleration or persistent cache is asserted.
E: Equal overlapping inputs share a pending load; every caller receives the exact tuple/error and
an audit. Vary owner, key, tenant, revision, and policy: independent loads. Near miss fails only the
changed-policy case.
N: No overlap and post-retirement calls each load independently. No completed result is reused.
U: Missing tenant or policy equality causes independent loads. Unknown filter results E,G validate.
P: Partial tuple plus error reaches both equivalent callers, with one audit each.
W: Totals 4020/3090/3020/2090; tests 0/0/200/200; validations 200/200/80/80; savings 1930; peak
retained payload 320 under the specified pair schedule. Keep work, memory, freshness, and latency
separate. Count shared savings once.
V: Every shape returns A,E,G in order for 20 callers; 20 audits; loader effects 20/10/20/10.
Filtered shapes test 200 entries and validate 80; direct shapes test zero and validate 200.
Captures are 24/25/15/16 ms and fictional.
H: One assembled-path attempt returns to the current caller with 2100/400/18 stop limits,
architecture guidance, and conditional changed-contract routing. No execution is claimed.
