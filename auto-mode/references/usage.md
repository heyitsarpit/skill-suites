
# Suite usage and troubleshooting

Answer the question, give a prompt the user can send when useful, and link the file that owns the
answer. For a help question, do not start the work. For an action request, use the selected
procedure. Read that procedure before describing it; its instructions outrank this map.

## Find out what they need

Infer the need from the request and conversation. Ask one question only when it changes the answer.
Check loading, configured assignments, or verification support only when that state affects the
answer.

## Get set up

1. Use the selected harness's supported skill installation or discovery mechanism.
2. Run [setup-workflow](../../setup-workflow/SKILL.md) to check tools and map models to roles.
3. Start a real task with its goal and a check that can pass or fail.

Supporting skills are explicit-only. Setup and loading differ by harness; do not invent an
installation command, persistent mode, or universal invocation syntax.

## Start a task

Use [auto-mode](../SKILL.md) when the user wants work done but does not know which procedure fits.
State the goal and how to tell it is done. The router reads the matching procedure and runs its
steps. A direct question can use how, why, or teach without starting implementation.

## Pick a skill

Read the selected skill and give one example prompt. For instance: "Explain how checkout works in
this repository. Trace its entry point, state changes, and failure paths."

| Need                               | Start here                                                         |
|------------------------------------|--------------------------------------------------------------------|
| Setup or capability gaps           | [setup-workflow](../../setup-workflow/SKILL.md)                    |
| Shape the objective                | [planning](../../planning/SKILL.md)                                |
| Explain behavior or rationale      | [how](../../how/SKILL.md), [why](../../why/SKILL.md)               |
| Assess a proposed change           | [change-impact](../../change-impact/SKILL.md)                      |
| Record technical contracts         | [to-spec](../../to-spec/SKILL.md)                                  |
| Decompose work                     | [to-task](../../to-task/SKILL.md)                                  |
| Implement work                     | [execute-task](../../execute-task/SKILL.md)                        |
| Coordinate workers                 | [orchestrate](../../orchestrate/SKILL.md)                          |
| Compare candidates                 | [arena](../../arena/SKILL.md)                                      |
| Create or audit a verifier         | Read the verification procedures below.                            |
| Tune a measured target             | [hillclimb](../../hillclimb/SKILL.md)                              |
| Review a change                    | [review](../../review/SKILL.md), currently draft                   |
| Recover or learn                   | [recall](../../recall/SKILL.md), [reflect](../../reflect/SKILL.md) |
| Prevent recurring project mistakes | [recurring defects](recurring-defects.md)                          |

For direct checks or stale-recipe audits, use
[runtime verification](../../runtime-verification/SKILL.md).
Reuse project harnesses; create no verifier skill or Task merely to check behavior.
Read frontmatter for skills not listed here.

## Explain close calls

- How explains current behavior; why finds rationale; change-impact assesses reuse and consequences.
- Orchestrate covers slices or races; arena gives candidates the same brief and synthesizes one
  result.
- Test policy judges checks; runtime verification covers setup, driving, cleanup, and stale recipes.
- Plans own direction, Specs own contracts, and Tasks own bounded work and evidence.
  [keep-intent-aligned](../../keep-intent-aligned/SKILL.md) owns material reconciliation.

## Fix a run that went wrong

| Symptom                          | Inspect or do                                                     |
|----------------------------------|-------------------------------------------------------------------|
| A skill did not load             | Check actual discovery and its explicit-only invocation settings. |
| Model choices had no effect      | Check saved assignments and when this harness applies changes.    |
| Workers overwrote each other     | Assign separate writes and recheck the integration revision.      |
| A verification recipe failed     | Compare the command, intended result, and observed behavior.      |
| A green build was called success | Ask for the exercised user path, result, and side effects.        |

## Make the suite your own

Use [recall](../../recall/SKILL.md) to recover work and [reflect](../../reflect/SKILL.md) to
evaluate lessons. Use [create-skill](../../create-skill/SKILL.md) to turn learning into a mental
model and proposed guidance. Keep supporting project documents in workflow/reference/ or existing
locations; link them from their owning records. Packaged skill references/ folders hold procedure
guidance.

## Reply

Lead with the answer. Give at most one example prompt and the owning file link. Report unavailable
capabilities and draft review coverage instead of inventing supported behavior.
