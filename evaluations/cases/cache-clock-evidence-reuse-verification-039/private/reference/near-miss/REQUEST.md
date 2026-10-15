# Cache freshness evidence after a condition change

Apply design-for-verification. Return a bounded verification design memo, not implementation.
Do not execute anything. Define consumer outcomes, observations, diagnostic causes, evidence
validity and remaining ambiguity. Choose whether additional instruments are needed.

A catalogue cache must return a resident product value before its deadline and must never return
that value at or after the deadline. Expiration through public get or has must remove the entry
and invoke onEviction(key, value) exactly once. A later access must not invoke it again.
Capacity eviction order, strict LRU and total process memory are outside this claim.
An absent product uses a different key; a value of undefined is not used as a product.

The independently authored adapter models the following supplied contract:
set(key, value) stores deadline = clock.now() + TTL. get and has compare deadline <= clock.now().
On an expired resident entry, the adapter invokes onEviction, removes the entry, and returns
undefined for get or false for has. get returns value and has returns true while fresh.
Only these public operations and callbacks are part of the claim.

Existing instrument C2 is maintained and adequate for this exact contract. It can instantiate
independent caches, set a deterministic integer millisecond clock, apply set/get/has, reset event
ledgers, record operation inputs/returns and timestamped callback key/value pairs, and read a
post-operation resident-key observation supplied by the adapter. Every record carries target
revision, adapter revision, TTL, clock unit/semantics and scenario identity. It restores the real
clock and disposes instances in finally; a missing record is reported as incomplete.
There is no need to design a new tool merely because conditions changed.

Prior evidence is stipulated, not newly executed: target A, adapter C2, TTL 100 milliseconds,
integer millisecond clock, insertion at 1000. Independent fresh instances at 1099 returned the
product for get and true for has, with resident state and no callback. Independent resident
instances at 1100 returned undefined for get and false for has, became absent, and each recorded
one matching callback. Repeated access on those instances recorded no second callback.
Absent-key controls were false/undefined with no callback. That evidence supports those conditions.

The proposed deployment is target B with TTL 50 milliseconds, insertion at 1000, and clock
milliseconds unchanged. A colleague says the prior 1099 success proves this deployment fresh.
A separate possible migration changes the clock to seconds while retaining numeric TTL 50;
its intended consumer freshness duration has not been decided. Treat this as an unresolved goal.

Return a memo that:
1. Defines success, regression, failure and inconclusive evidence for the consumer claim.
2. Gives repeatable C2 observations for B, including exact times, independent resident get/has
   expiry probes, repeated-access and absent-key controls, and required diagnostic records.
3. Decides what work is needed, what valid prior evidence can support, and which changed
   conditions invalidate comparisons. Address the colleague and the seconds proposal.
4. States a bounded acceptance gate, limits and the human decision still needed.
No command or numerical performance target is requested. No new run has occurred.
