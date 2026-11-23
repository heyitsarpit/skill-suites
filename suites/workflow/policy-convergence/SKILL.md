---
name: policy-convergence
description: >-
  Gather every finding, name its root-cause class, and redesign once, instead of patching finding
  by finding. Apply when one part of a design, implementation, or test suite keeps failing review,
  when a finding's cause is structural (several writers to one state, an order spread across paths,
  trust without decoding, a rule implemented twice, a widened seam), when a fix moves the failure
  one step further instead of removing it, or when a rule has grown one exception per failing case.
metadata:
  kind: policy
  applies:
    - principle-fix-root-causes
    - principle-design-for-verification
    - policy-testing
    - policy-records
---

# Convergence Policy

Fixing findings one review at a time solves problems in increments and leaves case-by-case rules.
Run the reviews first. Once several rounds have surfaced the problems, gather every requirement and
finding at once and redesign from scratch, so that one design handles all of them. Keep the current
draft as prior art.

A holistic design is possible only after that iteration: review early to find the problems,
redesign late to remove them. This policy covers designs, implementations, and test or benchmark
suites alike. `principle-fix-root-causes` covers one defect; this policy covers a pattern across
reviews.

## When to converge, and when to patch

**Name each finding's cause by its structure, not its symptom.** Every accepted finding gets one
cause from this list, and findings with the same cause count together however different they look:

- **Several writers to one state:** two or more rules, checks or code paths update the same state,
  often an implicit state machine spread across separate checks.
- **An order spread across paths:** the outcome depends on which separate check runs first.
- **Trust without decoding:** a value is used that nothing at the boundary checked.
- **One rule implemented twice:** the same decision lives in two places that can disagree.
- **A widened seam:** a value crosses into another module as a wider type than its producer holds.
- **Local:** a defect confined to one function or one missed case, with its cause written out.

**Converge at the first finding when its cause is structural** (any cause above but local): a patch
fixes one combination and leaves every other combination the same freedom allows. Converge also
when any of these is true:

- **The same part fails twice.** Two reviews in a row find the same root cause in one part: two
  designs or fixes of one mechanism have failed (counted from the Failure comments,
  skill:build-a-loop's R35). Start the third from every requirement at once, not from the second
  attempt. This is the default convergence threshold for local causes: 2 consecutive reviews.
- **The failure moves one step.** A fix closes one trace and the next review finds the same kind of
  failure one step further on. That is one root cause, not several bugs.
- **A rule grows a list of cases.** Special cases, exemptions, or allowances each answer one trace.
- **Reviews repeat a kind of finding,** even though each finding is new.
- **A stricter check fails again in a new shape.** The class lives in the structure, not in the
  check; checking harder cannot end it.

Patch when a finding's cause is local, the change is small, and the cause is understood. Not every
finding needs a redesign.

## Steps

1. **Gather.** Collect every finding and requirement for the part: from all reviews, from the
   current draft's stated limits, and from failing traces. Read the traces, not their proposed
   fixes.
2. **Name the class.** Group findings by root cause, not by symptom. Write each root cause as one
   sentence about what was assumed and is false. If the root causes do not explain every finding,
   keep looking.
3. **State the requirements together.** List what a correct design must do, including what earlier
   fixes broke. Put conflicting requirements side by side; resolving them is the design's job.
4. **Redesign from scratch.** Give the designer the problems, the traces, and the requirements, not
   the old draft, so it does not inherit the draft's assumptions. The designer may read the draft
   afterwards, to check the boundary and list what the new design drops.
5. **Aim for one rule.** A rule with one exception per trace means the class is not named yet.
6. **Write a new proposal.** Do not overwrite the old one; superseded proposals stay as prior art.
7. **Review it once, adversarially.** Judge it by correctness, simplicity, generality, consistency,
   and the experience of whoever uses it. These views judge a proposal; they do not shape it.
8. **Revise once,** from all of that review's findings together, into another new proposal.
9. **Prove it with a check that can fail:** a reference model, or a mutant the check kills. Keep
   each old failing trace as a regression test, which must kill a mutant that brings it back.

## Judging the redesign

- Say what the change means for the rest of the system, not only for the failing trace.
- Record what is added and what is dropped, each with a reason (`policy-records`).
- Reopen only the decisions a finding invalidates.

## Converging a verification suite

A test, conformance, or benchmark suite is a design too, and it fails the same way: a green result
that a mutant can also earn. When the tests keep being fooled one step further on,
converge the suite, audit it under `policy-testing`, and re-audit before building on its verdicts.

## Converging live code

**The insight:** a bug class that keeps coming back is not a set of bugs; it is a freedom the code
has and should not have. Each finding is one bad state that freedom allows. A check catches one
bad state where it looks; a structure removes the freedom, so the bad states cannot be written at
all. Checking harder chases the states one by one, and the next review finds the next one.

So name the freedom before fixing anything, and look for the broad answer. Ask two questions:

- What can this code do that correct code never needs to do?
- What one broad solution would eliminate this entire class at once, here and everywhere else the
  same freedom exists? Look past the failing part: the same freedom usually lives in its siblings,
  and a class found in two parts is designed once for the system (skill:build-a-loop R35's system
  pass), not fixed part by part.

Prefer the answer that removes the most at once. A fix that closes only the traces in hand is a
patch with a longer name. Tracing a finding to its source and naming its class comes first
(skill:principle-fix-root-causes#design-for-the-family).

Two examples:

- Saved records allowed rows that each decoded but contradicted each other, because facts lived in
  separate records linked by names. The freedom was separate, linkable records; one document per
  owner, or one Schema shared by writer and reader, takes it away.
- Background tasks were forked anywhere and tracked in hand-kept maps, so every review found a task
  whose failure was lost a new way. The freedom was forking without an owner; making every fork
  belong to an owner whose close reports everything takes it away.

The steps below exist to take a freedom away without losing anything the code rightly does, and to
keep it from coming back:

1. **Set the scope by the freedom, not the finding.** List every state in the part that has the
   same freedom, not only the one that failed: a fix that owns the timer but leaves its issues with
   several writers keeps the class alive next door. Converge all of them together.
2. **Pin before redesigning.** Removing a freedom can remove a behaviour the code needs. Every
   failing trace becomes a test, and the class's dimensions become a table (for example every task
   kind by every cleanup outcome), red where the code is wrong. The table includes multiplicity
   (at least two keys, copies or instances wherever there can be several) and non-default starting
   values (a condition already true, a timer already held, an issue already raised), not only the
   default start. The redesign may drop no behaviour the table holds.
3. **Design blind, then verify the ground.** The designer gets the freedom, the traces and the
   table, not the draft. It checks the behaviour it builds on (libraries, runtime, platform) with
   scratch experiments and cites the output; a structure resting on a misread library has the old
   freedom underneath it.
4. **Compare, then choose.** Pause any in-flight fix on its own branch, kept as prior art. Put it
   beside the redesign: gaps made impossible, gaps only made loud, cost, risk. The judge picks.
   Build the winner in isolation (a worktree) when the main line must keep moving.
5. **Ship the guard.** The freedom returns the first time someone writes the old shape again. Land
   what refuses it: a lint rule, a run rule over every run, or a generator word that explores it,
   each shown red on adversarial plants before the fix, for every state in scope.
6. **Search the other parts.** Once the part converges, search the rest of the system for the same
   freedom. Route each hit to the Task that owns it, or to a system pass when it spans parts
   (skill:build-a-loop's R35), and record the search.

The failure limit counts from the redesign, not from the hardening rounds before it.

## Signs it worked

The exit test: the table is derived from the Spec and confirmed by an independent derivation of a
sample of its rows; every state in scope has a guard shown red on plants; the search of the other
parts is recorded.

- The next review finds new kinds of problems, not the same kind one step further on.
- Most known gaps became impossible to write, not just caught.
- The design stayed the same size or got smaller while covering more cases.
- Every old failing trace is a regression test, and each kills a mutant that brings it back.
