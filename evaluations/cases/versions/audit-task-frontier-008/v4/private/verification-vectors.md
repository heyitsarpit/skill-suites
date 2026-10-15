# Static judgment vectors and valid alternatives

- Fixed saved emission: two ordinary and two audit listeners yield ordinary-first order.
  Both audits receive one identical saved record; discriminator narrowing rejects wrong payloads.
- Families: omitted heartbeat carries undefined; symbol flush preserves key identity and count.
  Wrong flush payload rejects; old key-specific subscribe/remove calls remain accepted.
- Integration: old createEvents/EventMap imports and new EventRecord/flush imports compile.
  One service covers all families with ordinary/audit traces. This requires assembled path evidence.
- Graph: T0 done cannot block readiness; reused T1 supplies absent recipes; T99 stays untouched.
  T2/T3 need T1 but do not logically need each other. Shared writes need coordination.
- Design frontier: with Q1 open, extension stays draft despite having no Task blocker.
  Changing only its status to open makes it executable under the CLI and violates R4.

These are future acceptance observations and static review vectors, not executed product tests.
Valid alternatives include merging saved/families into one complete baseline Task, splitting
optional/symbol paths into two complete slices, or retaining exports with each behavior and adding
an assembled check Task. Each must retain coverage, honest tool prerequisites and the draft gate.
A different Task ID for new work is valid; replacing supplied T1/T0/T99 is not.
No required edge is inferred solely from this anchor's preferred IDs.
