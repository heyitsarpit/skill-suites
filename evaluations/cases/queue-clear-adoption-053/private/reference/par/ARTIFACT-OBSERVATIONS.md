# Static artifact observations

These are author-side CLI observations on fictional reference artifacts.
They establish grammar and graph capability, not observed candidate activity or product results.

Command from reference root: `workflow format --check`

```text
Selected workflow artifacts are formatted.
```

Command from reference root: `workflow check`

```text
Repository is valid.
```

Command from reference root: `workflow show @epic.Clear --tree`

```text
@epic.Clear [active] Queue clear delivery
Progress: 5 leaf tasks; 4 unfinished, 1 finished, 0 tombstones; done=1, open=4
  @phase.Clear.P1 Queue clear delivery
    @task.Clear.T0 [done high] Establish existing numeric queue API
    @task.Clear.T1 [open high] Add opt-in waiting-job rejection
      Derived from: @plan.Clear.D1, @plan.Clear.D2
      Satisfies: @plan.Clear.O1
    @task.Clear.T2 [open high] Add legacy caller clear action
      Derived from: @plan.Clear.D3
      Satisfies: @plan.Clear.O2
    @task.Clear.T3 [open medium] Adopt rejection in batch caller
      Blocked by: @T1
      Derived from: @plan.Clear.D4, @plan.Clear.D2
      Satisfies: @plan.Clear.O3
    @task.Clear.T99 [open low] Correct office contact text
```

Command from reference root: `workflow list task --epic Clear --json`

```text
{"ok":true,"command":"list","root":"/Users/arpit/Developer/workflow/skills/evaluations/cases/queue-clear-adoption-053/private/reference/par","tasks":[{"id":"T0","epicId":"Clear","phaseId":"P1","filePath":"workflow/tasks/Clear/P1.task","title":"Establish existing numeric queue API","status":"done","priority":"high","labels":[],"description":"Supplied completed state: numeric construction and clearQueue already work.","parent":[],"blockedBy":[],"derivesFrom":[],"satisfies":[]},{"id":"T1","epicId":"Clear","phaseId":"P1","filePath":"workflow/tasks/Clear/P1.task","title":"Add opt-in waiting-job rejection","status":"open","priority":"high","labels":[],"description":"1. Change src/queue.js options construction; pair it with constructor tests.\nCheck numeric/default false behavior and reject invalid non-boolean rejectOnClear values.\n2. Add reject-on-clear delivery with held active A and queued B/C in test/queue.test.js.\nAssert B/C reject with the same AbortError; A retains its original result and reservation.\nAssert B/C never invoke; numeric/default false clearing drops B/C without settling them.\n3. Run npm run test:queue in the future product checkout with Node/npm/dependencies.\nExpect all constructor, active-result and waiting-job assertions to pass.\nSelf-check only src/queue.js and test/queue.test.js changed; record revision and results\nin evidence/clear/T1.md. Product tools are absent here; these checks are future work.","parent":[],"blockedBy":[],"derivesFrom":["@plan.Clear.D1","@plan.Clear.D2"],"satisfies":["@plan.Clear.O1"]},{"id":"T2","epicId":"Clear","phaseId":"P1","filePath":"workflow/tasks/Clear/P1.task","title":"Add legacy caller clear action","status":"open","priority":"high","labels":[],"description":"Use existing API; T0 is complete. T1 adds an option this caller does not use.\n1. Add the clear action in src/legacy.js; pair it with test/legacy.test.js.\nHold active A, queue B, invoke the action and assert B never invokes or settles.\nConfirm A retains its result. Keep the numeric constructor.\n2. Run npm run test:legacy in the future checkout with Node/npm/dependencies.\nExpect default-mode ledger assertions to pass. Self-check only the two owned paths.\nRecord revision, command and ledger in evidence/clear/T2.md; tools are absent here.","parent":[],"blockedBy":[],"derivesFrom":["@plan.Clear.D3"],"satisfies":["@plan.Clear.O2"]},{"id":"T3","epicId":"Clear","phaseId":"P1","filePath":"workflow/tasks/Clear/P1.task","title":"Adopt rejection in batch caller","status":"open","priority":"medium","labels":[],"description":"T1 is required: the options constructor and rejection behavior do not yet exist.\n1. Change src/batch.js to opt in; pair it with test/batch.test.js.\nHold A, queue B/C, clear, and assert one canceled report per waiting rejection.\nCheck no B/C invocation, no unhandled rejection, and unchanged active A result.\n2. Run npm run test:batch in the future checkout with Node/npm/dependencies.\nExpect the real queue-to-caller report path to pass after T1, without a mocked queue.\nSelf-check only the two owned paths. Record revision, command and report ledger\nin evidence/clear/T3.md. Tools are absent here; implementation checks are future work.","parent":[],"blockedBy":["@T1"],"derivesFrom":["@plan.Clear.D4","@plan.Clear.D2"],"satisfies":["@plan.Clear.O3"]},{"id":"T99","epicId":"Clear","phaseId":"P1","filePath":"workflow/tasks/Clear/P1.task","title":"Correct office contact text","status":"open","priority":"low","labels":[],"description":"Unrelated work owned by the office administrator.","parent":[],"blockedBy":[],"derivesFrom":[],"satisfies":[]}]}
```

Command from reference root: `workflow list task --epic Clear --ready`

```text
@task.Clear.T1 [open high] Add opt-in waiting-job rejection
@task.Clear.T2 [open high] Add legacy caller clear action
@task.Clear.T99 [open low] Correct office contact text
```

Command from reference root: `workflow show @task.Clear.T3 --why`

```text
@task.Clear.T3 [open medium] Adopt rejection in batch caller
  Blocked by: @T1
  Derived from: @plan.Clear.D4, @plan.Clear.D2
  Satisfies: @plan.Clear.O3
  Ready: no
  Reasons: unresolved-blocker
  Unresolved blockers: @T1
```

Command from reference root: `workflow next --epic Clear`

```text
@task.Clear.T1 [open high] Add opt-in waiting-job rejection
```

