# Build the project agent graph

Produce a readable staffing graph for the configured playbooks. Read each called procedure before
assigning its responsibilities. Use its required independence and fan-out; do not infer headcount
from the number of linked skills.
Principles, policies, and CLI helpers stay with their assigned owner.

## 1. Define conditional nodes

Give every agent a stable role ID, report name, parent, owning method, bounded output, and write
scope.
Give each node an activation condition from its method, task scope, and requested endpoint.
Use [phase selection](../../workflow-auto-mode/references/phase-selection.md) to distinguish
optional work
from required blocked gates. Record current disposition, evidence, and any inline or reused owner.
Set the exact available model and supported reasoning level for each node or indexed role family.
Record inherited settings as inherited; expose unresolved names or settings rather than guessing.
Distinguish report labels, supported runtime names, and persistent agent definitions.

One agent can hold multiple phase assignments only when the scope and independence remain valid.
Name that reuse explicitly. Five responsibility groups do not imply five managers or a headcount
cap.
Assign integration/synthesis owners when needed; keep their artifact work separate from
coordination.

## 2. Draw two kinds of edges

- **Delegation:** who may spawn, brief, resume, replace, and accept this worker.
- **Dependency:** which artifact and passing gate release the next assignment.

Draw a Mermaid delegation tree and list gated handoffs separately. Repair loops return findings to
the affected owner; they do not create a new hierarchy. Resolve depth limits before assigning nested
spawns. When nesting is unavailable, the root dispatches those same roles with their declared
scopes.
Each parent receives results. A checker supplies the substantive verdict; the coordinator releases
the next phase only on current passing gates.

## 3. Expand the selected methods

Use these role families where their owning procedures apply. Use the selected named playbooks to
compose these responsibilities;
label conditional branches and resolve their cardinality when a concrete run needs them.

| Responsibility family | Assign when the selected playbook needs it |
|---|---|
| Investigation | Evidence angles, causal probes, cited synthesis |
| Planning | Plan/Task writer; Spec author and phase specialists when needed |
| Implementation | Design feedback, coders per slice, integration, runtime proof, review |
| Performance | Workload/harness, bounded attempts, measurement validation, review |
| Verification | Surface operators; independent reviewers for judgment claims |
| Program | Root, bounded method leads, ready workers, integration, delivery |
| Delivery | PR lifecycle owner, current independent verdict, topology/landing owner |
| Skills | Learning analyst, author, trials/judge; reflection roles when requested |
| Session | Recovery or checkpoint owner; source readers for large histories |
| Integrations | Requested intake investigators; authorized delivery owner writes |

Preserve explicit method requirements:

- To-spec: Spec author, impact, correctness, composition, verification design, and Spec checker.
  Realization belongs to correctness/composition. Phases may consolidate only as to-spec permits.
- Execute-task: slice coordination, design, implementation, evidence, and Task state.
  Assign checker and record duties explicitly; do not make the coordinator their fallback.
- How: a narrow explainer, or 2–4 explorers followed by an explainer for a complex question.
- Reflect: three independent lens reviewers and a synthesizer, plus its calling owner.
- Arena: N candidates, a cross-judge, integrator, and final checker; reuse compatible duties
  explicitly.
- Eval: experiment designer, declared trial owners, independent judge/outcome checker, record
  writer.
- Review: lead and declared reviewers; retain both required lenses for every reviewer.
- Orchestrate: declared worker count and concurrency; add tracks only for actual coordination load.

Why's broad investigators, review panels, trial counts, and program slices need explicit counts.
Retain method-required counts. Mark other unagreed counts as unresolved; do not hide them in ranges.

## 4. Budget the expanded graph

Count unique agents including the root. Include every method lead and nested child once.
Report distinct agents, retained identities, in-flight concurrency, and initial/maximum attempts.
Include waiting coordinators in the harness's in-flight count when they occupy execution slots.
Distinguish potential roles from the nodes selected for this run.
Evaluate activation conditions first. Remove unused phases/agents and reconnect surviving handoffs.
Count only the resulting active graph; the complete role catalogue is not a mandatory team.

Declare concurrency, per-node retry limits, total attempts, wall-clock budget, and any supported
usage or cost ceiling. Bound nested work from the same program allowance; a child cannot create an
unbudgeted panel. Aggregate per-parent child limits without exceeding the global cap.
Without usage telemetry, report cost as unmeasured. Agent count alone does not establish price.

Before enabling a route, resolve required limits from existing instructions or configured choices.
A valid role/model graph can remain a proposal while its execution budget is unresolved.
Do not remove required independence to fit a limit. Reduce optional scope, serialize permitted work,
or report the unmet gate.

## 5. Save and validate

Write the graph to an established project document, or workflow/reference/agent-graph.md when none
exists. Include role assignments, delegation tree, gated handoffs, reuse, budgets, and capability
gaps.
Include activation conditions and material phase dispositions; show catalogue and active counts.
Link the owning Plan/Task for binding commitments and the supported settings location when present.
The document describes assignments; it is not a second task database or a new executable config.

Check model/effort support, reachable nodes, declared parents, role cardinalities, independent
gates,
write conflicts, dependency readiness, aggregate limits, and established method inputs.
Ensure every artifact/gate names its author, checker, and integration/record owner when needed.
A root-coordinator node has no substantive authoring, integration, or acceptance-check assignment.
Use an acyclic delegation tree;
dependency repair loops may iterate. Ensure every dispatch has a parent and result destination.
Unsupported nesting, persistence, or settings must have an explicit supported alternative or gap.
Return the graph path, actual checks, unresolved choices, and saved versus session-only assignments.
