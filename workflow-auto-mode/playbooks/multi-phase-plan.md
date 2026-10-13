# Multi-phase plan

Resolve intent, investigate dependencies, then produce bounded phases with proof gates.
A planning-only request ends at the plan.

1. `agent:planning-interviewer`: Resolve unsettled consumer outcomes and constraints through
   [planning](../../planning/SKILL.md). `agent:plan-writer` records decisions through
   [to-plan](../../to-plan/SKILL.md). Reuse settled intent. A mechanical bounded task needs no new
   program plan.
2. `agent:experiment-author`: For unresolved empirical choices, probe them using
   [prototype](../../prototype/SKILL.md).
   Return consequential contract needs to the coordinator for [to-spec](../../to-spec/SKILL.md).
   `agent:spec-author` receives [author guidance](../../to-spec/references/spec-author.md).
   Preserve unresolved gates.
3. `agent:workflow-designer`: Use [bounded run design](../references/run-design.md) to select phases
   and rigor. Identify blocking first steps, independent writes, shared state, integration, and real
   dependencies.
4. `agent:task-designer`: Decompose with [to-task](../../to-task/SKILL.md). For each slice name
   inputs, responsible owner, write scope, executable steps, expected results, evidence, and
   remaining prerequisite. Do not turn every layer or helper into another Task or manager.
5. `agent:workflow-coordinator`: Name the execution playbook and ceiling: Autonomous run for one
   target, Orchestrate for a standing program, Autopilot-full for independent landing, or
   Autopilot-stack for an ordered chain. Derive active roles and limits from the settled phases;
   use setup's model preferences. The catalogue is not a launch list.
6. `agent:verification-designer`: Design proof on the actual surface. Include regression and
   failure/recovery where the contract needs them, performance budgets where relevant, and explicit
   independent/human review gates. Unknown tooling is a prerequisite, not a passing checkbox or
   universal ten-lane roster.
7. `agent:acceptance-checker`: Validate artifact syntax, references, readiness, and consistency.
   Return the plan, ready slices, and open gates to the coordinator. It starts the named workflow
   only when execution is granted; planning-only work ends here.

**Reply:** Plan/Spec/Task paths, phase graph, ready slices, gates, chosen execution, and evidence
needs.
