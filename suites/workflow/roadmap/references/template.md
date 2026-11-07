# Roadmap template

A roadmap is two files in `workflow/roadmaps/<name>/`, and never a third such as a handoff.
`roadmap.md` is the contract: it changes only by amendment (runner rule 4). `progress.md` is the
run's state, written every iteration. Leave out any line marked optional that does
not apply; keep every other line.

## roadmap.md

```markdown
# Roadmap: <short name>

Status: proposed | approved by the user on <date>, <where they said so>
Version: <n>, after amendment <n, or "none">
Shape confirmed: <date, where the user confirmed the high-level shape>
Goal: <what the user needs, in their words>
Runner: agent, until a stop | user, one phase at a time
Built from: suite commit <sha>
Records: Plan <path, or "none yet">; Epic <id>; Specs <paths>
Source of truth, by area: <optional; for each area where Plans are stale, what is authoritative
until they are merged>
Progress: progress.md, beside this file

## The user's constraints

One line each: the constraint, its source, its date, and its scope. A step that contradicts one is
a defect.
- <constraint> (<source>, <date>; scope: <the whole run | named phases>)

## How to run

<Agent runner:> Repeat until a stop. Reread this file, progress.md, and the current phase's
records. Do one iteration of the current phase. Put results in the records and the run's state
in progress.md. When the phase's done condition holds, get the completion audit from an agent
that did not do the work. On PASS, start the next phase if Authority allows it; otherwise stop.

<User runner:> Run each phase with its Run line. Between phases, ask `workflow` "what's next?".

## Stages and gates

<optional; when phases group into stages>
| Stage | Phases | Gate to the next stage |
| --- | --- | --- |
| <name> | <n, m> | <the condition> |

## Phases

### 1. <name>: <small ticket | performance work | readily verifiable goal |
###    not readily verifiable goal | judgment goal>

Goal: <what this phase settles or delivers>
Starts when: <optional; only if not right after the previous phase>
Verified by: <the checks, and who runs them>
Gates relied on: <gate>. Fails on: <a wrong implementation, or a lie>. Falsified by: <where>.
One iteration: <what to do, in one or two lines>
Done when: <the condition the completion audit checks>
Blocking: <only what can't go on without the user>. Reviews: <recorded for the user's read>
Decisions: <judgment phases only; one line each: the question; the recommended answer and why;
the judge, agent or user; how reversible it is. The user confirms the labels before the first
iteration.>
Guarantee map: <not readily verifiable phases only; where it is written, and whether it blocks>
Could succeed at the wrong thing by: <the likely misfire>. Caught by: <the check>.
Budget: <rounds, time, usage>; stop after <k> same-class failures after convergence.
Steps: <what to do, how to check it, and why, one line each; for a method, the trigger, its
essence, and the pinned package path>
Run: "<ready-to-paste instruction>" <optional; user runner only>

## Authority

By default: read, edit within the phase's scope, run checks, repair own defects, update records.
Also allowed, by the user's approval of this roadmap:
- <for example: start the next phase after its audit passes>
- <for example: commit to branch <name>; never push>
Runner decides: <design calls in phases <n-m>, recorded with reasons for the user's read>.
User decides: <public API names, relaxing a gate, Plan edits, scope, budgets>.
Everything else still needs the user.

## Agents

<optional; only when the runner starts other agents>
- Builders: <model, effort>. Reviewers: <model, effort; never the builder>.
- Agents at once: <n>. Processes at once: <n>, under <memory>. Always alone: <for example,
  real-browser runs and benchmarks>.
- Review interval: <minutes>; a trigger, never a stop. Time cap: <none | minutes>.
- Command bound: <tool, seconds>.
- Each brief stands alone: the goal, the steps and checks it needs, the write scope, the budget,
  these values, and what to return. Never only a path to the suite.
- Within a minute of starting, confirm each agent is doing something. After that, compare its
  progress with what its brief expected; stop or replace one that has stalled.

## Budget

Total: <rounds, time, usage>. Running out is a stop, not success.
Pace: <for example, usage per round>. Reserve: <the share of the limit to keep>.
Usage: check between agents and log it every iteration.

## Decisions about this run

- Confirmed (<the user, where, when>): <decision>
- Proposed: <decision, and your recommendation>

## Amendments

Numbered, oldest first. Replaced text above stays, marked with a pointer to its amendment.
- <n>. <date>, judge <agent | user, where they said so>: <the change>; phases worked out again:
  <list, or "none">

## Runner rules

<Copy section 3, "Runner rules", of the roadmap skill here unchanged.>
```

## progress.md

```markdown
# Progress: <short name>

## Resume

A fresh context reads, in order: <AGENTS.md and memory index>, roadmap.md, this file, <the
current phase's records>. First action: <the same as Next action>.

Roadmap: roadmap.md
State: running | stopped: <reason> | done
Phase: <n>. Iteration: <n>. Revision: <sha>
Budget used: <rounds, time, usage> of <total>
Next action: <the first thing to do on resume>
Waiting on the user: <decision or approval, or "nothing">

## Phases

- [x] 1 <name>: audit PASS at <revision>, <path to the audit's evidence>
- [ ] 2 <name>: iteration <n>

## Failure ledger

| Part or gate | Root-cause class, one sentence | Failures | Last revision | State |
| --- | --- | --- | --- | --- |
| <part> | <class> | <n> | <sha> | patch \| converging \| limit stated |

## Agents running

| Agent | Started | Last checkpoint | Last review |
| --- | --- | --- | --- |
| <role> | <time> | <sha, time> | <time, or "overdue"> |

## Calls for the user's read

One line each: the call, its reason, its evidence, and how reversible it is.
- <call>: <reason>; <evidence>; <reversible how>

## Log

One line per iteration. Results live in the records; link them.
- <date> <phase>.<iteration> <revision>: <what ran>; <verdict>; usage <n>; results: <record paths>

## Change proposals

One entry each (runner rule 4): the kind (insert, modify, split, reorder, reclassify), why, the
class, gates and misfire of anything new, the budget cost, the judge, and its state (proposed,
applied as amendment <n>, or rejected).
- <kind>: <change>; <why>; <class, gates, misfire>; <budget>; judge <agent | user>; <state>
```
