# Start using Workflow

Run `setup-workflow` once, then ask `workflow` what to do. You do not need to learn the
catalogue. For a task that needs several playbooks, `roadmap` chooses and orders them for you.
Here, `workflow` names the router skill; in a terminal, `workflow` names the separate CLI.

## How it works

- **You drive.** You decide what runs. Each playbook stops at its endpoint and recommends the next.
- **Playbooks are what you assign,** to yourself or to an agent. They combine skills.
- **Skills are methods.** Each works on its own, applying the principles and policies it lists.
- **Records carry the state.** Plans, Tasks, and Specs pass results between steps, so a fresh
  session or subagent can pick up where another left off.
- **Evidence or it did not happen.** Results say what ran, on which revision, and what is still
  unverified.

## The ten playbooks

| Playbook                  | Use when you want to                                 | Stops at                           |
|---------------------------|------------------------------------------------------|------------------------------------|
| `playbook-prototype`      | Settle a design that can't be checked right away     | A converged design, audited suites |
| `playbook-reimagine`      | Find a much better approach before committing        | Researched options                 |
| `playbook-plan`           | Plan a feature, project, or idea                     | Approved Plan, drafted Tasks       |
| `playbook-specify`        | Write module contracts for planned work              | Checked Specs, refined Tasks       |
| `playbook-build`          | Build ready Tasks, or keep going until done          | Checked, uncommitted code          |
| `playbook-fix`            | Fix something broken, or diagnose a symptom or trace | A cited cause, or a proven repair  |
| `playbook-performance`    | Make something faster, or climb toward a target      | A measured result                  |
| `playbook-understand`     | Learn how or why something works, or catch up        | A cited answer                     |
| `playbook-ship`           | Review, open a PR, get it green, land it, clean up   | The stage you named                |
| `playbook-improve-skills` | Learn from a session, or write or test a skill       | Approved, validated changes        |

New work usually runs **Plan → Specify → Build → Ship**, with **Reimagine** before it when the
direction is open and a **Performance** pass when the Plan has budgets.

## Your first feature

Use these as separate turns:

1. > Use roadmap. I want to add search to this app.

   It writes a roadmap, usually Plan, Specify, Build, Ship, and asks you to approve it.
2. > Run playbook-plan for search.

   Answer its questions, approve the Plan, and it drafts Tasks.
3. > Run playbook-specify for the search Tasks.

   It writes and independently checks the module Specs.
4. > Run playbook-build for the ready search Tasks. Don't commit.

   It implements, checks acceptance independently, repairs, and records evidence.
5. > What's next?

   `workflow` reads the roadmap's progress and recommends the next step, such as opening a PR.

An approved roadmap can also be handed to an agent, which runs it phase by phase until it reaches
one of the roadmap's stops.

Name the endpoint you want. "Plan it" ends at the Plan. "Build it" does not include committing.
Say "stop" or "pause" to halt work with a recoverable checkpoint.

## Records

The Plan is the project's Architecture Decision Record (ADR). It keeps each decision, its reason,
and its consequences for the life of the project. There is no separate ADR file.

| Record            | Question it answers                                                              |
|-------------------|----------------------------------------------------------------------------------|
| Plan (the ADR)    | What did we decide, why, and what does it cost?                                  |
| Plan outcomes     | What must work for the user?                                                     |
| Plan decisions    | Which approach did we choose, and why?                                           |
| Plan verification | What observations show the outcomes work?                                        |
| Spec requirements | What behavior must this module provide?                                          |
| Spec invariants   | What must always hold for this module to be correct?                             |
| Tasks             | What bounded work is next, how is it accepted, and what evidence did it produce? |

Plans live in `workflow/plans/`, Tasks in `workflow/tasks/`, roadmaps in `workflow/roadmaps/`.
Specs follow project placement and are indexed in `workflow/spec.index`.

## Skills you might call directly

| Area                | Skills                                                                                   |
|---------------------|------------------------------------------------------------------------------------------|
| Plan and specify    | `interview`, `to-plan`, `to-task`, `to-spec`, `to-design`, `change-impact`, `prototype`  |
| Build and check     | `execute-task`, `check-task`, `check-spec`, `check-runtime`, `check-benchmark`, `review` |
| Fix and performance | `diagnose`, `performance`, `hillclimb`                                                   |
| Explore             | `reimagine-speed`, `reimagine-altitude`, `reimagine-depth`, `reimagine-range`            |
| Understand          | `explain-how`, `explain-why`, `catch-up`                                                 |
| Learn               | `reflect`, `eval`                                                                        |
| Setup               | `setup-workflow`, `workflow-cli`                                                         |

Example: "Use `review` on this branch. Findings only."

## Principles and policies

These shape how every skill works. You rarely call them directly.

- **Principles:** `principle-design-for-verification`, `principle-claim-only-what-you-checked`,
  `principle-design-for-performance`, `principle-fix-root-causes`,
  `principle-explain-measurements`, `principle-enforce-with-structure`,
  `principle-make-work-rerunnable`, `principle-truth-is-a-compilation-target`.
- **Policies:** `policy-code-composition`, `policy-code-correctness`, `policy-testing`,
  `policy-writing`, `policy-records`, `policy-delegation`, `policy-authority`,
  `policy-convergence`.

## When something is missing

For a missing skill, check the installation. For missing tools or changed model preferences, rerun
`setup-workflow`. For unclear scope, ask `workflow`. For inherited work, run `playbook-understand`
to catch up first.
