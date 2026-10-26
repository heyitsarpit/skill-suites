---
name: check-task
description: >-
  Independently check whether a Task's implementation meets its acceptance: go through each claim
  against the actual code and evidence, and return PASS, ISSUES, or BLOCKED per claim. Use after
  execute-task, never by the author.
metadata:
  kind: procedure
  applies:
    - policy-testing
    - principle-claim-only-what-you-checked
---

# Check Task Acceptance

You are the second pair of eyes on a finished Task. The author believes it is done; your job is to
find out whether it actually is, by checking each acceptance claim against what the code does.
You judge; you do not fix. Leave the code, the Task, and its acceptance criteria unchanged, and
send defects back to the author. When the check is meant to be independent, keep it that way.

## Steps

1. **Read what the Task promised.** Read the Task, the guarantees it relies on, the exact revision
   you are checking, any reproduction or design findings, and the evidence the author recorded.
   Include the Plan Verification targets it serves and the module's Requirements, Invariants, and
   test obligations.

2. **Check each claim against real behavior.** Go through the acceptance criteria one at a time.
   If a check already ran on this exact revision and still applies, reuse it; otherwise run it
   yourself. Use `check-runtime` for claims about running behavior, and make sure tests exercise
   public boundaries. Write any temporary output to a scratch location you own.

3. **Ask whether the passing checks cover everything.** A slice that works is not the whole
   outcome. Anything the Task promised that no passing check covers stays open in your report.

4. **Check lint and formatting.** Read the configured commands from `setup-workflow`'s tools record
   and assess the author's final output: formatting must succeed and lint must report zero errors
   and zero warnings. Read the output, not just the exit status. Rerun only commands that do not
   change files; if a check would modify files, or something needs repair, return it to the author.

## What to return

PASS, ISSUES, or BLOCKED for each acceptance claim, with the revision you checked, the conditions,
the evidence, and any gates still missing.
