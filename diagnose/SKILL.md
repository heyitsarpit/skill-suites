---
name: diagnose
description: >-
  Reproduce a software failure or analyze a captured profile, trace, heap, or dump. Return causal
  evidence or the next discriminating observation. Use for diagnosis requests or an unresolved
  cause during repair.
  Implementation belongs to execute-task.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Diagnose

Reproduce the exact symptom or inspect the supplied capture. Test competing explanations.
Return the demonstrated cause or the next observation needed to distinguish causes.
Keep production code unchanged during diagnosis.

For an artifact-only request, load [captured-artifact diagnosis](references/captured-artifacts.md).
Skip live reproduction and follow that method; return its findings through step 4 below.

## 1. Frame the failure

State expected behavior, observed behavior, the consumer's action path, and their discriminating
final states. Read relevant contracts, Git state, existing fixes, and supplied evidence.
Name the revision, build, environment, input data, scope, and investigation budget.
If a plausible fix already exists, compare its behavior with the failing baseline before proposing
another repair.

## 2. Reproduce

Use the project's verifier or real consumer interface. Confirm the setup before driving the path.
Retain exact inputs, commands or actions, and the observed final state.
Reset only owned test state when repeatability matters; never reset the user's state to force a
repro.
Separate **reproduced**, **not reproduced within budget**, and **blocked by missing capability**.
A screenshot, build, or source explanation alone does not establish reproduction.

## 3. Distinguish causes

Apply [fix-root-causes](../fix-root-causes/SKILL.md) to causal judgment.
Use [how](../how/SKILL.md) for missing execution facts and [why](../why/SKILL.md) for relevant
history.
Reuse supplied findings instead of repeating settled investigations.

For performance failures, apply [design-for-performance](../design-for-performance/SKILL.md)
to workload costs and waiting; verify measured comparisons through
[benchmark-checklist](../benchmark-checklist/SKILL.md).

List plausible causes and an observation that would distinguish them.
Choose the cheapest discriminating probe; state predicted observations before running it.
Use isolated probes, state inspection, or temporary instrumentation in a disposable copy.
Record the actual result, evidence location, and which hypotheses it supports or refutes.
Trace the symptom to the responsible owner, transition, or boundary; separate mechanism from
speculation.
If attempts repeat a failed premise, use [attack-the-premise](../attack-the-premise/SKILL.md).
Stop at a demonstrated cause or the investigation budget; an inconclusive probe is not confirmation.

## 4. Return the finding

Return reproduction status, expected and observed states, revision and conditions, causal evidence,
refuted alternatives, remaining uncertainty, and one bounded repair direction or next probe.
For an existing fix, replay the same path under comparable conditions and observe the expected
state.
Report material setup differences; do not treat an unrelated passing check as proof.
Clean up only owned processes, instrumentation, and test state; preserve useful evidence.

For material findings, apply [keep-intent-aligned](../keep-intent-aligned/SKILL.md).
Return evidence to the owning Task's procedure; direct questions need no new workflow artifacts.
Requested repairs enter [execute-task](../execute-task/SKILL.md) with this evidence.
Consequential contract gaps enter [to-spec](../to-spec/SKILL.md); objective conflicts return to the
human.
