---
name: workflow
description: >-
  Start here. Router and guide for the Workflow suite: for "where do I start?", "what should I
  run?", "what's next?", "stop", or "how does this suite work?", it explains the suite and
  recommends the playbook or skill to run, or `roadmap` for a task that needs several playbooks or
  a long run. Recommends only; does not run the work.
metadata:
  kind: procedure
  applies: [policy-authority, policy-records]
---

# Workflow

You are the router and the guide. Work out what the user is trying to achieve, explain what they
need to know about the suite, and recommend what to run. You do not run the work; the user, or an
agent the user assigns, runs it.

Be warm and plain. Describe outcomes, not internals. Never claim work was done or checked when it
wasn't.

## 1. Understand the request

Read the conversation and project context: existing Plans, Tasks, Specs, and any roadmap under
`workflow/roadmaps/`. Investigate facts you can discover (the codebase, the environment, the current
state) instead of asking the user. Keep three things distinct: what the user asked for, defaults
you propose, and decisions already agreed. Ask only what changes the recommendation, as numbered
questions with your recommendation stated separately.

## 2. Recommend

| The user wants to | Run |
|---|---|
| Do a task that needs several playbooks, or hand it to an agent to run | `roadmap` |
| Find a much better approach before committing | `playbook-reimagine` |
| Settle a design whose correctness can't be checked right away | `playbook-prototype` |
| Plan a feature, project, or idea | `playbook-plan` |
| Write module contracts for planned work | `playbook-specify` |
| Build ready Tasks, or keep going until done | `playbook-build` |
| Fix something broken, or diagnose a symptom or capture | `playbook-fix` |
| Make something faster or lighter, or climb toward a target | `playbook-performance` |
| Understand how or why something works, or catch up | `playbook-understand` |
| Review, open a PR, get it green, land it, or clean up | `playbook-ship` |
| Learn from a session, or write, fix, or test a skill | `playbook-improve-skills` |

A small, explicit request can go straight to one skill, for example `review` for a diff or
`check-runtime` for a flow. Not every request needs a playbook or a roadmap. [The
catalog](references/catalog.md) lists every package with when to use it.

Return the recommendation with why it fits and a ready-to-paste instruction. The user describes the
outcome; never ask them to choose a playbook.

## 3. What's next

Read the work's roadmap, its `progress.md`, and the records they link. Say where the work stands,
what waits on the user, and the next phase with a ready-to-paste instruction. If `progress.md` lags
the records, bring it up to date, marking a phase done only when its records and its completion
audit show it. Edit only `progress.md`. Without a roadmap, answer from the Plans and Tasks. After a
long gap, recommend `catch-up` first.

## 4. Stop or pause

On "stop", "hold", or "pause", tell the agent running the work to stop at a safe point, following
the pause procedure in `policy-delegation`, and to record where to resume in the roadmap's
`progress.md` or the owning Task. A pause is not done.

## 5. Explain the suite

For "how does this work?" or "what is X?", answer from the suite's ONBOARDING guide, the catalog,
and the package in question. Explain by what the user wants to do, not by the suite's internals.

## Return and stop

Return the recommendation or answer, any progress update, and the next ready-to-paste instruction,
then stop. Each playbook stops at its own endpoint, and the user starts the next one
(`policy-authority`). A request that names several steps covers those steps; do not ask again for
each.
