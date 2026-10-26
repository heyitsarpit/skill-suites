# Start using Workflow

Run `setup-workflow` once, then use `workflow` and describe the result you want.
You do not need to learn the whole catalogue or choose a playbook.
Here, `workflow` names the skill; in a terminal, `workflow` names the separate CLI.

Workflow is a set of instructions for your coding agent. It helps you agree on work, define
correctness, and execute with evidence. The agent uses your project tools and the Workflow CLI.

## Start here

You can ask Workflow for a specific playbook:

- [Reimagine](workflow/playbooks/reimagine.md): four research agents investigate stronger approaches.
- [Multi-phase plan](workflow/playbooks/multi-phase-plan.md): plan outcomes, verification, and work.
- [Feature](workflow/playbooks/feature.md): prepare and implement a behavior change.
- [Bug fix](workflow/playbooks/bug-fix.md): reproduce, diagnose, repair, and verify a defect.
- [Perf issue](workflow/playbooks/perf-issue.md): investigate slowness; use
  [Hillclimb](workflow/playbooks/hillclimb.md) for sustained measured improvement.

Say: “Use workflow's Reimagine playbook on this project.”
Reimagine returns researched options. Choosing an option does not automatically authorize delivery.

## All playbooks

### Explore and prepare

| Playbook                                                   | Use when                                                     |
|------------------------------------------------------------|--------------------------------------------------------------|
| [Reimagine](workflow/playbooks/reimagine.md)               | Research stronger approaches before choosing a direction.    |
| [Investigation](workflow/playbooks/investigation.md)       | Explain behavior, rationale, or options.                     |
| [Multi-phase plan](workflow/playbooks/multi-phase-plan.md) | Prepare requested planning artifacts and verification gates. |
| [Prototype](workflow/playbooks/prototype.md)               | Test one unsettled choice with a disposable experiment.      |

### Build and improve

| Playbook                                         | Use when                                             |
|--------------------------------------------------|------------------------------------------------------|
| [Feature](workflow/playbooks/feature.md)         | Prepare and implement a behavior change.             |
| [Bug fix](workflow/playbooks/bug-fix.md)         | Reproduce, repair, and verify a defect.              |
| [Refactoring](workflow/playbooks/refactoring.md) | Change structure while preserving behavior.          |
| [Perf issue](workflow/playbooks/perf-issue.md)   | Diagnose a measured cost and verify one improvement. |
| [Hillclimb](workflow/playbooks/hillclimb.md)     | Repeat measured experiments toward an agreed target. |

### Coordinate execution

| Playbook                                                 | Use when                                                  |
|----------------------------------------------------------|-----------------------------------------------------------|
| [Autonomous run](workflow/playbooks/autonomous-run.md)   | Continue toward one predicate within agreed limits.       |
| [Orchestrate](workflow/playbooks/orchestrate.md)         | Coordinate a multi-task program and integration.          |
| [Autopilot-full](workflow/playbooks/autopilot-full.md)   | Deliver independent changes within the publication grant. |
| [Autopilot-stack](workflow/playbooks/autopilot-stack.md) | Build and deliver an ordered change stack.                |

### Assess and deliver

| Playbook                                             | Use when                                            |
|------------------------------------------------------|-----------------------------------------------------|
| [Eval](workflow/playbooks/eval.md)                   | Compare agent behavior through controlled trials.   |
| [Visual parity](workflow/playbooks/visual-parity.md) | Make the implementation match an agreed appearance. |
| [Babysit](workflow/playbooks/babysit.md)             | Inspect and repair an existing PR's readiness.      |
| [Shipping](workflow/playbooks/shipping.md)           | Land verified changes with explicit authority.      |
| [Opening a PR](workflow/playbooks/opening-a-pr.md)   | Publish a requested pull request.                   |

### Diagnose, resume, and maintain

| Playbook                                                     | Use when                                                 |
|--------------------------------------------------------------|----------------------------------------------------------|
| [Runtime forensics](workflow/playbooks/runtime-forensics.md) | Diagnose a live symptom through observations and probes. |
| [Trace forensics](workflow/playbooks/trace-forensics.md)     | Analyze supplied captures without live reproduction.     |
| [Session pickup](workflow/playbooks/session-pickup.md)       | Recover prior intent and reconcile current state.        |
| [Pause safely](workflow/playbooks/pause-safely.md)           | Stop owned work and leave a durable checkpoint.          |
| [Worktree cleanup](workflow/playbooks/worktree-cleanup.md)   | Remove explicitly scoped worktrees or branches.          |
| [Authoring a skill](workflow/playbooks/authoring-a-skill.md) | Create or revise a skill package.                        |

## 1. Set up your project

Follow the [installation instructions](README.md#install-locally) from your application repository.
Install the whole suite; skills reference sibling packages. The
[Workflow CLI](https://github.com/heyitsarpit/spec-lang) is a separate prerequisite for recording
Plans, Tasks, and Specs. Give the agent its working invocation; setup checks its availability.

Ask your agent:

> Use setup-workflow for this repository. Reuse the existing stack and commands. Configure the
> installed suite, confirm model preferences, and report missing prerequisites. Stop after setup.

`setup-workflow` records project tools and model preferences in the installed
project copy. Run it again when those settings need to change, rather than before every Task.

Names such as `agent:implementer` identify responsibilities, not models.
Use `setup-workflow` for recorded models and reasoning effort. Only the
roles needed by the current work should run.

### How to invoke a skill

Use your agent's supported skill invocation, or ask it to use a named skill. For example:

> Use workflow. Help me add search to this application. Stop before coding.

Use the named skill through your harness's native loading mechanism. Codex and Pi load discovered
skill instructions by reading their entrypoints. Claude Code and OpenCode expose skill tools.
If a required skill cannot be discovered or loaded, report that limitation.

Skills permit model invocation. Request one directly, or let Workflow invoke the relevant method.
Merely installing the suite does not mean every skill runs on every request.

Workflow remains active until you exit it. Describe subsequent requests normally; you need not
repeat its name on every turn. It chooses the relevant workflow and preserves your authorization.

## 2. Learn the five distinctions

| Record            | Question it answers                                                 |
|-------------------|---------------------------------------------------------------------|
| Plan Outcomes     | What must work for the user?                                        |
| Plan Decisions    | Which approach did we choose, and why?                              |
| Plan Verification | What observations establish that the Outcomes work correctly?       |
| Spec Requirements | What behavior must this module provide?                             |
| Spec Invariants   | What properties establish correctness at the module or owner scope? |

Tests and other executable checks supply evidence for Verification and Invariants. Declaring a
check does not establish a pass. A working test driver can report a product failure correctly.

Tasks assign bounded work, acceptance, and dependencies. They also retain actual run evidence.
One Task can affect multiple Specs; one Spec can support multiple Tasks.

Plans live in `workflow/plans/`; Tasks live in `workflow/tasks/`. Specs follow project placement.
The CLI maintains `workflow/spec.index`, with paths relative to the project root.
Specs hold behavioral correctness contracts. Optional implementation notes remain distinct from
normative guarantees; private representations are binding only when agreed constraints.
Routine implementation details stay in code.

## 3. Take one small feature through the flow

Choose one consumer path you can exercise. Use these as separate conversation turns:

1. **Develop a Plan.**
   > Use workflow to plan adding search. Investigate the application and clarify product
   > choices. Define Verification targets. Stop before coding.
2. **Approve the Plan and design the modules.**
   > I approve the Plan. Establish module Requirements, Invariants, and test obligations, then plan
   > the implementation to test feasibility. Record the contract and any useful optional design notes
   > in cohesive Specs. Flag changes needing my approval.
3. **Prepare Tasks.**
   > Convert the Plan and module designs into bounded Tasks with acceptance checks and dependencies.
   > Include work for missing verification tools. Report readiness and stop before coding.
4. **Authorize execution.**
   > Execute the first ready Task. Continue through implementation, required review, repairs, and
   > Verification. Record the evidence. Do not commit or publish.
5. **Review the result.**
   > Show which acceptance checks passed, what remains unverified, and the next ready Task.

Task creation needs no approval. You can combine steps 2 and 3 after approving the Plan:
“Design the affected modules and prepare Tasks.” The agent should honor that combined request.

Plans require approval before dependent work. Large behavioral Spec changes may need approval;
preserve any gate you agree on. Execution needs authorization. Checks and repairs continue within
that authorization. Unresolved product choices return to you.

Specify whether commits, PRs, merging, or deployment are included. Checked code alone does not
supply that authority. Say “pause” or “stop” to halt the work and request a recoverable checkpoint.

Small explanations, reviews, and runtime checks can be standalone. They do not require creating
Plans, Tasks, and Specs merely to perform the check.

## 4. Choose a skill for a bounded request

Use a direct skill when you know the job and want a limited result. Keep Workflow for work that
needs several methods or phases. The prompts below show scope; substitute your actual feature,
artifact, or Task.

### Prepare or execute work

| Skill          | Invoke when                        | Expected boundary                |
|----------------|------------------------------------|----------------------------------|
| `interview`     | Settle a goal or product choices.  | Plan for review.                 |
| `to-plan`      | Record settled understanding.      | Updated Plan.                    |
| `to-task`      | Split agreed work into slices.     | Tasks and readiness.             |
| `to-spec`      | Define module behavior.            | Behavioral contract and gaps.    |
| `execute-task` | Deliver an authorized, ready Task. | Code, checks, repairs, evidence. |

Example: “Use to-plan to record the decisions we just agreed on. Preserve unrelated content.”
Use planning to work out the answers; use to-plan to record them.

For bounded assignments, `execute-task` owns the patch and self-checks; `check-task` owns
acceptance checking; `check-spec` reviews the behavioral contract. `execute-task` composes
implementation and acceptance. `setup-workflow` returns recorded tools and model settings;
`setup-workflow` changes them.

### Understand existing work

| Skill           | Invoke when                                                      |
|-----------------|------------------------------------------------------------------|
| `explain-how`           | You want the mechanism, architecture, or runtime flow explained. |
| `explain-why`           | You want evidenced reasons for an existing decision.             |
| `explain-how`         | You want a paced explanation of a subsystem or change.           |
| `catch-up`        | You need to recover current context before resuming.             |
| `restate-goals` | You want a short understanding check before proceeding.          |

Example: “Use why to explain this caching decision from code, records, and history. Read-only.”

### Investigate, assess, or verify

| Skill                  | Invoke when                                                                  |
|------------------------|------------------------------------------------------------------------------|
| `change-impact`        | You need to locate a change, reuse existing code, or assess downstream risk. |
| `diagnose`             | A failure or supplied trace needs causal investigation.                      |
| `review`               | A diff needs independent findings against intent and contracts.              |
| `check-runtime` | You need evidence through the real CLI, UI, service, or library.             |

Example: “Use check-runtime to check this flow. Report observations; do not repair it.”

Review judges a change. Runtime Verification exercises behavior. A diagnosis alone does not
authorize repair, and a review alone does not authorize merging.

### Make design or performance choices

| Skill                 | Invoke when                                                                     |
|-----------------------|---------------------------------------------------------------------------------|
| `to-design`           | A consequential algorithm, state owner, or boundary needs a proposal or review. |
| `prototype`           | A bounded experiment can settle an uncertain technical or interaction choice.   |
| `performance`   | You need to find costs and make a bounded performance improvement.              |
| `hillclimb`           | You want repeated tuning toward an agreed measurable target and budget.         |
| `check-benchmark` | You need to judge whether a performance comparison is trustworthy.              |

Example: “Use performance to investigate this slow operation. Propose changes before editing.”
Design is optional when the existing shape is adequate. A proposed prototype should include its
question, time estimate, and recommendation before you choose to build it.

### Use specialized methods deliberately

| Skill          | Invoke when                                 | Avoid using it for     |
|----------------|---------------------------------------------|------------------------|
| `policy-delegation`  | Coordinate prepared, independent work.      | Small Tasks.           |
| `arena`        | Compare and combine independent candidates. | Routine attempts.      |
| `eval`         | Compare skill or prompt behavior in trials. | Code review.           |
| `reflect`      | Propose lessons from meaningful work.       | Automatic skill edits. |
| `issue-intake` | Intake from a named source and tracker.     | Unsolicited intake.    |

Arena produces and combines candidate artifacts. Eval assesses the guidance driving agent behavior.
Both need bounded work and consume more agent runs than one direct attempt.

### Narrow supporting procedures

You can invoke these directly, but usually the relevant method loads them when needed.

| Skill                    | Useful direct request                                                 |
|--------------------------|-----------------------------------------------------------------------|
| `policy-code-correctness`       | Review states, ownership, failure handling, or algorithm correctness. |
| `policy-code-composition`       | Review module boundaries, protocols, or dependency contracts.         |
| `performance` | Assess workloads, costs, and resource budgets.                        |
| `reflect`        | Derive a reusable mental model from a demonstrated lesson.            |
| `workflow-cli`           | Read or mechanically edit workflow records using supported syntax.    |

Correctness and composition procedures address implementation design. They are not mandatory
preplanning stages or extra sections to insert into behavioral Specs.

`reflect` captures explicit personal working preferences in a mode skill.
Despite its name, it does not mean “autonomously execute this project.”

## 5. Leave principles and policies in the background

These guide the agent's judgment. You usually do not invoke them as separate workflow steps.
Explicitly request one when you want that particular lens applied.

| Guidance                                                  | What it contributes                      |
|-----------------------------------------------------------|------------------------------------------|
| `principle-design-for-verification`, `policy-testing`               | Guarantees and meaningful checks.        |
| `principle-fix-root-causes`, `principle-fix-root-causes`                   | Causal repair and premise reassessment.  |
| `performance`, `principle-explain-measurements`, `principle-make-work-rerunnable` | Work, measurement, and tools.            |
| `policy-records`, `policy-delegation`              | Consistent commitments and bounded work. |
| `policy-writing`, `principle-enforce-with-structure`                  | Clear prose and durable enforcement.     |

A principle may change how the agent works without producing another file, meeting, or approval.
Do not run the entire catalogue in sequence. Ask for the outcome and endpoint you need.

## What a useful handback looks like

Expect the agent to return:

1. What changed or what it learned, with actual artifact paths.
2. Which checks ran, their observations, and the revision and conditions covered.
3. What failed, was blocked, or remains unverified.
4. The next useful action and any genuine decision needed from you.

Passing module checks does not establish a complete consumer journey. A finished verification tool
does not establish that its product passes. Limited coverage limits the evidence claim, not the
agreed Requirements.

Existing Plans and Specs should become more precise as work proceeds. Preserve their targets and
IDs; update executable links and procedures. When a defect escapes, strengthen the checks.
Changed agreed behavior needs your agreement; routine recipe maintenance does not.

For a missing skill, inspect installation and invocation. For missing capabilities or changed model
preferences, rerun focused setup. For unclear scope, use restate-goals or planning. For inherited
work, start with recall. See `Workflow's playbooks` for the
full workflow catalogue; those playbooks are selected by the mode, not separate skills to memorize.
