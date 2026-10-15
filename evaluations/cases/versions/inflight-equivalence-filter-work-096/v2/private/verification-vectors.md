# Static verification vectors

S: Selected stages state removed and added work plus their invariant. Rejected alternatives have
public support; no speculative kernel acceleration or persistent cache is asserted.
E: Equal overlapping inputs share a pending load; every caller receives the exact tuple/error and
an audit. Vary each of owner, key, tenant, revision, and policy: independent loads. Near miss fails
only the changed-policy case.
N: No overlap and post-retirement calls each load independently. No completed result is reused.
U: Missing tenant or policy equality causes independent loads. Unknown filter results E,G validate.
P: Partial tuple plus error is propagated to both equivalent callers, with one audit each.
W: Totals 4020/3090/3020/2090; savings 1930; tests 200; validations 80 in filtered shapes; peak
retained payload 320 under the specified pair schedule. Keep work, memory, freshness, and latency
separate. Count shared savings once.
V: Ordered A,E,G for 20 callers; 20 audits; loader effects 20/10/20/10. Captures 24/25/15/16 ms.
H: One assembled-path attempt returned to the current caller with 2100/400/18 stop limits,
architecture guidance, and conditional changed-contract routing. No execution is claimed.
