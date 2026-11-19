---
name: check-task
description: >-
  Check whether a finished Task meets its acceptance: go through each claim against the actual
  code and evidence, and return PASS, ISSUES, or BLOCKED per claim. Use after execute-task; when
  the Task requires independent acceptance (the usual case), someone other than the author runs it.
metadata:
  kind: procedure
  applies:
    - policy-testing
    - principle-claim-only-what-you-checked
---

# Check Task Acceptance

Check each acceptance claim of a finished Task against the actual behavior and the recorded
evidence. You judge; you do not fix. Leave the code, the Task, and its acceptance criteria
unchanged, and send defects back to the author.

Most Tasks require independent acceptance: then you work in a fresh context and you are not the
author, because an author tends to check what they meant to build rather than what they built. If
you were explicitly asked to self-check, do it, and say in your report that the check was not
independent.

## Steps

1. **Read what the Task promised.** Read the Task, the guarantees it relies on, the exact revision
   you are checking, any reproduction or design findings, and the evidence the author recorded.
   Include the Plan Verification targets it serves and the module's Requirements, Invariants, and
   test obligations. First, cold-read it: from its first sentence alone, state the goal; from its
   description, links and acceptance alone, state the first step and when it is done. Anything you
   cannot state, or a link that does not resolve, is an ISSUE in the Task's text (skill:to-task,
   step 3). A missing label is not.

2. **Check each claim against real behavior.** Go through the acceptance criteria one at a time.
   If a check already ran on this exact revision (including any uncommitted changes under review),
   with the same inputs and environment, reuse it; otherwise run it
   yourself. Use `check-runtime` for claims about running behavior. Judge tests by
   `policy-testing`: they must exercise public boundaries; a missing or private-only test is an
   ISSUE to report, not something you write. Write any temporary output to a scratch location you
   own.

3. **Check that the passing checks cover every claim.** A passing slice is not the whole outcome:
   any acceptance claim that still lacks a passing check gets ISSUES.

4. **For code changes, check lint and formatting.** Read the lint and format commands from the
   project's own instruction files (for example AGENTS.md, CLAUDE.md) and package files, and assess the
   author's final output: formatting must succeed and lint must report zero errors and zero warnings. Read
   the output, not just the exit status. Rerun only commands that do not change files; if a check
   would modify files, or something needs repair, return it to the author.

5. **Check cohesion with the rest of the system.** A Task can be correct inside its own boundary
   and still leave the system worse. For each type, concept or helper the Task adds or changes, ask:
   - **Seams:** where does this value cross into another module, and does its type cross with it?
     A narrow type the producer holds and the consumer receives as a wider one is an ISSUE.
   - **Duplicates:** does an equivalent type, helper or pattern already exist? A second copy is an
     ISSUE; reuse the existing one.
   - **Siblings:** if the Task fixes one member of a family, are the others fixed too? A sibling left
     behind (one field typed, its neighbours not) is an ISSUE.
   - **House patterns:** does it follow the patterns the codebase has settled on (its own tokens,
     exhaustive matching, branded ids, its idioms for its libraries)? A new local variant is an ISSUE.

   Run this at the requirements review as well as at the close, so a gap is caught before code is
   written against it.

## What to return

A verdict for each acceptance claim, then stop:

- **PASS:** a check ran on this revision and the claim holds.
- **ISSUES:** a check ran and found a defect, or the claim has no passing check yet.
- **BLOCKED:** a missing prerequisite or tool prevented the check. When you could check but
  coverage is missing, the verdict is ISSUES, not BLOCKED.

With each verdict, give the revision you checked, the conditions, the evidence, and any gates still
missing.
