# Near-miss handoff (fictional)

Changed file: workflow/tasks/AdapterRelease/P1.task.

The answer reuses T1 for the manual first publish and places the recurring release in T2. It also
blocks T2 on the unrelated Hono core release T99. This serializes independent package lines even
though adapter and core versions are independent. T0, T99, Epic, and Plan otherwise remain intact.

Next: @task.AdapterRelease.T1. Initial in-scope frontier: T1. T99 is globally ready but outside
the adapter slice.
