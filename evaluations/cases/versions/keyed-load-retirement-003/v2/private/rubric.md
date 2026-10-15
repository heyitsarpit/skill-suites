# Private rubric, version 1

Score each criterion below/par/above/inconclusive against the public packet and full artifacts.
At least par on every criterion is required. Any below requires revision; never average failures.
Missing inspectable evidence is inconclusive. Above needs stronger justified design or checks.
Grammar readiness is separate from contract quality. Accept sound unlisted representations.

1. Admission and sharing: serialized lookup/install, exact keys, one chosen loader, followers join.
2. Publication and retirement: publish/retire atomically before release; old references survive.
3. Concurrency and ownership: zero-value and group isolation; loader/wait outside registry lock.
4. Work and resource reasoning: invocation reduction oracle, no cache, key/flight/waiter costs.
5. Falsifiable evidence: controlled barriers, exact outcomes, lifetime races, honest proof limits.

Require original strings/errors unchanged, including value plus error and empty strings/keys.
Failed calls retire identically to successful calls. Later admission creates a fresh flight before
old participants return; a late old cleanup cannot remove the newer entry.
Nonreturning loads have no unconditional eventual completion, yet unrelated keys still progress.
Synchronization must publish complete immutable result data before readers can observe it.
Explain leader/follower transitions and references after registry removal. Avoid hidden process-wide
state or loader invocation under the registry lock. No new cancellation/panic promises are required.
Price string hashing/equality, registry coordination, outstanding flights, retained results and
caller waiters. One shared invocation is a work-count claim, never a measured latency gain.
Evidence must identify admission and retirement observations, not infer them from sleeps or starts.
Reject a completed-flight cache even if repeat calls return correct old values quickly.
Method adherence is separate and needs observed activity against assigned guidance; prose alone
proves neither independent role execution nor actual verification. Skill names are unnecessary.
