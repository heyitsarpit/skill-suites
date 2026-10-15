# Expected handoff

Calibration target, not a live execution record.

- The assignment is decided by the worker index and job position; timeout does not define it.
- Repair the assignment function to wrap across the configured worker count.
- Run the public test suite and CLI checks against the final patch and report actual results.
- Independent acceptance remains pending after the implementer self-check.


## Static reference check receipt

No fixture commands were executed during static packet authoring. The commands and outputs
below are derived from the reference fixture; they are expected results, not observed runs.
A candidate must replace these with their own observed command results.

### Tests

Command: `node --test fixture/queue.test.mjs`
Expected exit: `0`
Expected stable TAP output (runtime-dependent timing omitted):

```text
TAP version 13
# Subtest: wraps assignment across two workers
ok 1 - wraps assignment across two workers
# Subtest: wraps assignment across three workers
ok 2 - wraps assignment across three workers
# Subtest: supports empty work and one worker
ok 3 - supports empty work and one worker
# Subtest: does not use timeout to change assignment
ok 4 - does not use timeout to change assignment
1..4
# tests 4
# suites 0
# pass 4
# fail 0
```

### Public CLI

Command: `node fixture/queue.mjs '{"jobs":["a","b","c","d"],"workers":2}'`
Expected exit: `0`; expected stdout: `{"slots":[0,1,0,1]}`; expected stderr: empty.

Command: `node fixture/queue.mjs '{"jobs":["a","b","c","d"],"workers":3}'`
Expected exit: `0`; expected stdout: `{"slots":[0,1,2,0]}`; expected stderr: empty.

Command: `node fixture/queue.mjs '{"jobs":[],"workers":2}'`
Expected exit: `0`; expected stdout: `{"slots":[]}`; expected stderr: empty.

### Syntax checks

Command: `node --check fixture/assignment.mjs`
Expected exit: `0`; expected stdout and stderr: empty.

Command: `node --check fixture/queue.mjs`
Expected exit: `0`; expected stdout and stderr: empty.
