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

Read project instructions, existing settings, model assignments, and configured defaults.
Resolve the installed executable or project-documented CLI invocation. Run its `--help`.
Inspect an unfamiliar launcher before choosing its runtime. Validate its harmless query/check path.
Install or configure missing tooling only within the setup grant; otherwise return the prerequisite.
Record the exact invocation and project root for downstream assignments. Use
[workflow-cli](../workflow-cli/SKILL.md) afterward for artifact mechanics.
Separate missing tools from broken records.

## 3. Build the staffing graph

For a direct method, establish only its missing prerequisites; no full graph is required.
For workflow staffing, read the configured playbooks and their method owners. Follow
[the graph procedure](references/agent-graph.md) to assign nodes, models, reasoning, delegation,
dependencies, activation conditions, write scopes, and returned evidence.
Preserve required phase duties and independence; omit roles whose triggers do not apply.
Show every nested team; name explicit reuse instead of counting helper calls as new agents.

Preserve configured choices. Ask only for unresolved model, scope, or budget preferences.
Define standing boundaries: completion gates, delivery ceiling, stop signals, and escalation.
Show unique agents, concurrency, attempts, time, and supported cost limits for the selected graph.
Keep unagreed limits unresolved and distinguish a proposed graph from a dispatch-ready route.
Show changed assignments before saving; reuse existing authorization for agreed changes.

## 4. Validate graph and assignments

Check every explicit model name and reasoning setting against the available choices. Resolve
unavailable assignments before saving. Keep an unknown inherited model marked unresolved. A setup
request does not authorize replacing existing choices without an agreed change.
Check graph reachability, parent/child limits, gated handoffs, independent review, and write
conflicts.
Resolve supported nesting and persistence before marking the corresponding route ready.

## 5. Write supported settings

Apply authorized assignments through the harness's existing configuration mechanism. Keep supporting
skills explicit-only and workflow-auto-mode eligible for automatic discovery. Preserve unrelated
settings. If
persistence is unavailable, return session settings or a proposal; do not write a substitute
configuration format.
Save the graph at its established project location or workflow/reference/agent-graph.md.
Link supported settings; label assignments session-only when they cannot be persisted.

Use workflow/reference/ for supporting project documents, research, diagrams, reports, and evidence.
Create it when placing material there; link existing documents without moving them.
Plans, Specs, and Tasks retain decisions, contracts, and acceptance judgments.
Project docs are separate from packaged skill references/ directories.

## 6. Confirm loading

Check discovery and loading through the selected harness when available. Validate changed settings
and run harmless capability checks. Report when the settings take effect if the harness exposes it.
File presence does not prove activation; do not launch paid workers just to test setup. Return the
graph and assignment table, saved locations, checks, unresolved choices, and next usable action.
Distinguish saved configuration from session-only choices.

## 7. Return established prerequisites

Supply tools/invocation, project root, accessible methods, capabilities, role assignments, limits,
and evidence of the setup performed. Link durable facts from existing graph/setup documentation.
Keep unresolved fields explicit. Installation does not prove a runtime journey or activate a run.

## Locate verification support

Find project checks and runtime instructions. Report missing tooling and the scoped work needed.
Use [build-the-lever](../build-the-lever/SKILL.md) for agreed tooling work.
Setup does not silently generate a verifier, install packages, or change global settings.
