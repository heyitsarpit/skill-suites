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

Configure which model performs each task and at what reasoning setting. Detect available choices,
map the roles, validate the assignments, and save them through supported harness settings.

## 1. Detect capabilities and models

Identify the harness, project, installation scope, and skill location. Discover supported skill
loading, CLI invocation, delegation, model selection, reasoning options, and verification tools. Use
advertised capabilities or installed command help. If model inventory is unavailable, ask for the
exact available names needed for the assignment. Keep unverified names unresolved; do not invent
models or configuration aliases.

## 2. Load current state

Read project instructions, existing settings, model assignments, and configured defaults. Check
whether the CLI can run [workflow-cli](../workflow-cli/SKILL.md)'s discovery command and validate
existing artifacts. Report missing tools separately from broken project records.

## 3. Budget, map, and confirm

Ask only for unresolved budget or assignment preferences. Preserve existing choices. Show a table of
task or role, exact model name, and supported reasoning setting. Include coordinator, design,
implementation, investigation, candidate, judge, and synthesis roles used by the chosen workflow.
Show worker counts or panel sizes when they affect the budget. Mark inherited defaults and identify
the resolved model when exposed. Show proposed changes before saving.

## 4. Validate assignments

Check every explicit model name and reasoning setting against the available choices. Resolve
unavailable assignments before saving. Keep an unknown inherited model marked unresolved. A setup
request does not authorize replacing existing choices without an agreed change.

## 5. Write supported settings

Apply authorized assignments through the harness's existing configuration mechanism. Keep supporting
skills explicit-only and auto-mode eligible for automatic discovery. Preserve unrelated settings. If
persistence is unavailable, return session settings or a proposal; do not write a substitute
configuration format.

Use workflow/reference/ for supporting project documents, research, diagrams, reports, and
substantial
evidence. Create it when placing material there; link existing documents without moving them. Plans,
Specs, and Tasks retain decisions, contracts, and acceptance judgments. Project docs are separate
from packaged skill references/ directories.

## 6. Confirm loading

Check discovery and loading through the selected harness when available. Validate changed settings
and run harmless capability checks. Report when the settings take effect if the harness exposes it.
File presence does not prove activation; do not launch paid workers just to test setup. Return the
assignment table, saved locations, actual checks, unresolved choices, and next usable action.
Distinguish saved configuration from session-only choices.

## 7. Locate verification support

Find project checks and runtime instructions. Report missing tooling and the scoped work needed.
Use [build-the-lever](../build-the-lever/SKILL.md) for agreed tooling work.
Setup does not silently generate a verifier, install packages, or change global settings.
