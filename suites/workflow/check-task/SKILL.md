---
name: check-task
description: >-
  Check whether a finished Task meets its acceptance: go through each claim against the actual
  code and evidence, and return PASS, ISSUES, or BLOCKED per claim. Use after execute-task, and on
  a Task's committed requirements before its build (the requirements review); when the Task
  requires independent acceptance (the usual case), someone other than the author runs it.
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
   any acceptance claim that still lacks a passing check gets ISSUES. Claims that write the same
   state are checked together: a state written by two or more rules or inputs needs a transition
   table over their combinations, each row's expected outcome from the Spec, and one owner that
   decides its transitions. A missing table, or separate checks that each update the shared state
   (an implicit state machine), is an ISSUE even when every claim passes alone. Read the author's
   list of changed, relaxed or moved checks first; a relaxed check that hides a wrong outcome is an
   ISSUE. Each accepted finding names the missing coverage that let it through: the scenario, edge
   value, combination or rule that was absent, and its structural cause from
   skill:policy-convergence (several writers, an order spread across paths, trust without decoding,
   one rule implemented twice, a widened seam, or local). A structural cause means the fix round
   converges rather than patches.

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
   - **Multiple writers:** list every state the Task touches that more than one rule, input or code
     path writes. Each needs one owner; a state with several writers and no owner is an ISSUE.
   - **Task boundary:** findings that bounce between this Task and a sibling, two Tasks editing the
     same owner, or this Task's acceptance naming another Task's state, mean the boundary is drawn
     in the wrong place (skill:to-task, step 1). Report it as an ISSUE in the breakdown.

   Run this at the requirements review as well as at the close, so a gap is caught before code is
   written against it.

## At the requirements review

When the Task's requirements are committed as failing checks and no code is written yet, check the
requirements themselves, by the same verdicts:

- **Whole, not itemized.** The list opens with a state inventory (each state the Task changes, its
  states, every input that changes it in one step). Each state with two or more writers has a
  transition table and a named owner. A list that goes item by item, with no inventory, is an ISSUE.
- **Blind.** Derive the requirements yourself from the acceptance and the Specs, without reading the
  list, then compare. A requirement you found and the list lacks is an ISSUE.
- **Red for its reason.** Each failing check fails only for its stated reason: not because an API is
  missing, a stub returns a placeholder, or the check can never pass.
- **Simplest wrong build.** For each requirement, describe the simplest wrong implementation that
  would pass every check. If one exists, the checks are incomplete: an ISSUE.
- **Undecided rows.** A table row the Spec does not decide is an open question for the Spec, settled
  before the build; a row decided by guessing is an ISSUE.

## What to return

A verdict for each acceptance claim, then stop:

- **PASS:** a check ran on this revision and the claim holds.
- **ISSUES:** a check ran and found a defect, or the claim has no passing check yet.
- **BLOCKED:** a missing prerequisite or tool prevented the check. When you could check but
  coverage is missing, the verdict is ISSUES, not BLOCKED.

With each verdict, give the revision you checked, the conditions, the evidence, and any gates still
missing.
