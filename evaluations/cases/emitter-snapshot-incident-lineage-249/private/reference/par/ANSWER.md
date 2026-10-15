# Question and anchor
Why does HarborEmitter.emit copy rosters, and what constrains reducing allocations?
Anchor: public/fixture/emitter.ts:3-10; INC-17, Task.E17, S1/S2; f3c0249 and b8a0249.
All dates, people and commits below refer to the supplied synthetic export.

# What we found
[Direct] The original recorded motive was preventing skipped existing subscribers when callbacks
remove listeners: Ada, b8a0249, 2026-02-12, history.md:04-08; INC-17:01-04, 2026-02-11.
The postmortem says B missed the close notice and the preview stayed open (INC-17:02-03).
[Direct] Latest f3c0249, Len, 2026-06-18, renamed event to topic and retained both copies
(history.md:01-03). It supplies no new original motive.
[Direct] A whole-emission roster was rejected so a newly attached wildcard observer can see the
current notice (Ada, INC-17:05-06); R18 accompanies b8a0249 (history.md:09).
[Direct] Len's current S1/S2 require stable selected deliveries and later wildcard selection
(Spec.md:01-03, 2026-06-20). These are commitments; contemporary incident evidence supplies motive.

# Inference and competing readings
[Inferred] Allocation cost appears to have been accepted without a measured target: Task.E17:03
records possible allocations and no agreed target, while b8a0249 retains copies. This does not
establish their measured cost or optimality.
[Speculative] Copies might also simplify debugging, but no supplied record states that motive.
The performance-motive reading has no benchmark support; the explicit INC-17 action supports a
correctness motive instead. Latest-style-as-origin conflicts with history.md:03-06.
There is no unresolved contradiction between S1/S2 and the incident action. Preserve the contrary
latest-origin hypothesis as rejected by the older diff, not as an equally supported explanation.

# Unknowns and source accounting
Consulted incident INC-17, Task.E17 and index in full: queries INC-17, roster, Plan, ADR,
benchmark, security, exception. No Plan/ADR rationale or benchmark file was supplied (index:02-03).
Consulted emitter.ts, history and Spec in full: queries spread, copy, f3c0249, b8a0249, R17,
R18, exception. No exception isolation policy was found (INC-17:07; Task.E17:04; Spec:03).
Earlier origin is unavailable before a1e0249 (history:10). Full Git/blame and executable regression
receipts are skipped: only an exported history and review examples exist (Task.E17:02).
Remote tracker and authors are skipped as out of scope (index:04); no remote search is claimed.
Unknown: allocation cost, exception handling rationale, and initial pre-a1e0249 design intent.

# Constraints for later planning
Preserve: stable selected topic deliveries and separate later wildcard selection; cite S1/S2 and
INC-17:04-06. R17/R18 are useful review examples, not demonstrated execution results.
Change: allocation strategy may be reconsidered subject to S1/S2; no particular replacement is
endorsed. Task.E17:03 supplies no measured target.
Avoid: one frozen roster at emission entry that excludes a wildcard added by a topic callback
(INC-17:05-06; history:09). Avoid attributing motive to f3c0249 (history:01-06).
Risk: reverting to mutable direct iteration can repeat skipped B (INC-17:01-04; history:06-08).
Exception policy remains unresolved (Spec:03); do not silently decide it during this change.

# Confidence
Recorded correctness motive and two-phase boundary are direct; allocation preference is inferred.
Earlier origin, exact costs and exception rationale remain unknown. No benchmarks were run.
