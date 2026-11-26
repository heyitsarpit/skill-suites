---
name: policy-delegation
description: >-
  How to hand work to other agents: a lead on the strongest model owns sidecars on the cheapest,
  for coding and for reviews; briefs that stand alone with installed skill paths; write scopes
  that never overlap; results taken from evidence. Apply whenever a playbook, skill or loop
  delegates work to a subagent or another session.
metadata:
  kind: policy
  applies: [principle-claim-only-what-you-checked, policy-authority]
---

# Delegation

Do bounded work yourself when you can. Delegate when work benefits from parallel slices, an
independent check, or a capability you lack. A role label is not an agent: start a real one with
the agent harness's tools (the tool that runs agents, such as Claude Code, Antigravity or Codex).

A **lead** does the work that needs judgment. A **sidecar** does one bounded slice for the lead
that started it. The tier sets the model; the role sets what an agent may do:

- An **author** (a building lead) never accepts its own work.
- A **checker** never edits what it reviews, and never commits. A reviewing or auditing lead
  returns the verdict; a reviewer sidecar returns findings to its lead, never a verdict. Only a
  building lead commits.
- An **investigator** (a runner) collects evidence and changes no product code.
- A **delegator** (the orchestrator that runs a loop, or a lead running sidecars) starts, tracks
  and routes, never doing the substantive work it routes.

## Models

| Agent harness | Lead (build / review)  | Lead (requirements / audit) | Small fix re-review    | Review sidecar    | Sweep sidecar     | Harness notes                                                                                                                                                                     |
|---------------|------------------------|-----------------------------|------------------------|-------------------|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Claude Code   | Opus 5.5 (medium)      | Opus 5.5 (high)             | Opus 5.5 (low)         | Haiku (high)      | Haiku (medium)    | Pass `effort` on every agent                                                                                                                                                      |
| Antigravity   | Gemini 4 Neon (Medium) | Gemini 4 Neon (High)        | Gemini 4 Neon (Medium) | Gemini 4 Hydrogen | Gemini 4 Hydrogen | `invoke_subagent`: `pro` for leads (`EnableSubagentTools: true`), `flash` for review sidecars, `flash_lite` for sweeps (no per-call effort); `/swarm`: pin exact model and effort |
| Codex         | Sol (medium)           | Sol (high)                  | Sol (low)              | Luna (high)       | Luna (medium)     | `fork_turns: none`; pass reasoning effort on every agent                                                                                                                          |

Whoever delegates detects its agent harness and tells the user which pair it chose. Which wins,
in order: the user's explicit choice (in the request, or in an Epic's `instructions`); then the
harness pair for leads and sidecars, and the delegating session's model for every other role. With
neither pair available, use the strongest and the cheapest models the harness offers, and say so.

## Coding

The building lead writes every line it commits. Sidecars never write committed code: the cheapest
model picks patterns the lead then has to find and undo, and accepting a diff does not make it the
pattern wanted. Sidecars save the lead's time on evidence, reading and checking instead.

| Role                | Does                                                                                                                                                                                | Never                                                                         | Reports to                        |
|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|-----------------------------------|
| Building lead       | Plans the iteration, cuts bounded tasks, writes every committed line, re-runs every check itself, logs each sidecar result as accepted, changed or rejected with why, alone commits | Accepts a result on a sidecar's word                                          | Whoever started it, in one report |
| Runner sidecar      | Gates, searches, traces, timings; returns the failing lines with evidence                                                                                                           | Fixes anything                                                                | Its lead                          |
| Reviewer sidecar    | One diff against one rule, returning findings with file:line evidence; one on every change to a check, a test harness or a core runtime                                             | Gives a verdict or edits what it reviews                                      | Its lead                          |
| Locator sidecar     | For each rule or Invariant, the prior code, old tests and old mutants that bear on it, as file:line lists                                                                           | Edits anything                                                                | Its lead                          |
| Expectation sidecar | Expected results for named cases, drafted from the Spec as prose, each citing its rule, before the code exists                                                                      | Reads the code under test or runs it                                          | Its lead                          |
| Adversary sidecar   | A wrong runtime or mutant written from the Spec alone, in scratch, to test whether a check catches it                                                                               | Sees the check it attacks, or commits; a kept mutant is rewritten by the lead | Its lead                          |

## Reviews

| Angle                                                                                                                                         | Sidecars                                                                          | Returns                                                                     |
|-----------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| Correctness, one named angle each (for example soundness of each change, equivalence of a rewrite, concurrency and shared state, determinism) | One per angle                                                                     | Findings with file:line evidence                                            |
| Code quality                                                                                                                                  | Two, on different angles (for example style and idioms; types, comments and lint) | Findings with file:line evidence                                            |
| The builder's accepted, changed or rejected log                                                                                               | None: the reviewing lead checks it itself                                         | Whether results were rubber-stamped; all "accepted as is" is a warning sign |
| Research, one named question or source each                                                                                                   | One per angle, up to four                                                         | Findings with their sources                                                 |

Review sidecars are read-only, run no gates or benchmarks, and never give verdicts. The reviewing
lead verifies every finding itself and returns one combined report, naming the findings it used or
rejected and why.

## Every delegation

- **Up to 4 sidecars at once per lead,** using the model and effort from [Models](#models).
- **Sidecars report only to their lead,** so their raw findings stay out of the delegator's context.
- **Briefs stand alone.** Every agent starts with fresh context (in Codex, `fork_turns: none`: the
  new agent gets none of the parent's conversation; in Antigravity, `invoke_subagent` starts fresh
  and leads need `EnableSubagentTools: true` to run sidecars) and a brief by [Briefs](#briefs),
  with the installed `SKILL.md` paths it needs and their `metadata.applies`, resolved by the
  delegator.
- **Write scopes never overlap:** one owner per file, branch, runtime or Git operation; separate
  checkouts or disjoint paths for parallel writers, each committing with `git commit -- <paths>`
  (a plain `git commit` takes every staged path); a required independent check never by the
  author.
- **Consume results from evidence:** activity within a minute of starting; PASS, ISSUES or BLOCKED
  with changed paths, revision and checks run; re-run checks on the integrated version.
- **Missing evidence:** ask once, then record the gap in the owning Task.
- **No delegation available:** work serially, say so, and keep required independent checks open.
- **Route failures to their owner:** a defect to its author; a contract gap to the Spec or Plan
  owner; an evidence gap to the checker; a missing tool, an authority or objective conflict, or a
  product question to the user. Diagnose before retrying.

## Briefs

A brief opens with the goal in one sentence, then the context the agent lacks, in the order
skill:policy-writing#lead-with-a-point gives, each part only when it adds something:

- **Why now:** what is true now that makes the work needed.
- **Read first:** paths and links: input records, the Task and its phase, the installed copy's
  skill paths.
- **Risk:** risks, open questions, and the authority that applies.
- **Approach:** the approach, where it is settled.

It also states the write paths, the agent's role and model, the revision to work from, the
acceptance and checks, the budget, and what to return. It says: read every listed file first and
report any you could not read. A report leads with its bottom line: the verdict (PASS, ISSUES or BLOCKED) and
the one thing to act on first, then the evidence.

## Parallel slices

Run slices in parallel only on disjoint write paths or in separate checkouts; one lead integrates
them and runs the checks on the integrated result. Pilot one slice before scaling out. Account for
every attempt, and stop every agent you started.

## Pause

Each agent stops at a safe point, commits or notes its state, and records where to resume in the
owning Task's comments or an Epic note.

- **Rotate before the context runs out.** Replace a lead before its fourth compaction (the
  project may set another count): it finishes its step, commits and leaves a resume note (what
  is true, what is next, what is at risk); a fresh lead starts from the note.
- **Fresh eyes per stage.** The lead that writes a Task's requirements stops after their fix
  round; a fresh building lead takes the build and every later fix round. A fix round's review
  goes back, by message, to the lead that wrote the verdict, so it re-runs its own probes; a
  fresh reviewer starts only when that lead is gone or out of context, or for the re-review of a
  small fix round (skill:build-a-loop R30).
- **In a shared checkout, commit only your own paths:** `git commit -- <paths>`. A plain
  `git commit` takes every staged path, other agents' work included. Never stash.

Related: skill:build-a-loop R6, R7 and R43.
