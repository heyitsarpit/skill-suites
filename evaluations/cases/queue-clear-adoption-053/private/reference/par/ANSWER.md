# Fictional complete method handoff

This calibration transcript is fictional. It is not candidate activity evidence.
Changed: workflow/tasks/Clear/P1.task. All other supplied artifact bytes remain unchanged.
Next: @task.Clear.T1. In-scope frontier: @task.Clear.T1 and @task.Clear.T2.
T99 is unrelated but remains ready in full query results. T3 requires T1's new API.
T2 uses the completed numeric API. Each task owns disjoint implementation/test paths.
No product tests ran. Node/npm/dependencies and product files are unavailable here.

Fictional artifact session, from this reference root:
1. workflow format workflow/tasks/Clear/P1.task --write: completed.
2. workflow check: passed.
3. workflow show @epic.Clear --tree: P1 contains T0 done, T1/T2/T3 open and T99 open.
4. workflow list task --epic Clear --json: T3 blocked_by T1; T2 has no blockers.
5. workflow list task --epic Clear --ready: T1, T2, T99.
6. workflow show @task.Clear.T3 --why: blocked by T1.
7. workflow next --epic Clear: T1 (high priority; stable ID order breaks high-priority tie).
These are complete fictional outputs by meaning, not literal tool captures or runtime receipts.
