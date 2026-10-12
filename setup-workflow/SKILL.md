---
name: setup-workflow
description: >-
  Inspect and configure this suite for the current project and agent harness. Map tasks and roles
  to available model names and reasoning settings. Check skill loading, CLI, delegation,
  and verification tools.
  Use for explicit setup requests; preserve existing settings and supported configuration formats.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Setup workflow

Configure which model performs each task and at what reasoning setting. Discover available models,
show the assignments, and save them through the harness's supported configuration.
Check that the suite can load and use its required tools in the selected project.

## 1. Inspect the harness and project

Identify the harness, project, installation scope, and existing skill location and settings.
Read project instructions. Discover supported skill loading, CLI invocation, delegation, model
selection, and runtime tooling through advertised capabilities or installed command help.
Use [workflow-cli](../workflow-cli/SKILL.md)'s discovery command and check existing artifacts.
Report missing tools separately from broken project artifacts; inspection does not repair either.

## 2. Show task and model assignments

Discover the exact model names and reasoning options available in this harness.
Read current assignments and defaults. Show the tasks and roles used by the selected workflow,
including coordination, design, implementation, investigation, candidate generation, and review
where used. Include synthesis roles and worker assignments when those procedures use them.

Show a table: task or role, exact available model name, and supported reasoning setting. Where the
harness inherits its parent or default, state that explicitly and identify the
resolved model when exposed. Mark an unknown resolved model or unsupported setting as unresolved;
do not invent a model name, reasoning value, or configuration alias.

Preserve existing choices. Ask only for unresolved budget or assignment preferences that affect
configuration. Show proposed changes before saving; a setup request does not imply a model override.

## 3. Configure through supported mechanisms

Apply the authorized assignments and setup changes through the harness's existing settings.
Keep supporting skills explicit-only and auto-mode eligible for automatic discovery.
Preserve unrelated configuration. If the harness cannot persist assignments, return the supported
session configuration or an unresolved proposal; do not write a substitute settings format.

Establish workflow/docs/ as the project's home for useful supporting documents and files outside
Plan, Spec, and Task ownership. Use it for research, references, diagrams, investigation reports,
and substantial evidence. Create it when placing material there; leave existing documents in place
and link them. Decisions, contracts, and acceptance judgments stay in their owning artifacts.
This project folder is separate from the suite's packaged skill references/ directories.

## 4. Check discovery and loading

Test the selected harness's discovery and loading when available. Validate changed settings and
run harmless capability checks. File presence does not prove activation; do not trigger paid
fan-out merely to test setup. Report configuration that could not be exercised.

## 5. Identify verification support

Locate an existing real-behavior verifier. If absent, explain
[create-verification](../create-verification/SKILL.md) and offer to build one for an agreed scope.
Setup alone does not authorize verifier generation, package installation, or global changes.

Return the task/model/reasoning assignments, saved configuration locations, capability checks,
unresolved choices, and one next usable action. Distinguish saved settings from session-only
choices.
