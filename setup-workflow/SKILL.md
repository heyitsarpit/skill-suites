---
name: setup-workflow
description: >-
  Inspect and configure this suite for the current project and agent harness. Map tasks and roles
  to available model names and reasoning settings. Produce a project agent graph with bounded
  roles, delegation, handoffs, and execution budgets. Check skill loading, CLI, delegation,
  and verification tools.
  Use for setup requests or missing assignments/capabilities in a selected workflow.
  Preserve existing settings and supported configuration formats.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Setup workflow

Build the project agent graph: who does each job, who delegates it, and which model and reasoning
setting it uses. Validate its handoffs and budgets; save supported assignments and the graph
document.

## 1. Detect capabilities and models

Identify the harness, project, installation scope, and skill location. Discover supported skill
loading, CLI invocation, delegation, model selection, reasoning options, and verification tools. Use
advertised capabilities or installed command help. If model inventory is unavailable, ask for the
exact available names needed for the assignment. Keep unverified names unresolved; do not invent
models or configuration aliases.

## 2. Load current state

Read project instructions, existing settings, model assignments, and configured defaults. Resolve
the installed executable or project-documented CLI invocation. Run its `--help`. Inspect an
unfamiliar launcher before choosing its runtime. Validate its harmless query/check path. Install or
configure missing tooling only within the setup grant; otherwise return the prerequisite. Record the
exact invocation and project root for downstream assignments. Use
[workflow-cli](../workflow-cli/SKILL.md) afterward for artifact mechanics. Separate missing tools
from broken records.

## Configure lint and formatting

Ask the user to define or confirm lint and formatter commands; offer existing project scripts.
Edit [lint.md](references/lint.md) in this repository's installed suite. Replace its Commands
section
with working directory, file scope, exact commands, and whether each command writes or only checks.
Preserve its procedure. Reuse confirmed settings; retain the unconfigured message when tools are
missing.
Other skills reference this file; do not copy its commands or rules.

## 3. Build the staffing graph

For a direct method, establish only its missing prerequisites; no full graph is required. For
workflow staffing, bind the selected playbooks' phase owners using [the graph
procedure](references/agent-graph.md). Preserve configured choices. Ask only for unresolved model,
scope, or budget preferences. Define completion gates, delivery ceiling, stop signals, and
escalation.

Resolve selected owners using explicit user overrides, then existing project assignments, then
[the defaults below](#agent-routing-defaults). Preserve every unchanged assignment. Required
unavailable model/effort choices remain unresolved; do not silently substitute.

## 4. Validate graph and assignments

Check every explicit model name and reasoning setting against the available choices. Resolve
unavailable assignments before saving. Keep an unknown inherited model marked unresolved. A setup
request does not authorize replacing existing choices without an agreed change.

## 5. Write supported settings

Apply authorized assignments through the harness's existing configuration mechanism. Keep supporting
skills explicit-only and workflow-auto-mode eligible for automatic discovery. Preserve unrelated
settings. If persistence is unavailable, return session settings or a proposal; do not write a
substitute configuration format.

Use workflow/reference/ for supporting project documents, research, diagrams, reports, and evidence.
Create it when placing material there; link existing documents without moving them. Plans, Specs,
and Tasks retain decisions, contracts, and acceptance judgments. Project docs are separate from
packaged skill references/ directories.

## 6. Confirm loading

Check discovery and loading through the selected harness when available. Validate changed settings
and run harmless capability checks. Report when the settings take effect if the harness exposes it.
File presence does not prove activation; do not launch paid workers just to test setup.

## 7. Return established prerequisites

Return the resolved routing table in the project graph: agent name, role, model name, reasoning
effort, scoped assignment, parent, and limits. Supply tools/invocation, project root, capabilities,
and evidence of the setup performed. For selected operational roles, supply the verified command
and applicable project/adapter recipe; name unavailable checks as unresolved.
Return the installed [lint reference](references/lint.md) path and its configuration status.
Link durable facts from existing graph/setup documentation.
Return saved/session-only locations, setup checks, unresolved choices, and the next usable action.

## Locate verification support

Find project checks and runtime instructions. Report missing tooling and the scoped work needed. Use
[build-the-lever](../build-the-lever/SKILL.md) for agreed tooling work.

## Agent routing defaults

These defaults apply to delegated phase owners. The current root retains its session model/effort;
record exposed values or mark them inherited. Names identify phase ownership, not custom prompts.
Select only needed owners. A model default does not authorize launching the whole table.

| Agent name                            | Role                       | Model name   | Reasoning effort |
|---------------------------------------|----------------------------|--------------|------------------|
| `agent:workflow-coordinator`          | Dispatch and gates         | `gpt-6-luna` | `xhigh`          |
| `agent:setup-owner`                   | Capabilities and config    | `gpt-6-luna` | `xhigh`          |
| `agent:planning-interviewer`          | Intent and question rounds | `gpt-6-luna` | `xhigh`          |
| `agent:plan-writer`                   | Plan decisions             | `gpt-6-luna` | `xhigh`          |
| `agent:task-designer`                 | Tasks and dependencies     | `gpt-6-luna` | `xhigh`          |
| `agent:workflow-designer`             | Phases and handoffs        | `gpt-6-luna` | `xhigh`          |
| `agent:record-writer`                 | Evidence and status        | `gpt-6-luna` | `xhigh`          |
| `agent:spec-author`                   | Spec intake and edits      | `gpt-6-luna` | `xhigh`          |
| `agent:impact-investigator`           | Boundaries and risks       | `gpt-6-luna` | `xhigh`          |
| `agent:correctness-designer`          | Models and invariants      | `gpt-6-luna` | `xhigh`          |
| `agent:composition-designer`          | Protocols and dependencies | `gpt-6-luna` | `xhigh`          |
| `agent:verification-designer`         | Checks and diagnostics     | `gpt-6-luna` | `xhigh`          |
| `agent:spec-checker`                  | Contract verdict           | `gpt-6-luna` | `xhigh`          |
| `agent:performance-designer`          | Workload and cost model    | `gpt-6-luna` | `xhigh`          |
| `agent:performance-analyst`           | Costs and reductions       | `gpt-6-luna` | `xhigh`          |
| `agent:source-investigator`           | Source/history evidence    | `gpt-6-luna` | `xhigh`          |
| `agent:diagnostician`                 | Reproduction and causes    | `gpt-6-luna` | `xhigh`          |
| `agent:evidence-synthesizer`          | Reconciled conclusions     | `gpt-6-luna` | `xhigh`          |
| `agent:explainer`                     | Mechanism and rationale    | `gpt-6-luna` | `xhigh`          |
| `agent:implementer`                   | Code and self-checks       | `gpt-6-luna` | `xhigh`          |
| `agent:integrator`                    | Assembly and conflicts     | `gpt-6-luna` | `xhigh`          |
| `agent:runtime-operator`              | Runtime evidence           | `gpt-6-luna` | `xhigh`          |
| `agent:measurement-checker`           | Measurement verdict        | `gpt-6-luna` | `xhigh`          |
| `agent:acceptance-checker`            | Acceptance verdict         | `gpt-6-luna` | `xhigh`          |
| `agent:code-reviewer`                 | Code/standards findings    | `gpt-6-luna` | `xhigh`          |
| `agent:review-lead`                   | Review verdict             | `gpt-6-luna` | `xhigh`          |
| `agent:delivery-operator`             | PR lifecycle and landing   | `gpt-6-luna` | `xhigh`          |
| `agent:resource-operator`             | Resources and cleanup      | `gpt-6-luna` | `xhigh`          |
| `agent:experiment-author`             | Experiments and harnesses  | `gpt-6-luna` | `xhigh`          |
| `agent:candidate`                     | Independent alternative    | `gpt-6-luna` | `xhigh`          |
| `agent:arena-judge`                   | Candidate scores           | `gpt-6-luna` | `xhigh`          |
| `agent:evaluation-designer`           | Trials and private rubric  | `gpt-6-luna` | `xhigh`          |
| `agent:evaluation-judge`              | Blinded trial scores       | `gpt-6-luna` | `xhigh`          |
| `agent:reflection-judgment-reviewer`  | Reasoning findings         | `gpt-6-luna` | `xhigh`          |
| `agent:reflection-tooling-reviewer`   | Tool-use findings          | `gpt-6-luna` | `xhigh`          |
| `agent:reflection-divergent-reviewer` | Missed alternatives        | `gpt-6-luna` | `xhigh`          |
| `agent:learning-analyst`              | Models and guidance        | `gpt-6-luna` | `xhigh`          |
| `agent:skill-author`                  | Skill package              | `gpt-6-luna` | `xhigh`          |
