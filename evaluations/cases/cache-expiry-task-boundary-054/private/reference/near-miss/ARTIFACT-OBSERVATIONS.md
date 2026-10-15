# Actual static artifact observations: near-miss

Recorded 2026-10-15T02:24:43Z using workflow v0.1.0.
No product command or workload ran.

After the reference repair, the near-miss root's eight recorded commands were rerun at
2026-10-15T02:35:17Z. All exited 0; the refreshed outputs are in the artifact-check receipt.

- `format --check`: PASS.
- `workflow check`: Repository is valid.
- `show @epic.Preview --tree`:

  ```text
  @epic.Preview [active] Preview expiry delivery
  Progress: 5 leaf tasks; 4 unfinished, 1 finished; done=1, open=4
    @phase.Preview.P1 Preview expiry
      @task.Preview.T0 [done high] Preserve current cache API
      @task.Preview.T1 [open high] Add deterministic clock to expiry
        Derived from: @plan.Preview.D1, @plan.Preview.D2
        Satisfies: @plan.Preview.O1
      @task.Preview.T2 [open medium] Check has at the expiry boundary
        Blocked by: @T1
        Satisfies: @plan.Preview.O2
      @task.Preview.T3 [open medium] Verify replacement refreshes expiry
        Blocked by: @T1
        Satisfies: @plan.Preview.O3
      @task.Preview.T99 [open low] Update unrelated preview copy
  ```
- Ready Tasks: T1 and unrelated T99.
- Next: `@task.Preview.T1`.
- T2 and T3 are blocked by T1; each `show --why` agrees.
- Full links and blocker details are in the receipt:

  `reviews/cache-expiry-task-boundary-054/artifact-checks.json`.
