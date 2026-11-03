# Roadmap template

A roadmap is two files in `workflow/roadmaps/<name>/`. The owner approves and changes
`roadmap.md`. The runner writes only `progress.md`. Leave out any line marked optional that does
not apply; keep every other line.

## roadmap.md

```markdown
# Roadmap: <short name>

Status: proposed | approved by the owner on <date>, <where they said so>
Goal: <what the owner needs, in their words>
Runner: agent, until a stop | owner, one phase at a time
Built from: suite commit <sha>
Records: Plan <path, or "none yet">; Epic <id>; Specs <paths>
Progress: progress.md, beside this file

## How to run

<Agent runner:> Repeat until a stop. Reread this file, progress.md, and the current phase's
records. Do one iteration of the current phase. Put results in the records and the run's state
in progress.md. When the phase's done condition holds, get the completion audit from an agent
that did not do the work. On PASS, start the next phase if Authority allows it; otherwise stop.

<Owner runner:> Run each phase with its Run line. Between phases, ask `workflow` "what's next?".
a
## Phases

### 1. <name>: <small ticket | performance work | readily verifiable goal |
###    not readily verifiable goal | not verifiable goal>

Goal: <what this phase settles or delivers>
Starts when: <optional; only if not right after the previous phase>
Verified by: <the checks, and who runs them>
One iteration: <what to do, in one or two lines>
Done when: <the condition the completion audit checks>
Stops for the owner: <when>
Could succeed at the wrong thing by: <the likely misfire>. Caught by: <the check>.
Budget: <rounds, time, usage>
Steps: <what to do, how to check it, and why, one line each; the runner reads nothing else>
Run: "<ready-to-paste instruction>" <optional; owner runner only>

## Authority

By default: read, edit within the phase's scope, run checks, repair own defects, update records.
Also allowed, by the owner's approval of this roadmap:
- <for example: start the next phase after its audit passes>
- <for example: commit to branch <name>; never push>
Everything else still needs the owner.

## Agents

<optional; only when the runner starts other agents>
- Builders: <model, effort>. Reviewers: <model, effort; never the builder>.
- At most <n> agents at once. Time cap per agent: <minutes>; at the cap, a reviewer checks a
  committed checkpoint while the builder keeps going.
- Each brief stands alone: the goal, the steps and checks it needs copied from this roadmap, the
  write scope, the budget, and what to return. Never only a path to the suite.
- Within a minute of starting, confirm each agent is doing something. After that, compare its
  progress with what its brief expected; stop or replace one that has stalled.

## Budget

Total: <rounds, time, usage>. Running out is a stop, not success.
Pace: <for example, usage per round, and the share of the limit to keep in reserve>

## Decisions about this run

- Confirmed (<owner, where, when>): <decision>
- Proposed: <decision, and your recommendation>

## Runner rules

<Copy section 3, "Runner rules", of the roadmap skill here unchanged.>
```

## progress.md

```markdown
# Progress: <short name>

Roadmap: roadmap.md
State: running | stopped: <reason> | done
Phase: <n>. Iteration: <n>. Revision: <sha>
Budget used: <rounds, time, usage> of <total>
Next action: <the first thing to do on resume>
Waiting on the owner: <decision or approval, or "nothing">

## Phases

- [x] 1 <name>: audit PASS at <revision>, <path to the audit's evidence>
- [ ] 2 <name>: iteration <n>

## Log

One line per iteration. Results live in the records; link them.
- <date> <phase>.<iteration> <revision>: <what ran>; <verdict>; results: <record paths>

## Proposed changes to the roadmap

<optional; written when the runner stops because the roadmap looks wrong>
- <what is wrong, the evidence, the change you propose>
```
