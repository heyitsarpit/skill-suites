---
name: build-the-lever
description: >-
  Make consequential edits, migrations, analyses, or verification rerunnable with a small
  codemod, script, generator, check, or delegate procedure. Use when tooling makes the work
  materially easier to repeat or review; reuse an adequate existing tool first.
disable-model-invocation: true
metadata:
  kind: principle
---

# Build the Lever

When tooling makes non-trivial work checkable or repeatable, build the tool that does it instead
of doing it by hand. Reuse an adequate existing tool before adding one.

**Why:** Two payoffs. Throughput: a codemod, generator, or script does the work the same way every
time and reruns cheaply. Confidence: the tool is an artifact a reviewer can read and rerun.
Hand-done changes can only be re-verified by redoing them. A deterministic script turns
"trust me" into "run this."

**Pattern:**

- Do the first unit by hand to learn the recipe, then build the tool. Prove it by rerunning it on
  that unit and diffing against the hand-done version. Make the lever safe to rerun.
- Use a codemod or script for edits, a generator for repetitive files, a queryable dump for
  analysis, or a rerunnable check for verification. Define scope and the expected result first.
- A deterministic lever beats fan-out. If the tool can process every unit in one pass, run it
  rather than delegating hand application of the same recipe.
- When delegating, put the recipe, verification contract, and do-not-touch boundaries in one
  procedure all workers can read. Keep it outside their write scope.
- Applying this principle produces or reuses a concrete tool or procedure. Name its invocation
  and evidence. Retain it with the work when later agents or reviewers will need it.

**Balance:** Build the smallest tool that does or proves the job, never a framework. A one-off
earns a lever when that is what makes it checkable. Skip new tooling for a few obvious edits
or when construction and maintenance cost exceed the verification value.

Design targets and evidence in accordance with
[design-for-verification](../design-for-verification/SKILL.md). Respect the supplied write scope
and resource budget; tooling does not authorize a broader migration or automatic commit.

This principle makes the current work rerunnable. Structural enforcement of a recurring mistake
is a separate responsibility.
