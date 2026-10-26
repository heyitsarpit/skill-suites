---
name: eval
description: >-
  Test whether a skill, playbook, or prompt change actually changes agent behavior: run small
  realistic trials across variants and both harnesses, judge from what agents did rather than what
  they said, and recommend adopt, revise, retain, or inconclusive. Use before promoting a guidance
  change or when doubting a package works.
metadata:
  kind: procedure
  applies:
    - principle-design-for-verification
    - principle-explain-measurements
    - principle-claim-only-what-you-checked
    - policy-delegation
---

# Eval

Run small, controlled trials and return evidence about the guidance under test. Never promote
guidance automatically.

## 1. Design the trial

- **Question:** the one behavior the change should produce, for example "workers read the skill
  they are handed" or "the playbook stops at its endpoint".
- **Variants:** the arms to compare, such as current versus proposed guidance, name versus path
  handoff, or two models. Change one thing between arms.
- **Tasks:** ordinary, realistic requests in a real or throwaway project. Keep binding
  requirements in the task prompt. Keep the answer key, the suspected defect, and the variant
  labels out of what the trial agent sees.
- **Harnesses and models:** Codex and Claude Code by default, with the models the user uses.
  Name them.
- **Counts and budget:** trials per arm, and limits per trial: read-only or write scope, tool-call
  cap, reply length. Prefer one cheap trial per arm first; add runs only where results disagree.
- **Criteria:** 3 to 6 gradeable criteria, each checked from activity or artifacts, never from the
  agent's own report. Record revisions and run identities.

Trial prompts use ordinary project names and state the stop boundary. A trial agent never sees
other candidates, scoring keys, the evaluation framing, or the variant labels. Define any
executable outcome checks before running.

Show the user the design (question, variants, tasks, criteria, counts, budget, and remaining
prerequisites, with revisions) before running trials.

Install the guidance under test the way users do, for example into a throwaway project's
`.agents/skills/` or `.claude/skills/`. Separate folders alone are not security isolation; state
any blinding limit before running.

## 2. Run and keep everything

Dispatch only the declared trials within budget. Keep every run's artifacts, final message, and
activity log, including failed, blocked, and missing runs.

- **Claude Code subagents:** inspect the subagent transcript's tool calls.
- **Codex:** run `codex exec --json ... < /dev/null` and inspect the command events. Close stdin:
  from a background shell, `codex exec` otherwise waits on stdin and never starts. Before a
  batch, confirm one run emits command events within a minute.

## 3. Judge

Judge each run against the criteria from its activity and artifacts: which files it read, which
commands it ran, what it produced. Read every output end to end and rerun the supplied checks,
using temporary outputs you own. Separate whether the output was good from whether the agent
followed the method under test. Return per-criterion results and missing checks for each run.

For consequential calls, use an independent judge that did not author any trial. Give it neutral
run labels and the criteria, withhold model and variant identity without removing evidence, and
use different models where available, disclosing same-family limits. Resolve disagreements
against the artifacts. Read the design, all results, and the evidence before recommending.

Before claiming a difference between arms, explain it: did every run actually do the task, does
the gap hold across trials and both harnesses, and could noise or a setup difference explain it?

## 4. Recommend

Return **adopt**, **revise**, **retain**, or **inconclusive**, with the variants, criteria,
counts, conditions, per-run results, failures, evidence locations, and limits.
One successful case proves only that case.

Recommend the next step without applying it. Record material findings in the owning records when
that is in scope. Keep the evidence until the user has seen it, then clean up only throwaway
resources you created.
