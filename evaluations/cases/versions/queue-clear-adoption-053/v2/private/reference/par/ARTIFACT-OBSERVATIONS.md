# Author-side artifact CLI observations

These commands were run against this private reference root after formatting. They validate the
Task graph only; they are not candidate activity or product results.

- `workflow format --check`: selected artifacts are formatted.
- `workflow check`: repository is valid.
- `workflow show @epic.Clear --tree`: five leaf Tasks; T0 done, T1/T2/T3/T99 open; T3 blocked by
  T1. Plan traces are present on T1/T2/T3.
- `workflow list task --epic Clear --json`: T1/T2 are high priority, T3 medium; only T3 has a
  blocker, `@T1`.
- `workflow list task --epic Clear --ready`: T1, T2 and T99.
- `workflow show @task.Clear.T3 --why`: T3 is not ready because `@T1` is unresolved.
- `workflow next --epic Clear`: T1.

No downstream checkout, product files or product tests are present. Those checks remain future
work.
