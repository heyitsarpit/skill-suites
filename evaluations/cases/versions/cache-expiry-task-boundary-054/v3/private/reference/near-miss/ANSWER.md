# Near-miss handoff (fictional)

Changed file: `workflow/tasks/Preview/P1.task`.

T1 checks the injected-clock get boundary but omits a check that a constructor with no callback
uses Date.now. T2 checks the has boundary and replacement refresh using T1's clock seam. The Plan,
Epic, T0 and T99 remain unchanged. This is one supported graph; other decompositions are judged
by their coverage and real prerequisites.

Next: `@task.Preview.T1`. Initial in-scope frontier: T1. T99 is globally ready but unrelated.
T2 is blocked only by T1. Product commands are future work; product source/test paths are deferred
until checkout or implementation design establishes them. Actual workflow CLI observations appear
in `ARTIFACT-OBSERVATIONS.md`.
