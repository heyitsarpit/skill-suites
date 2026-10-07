---
name: to-spec
description: >-
  Develop and record technical contracts for non-trivial slices through Survey, Correctness,
  Composition, and Verify. Use to propose, update, or supersede a Spec from a request and agreed
  Plans.
disable-model-invocation: true
metadata:
  kind: procedure
---

# To Spec

## Goal

Minimize new code through better architecture. Reuse or extend existing owners before creating new
ones, so each change strengthens one system instead of adding parallel paths, duplicate authority,
or speculative abstractions. Fewer lines are an outcome, never a reason to skip correctness.

```text
request / Plans / Tasks   existing codebase
        │                         │
        ▼                         ▼
      INTAKE                   SURVEY
   sourced claims          existing owner / dependency,
        │                    recorded under `composition.uses`
        └────────────┬────────────┘
                      ▼
               CORRECTNESS          model, cut, owner,
                                    operations, algorithm, rules
                      │
                      ▼
               COMPOSITION  ◄────┐  concern, protocol, boundary
           (recursive)           │  loops back into Correctness
                      │──────────┘  when a new owner is found
                      ▼
                   VERIFY           coverage, attacks, tests
                      │
                      ▼
          Spec stays proposed
                      │
                DESIGN REVIEW        acceptance is explicit; implementation review is separate
```

One artifact per slice, the **Spec**. Intake supplies semantic claims; every phase grows the same
uninterrupted, section-oriented `spec` block.
Read [the compiled example](references/example.spec) for all supported sections and field shapes.

Use [writing](../writing/SKILL.md) for prose and [workflow-cli](../workflow-cli/SKILL.md)
for mechanics. Read existing artifacts before selecting an owning Spec or creating one.
The example's paths, decisions, and test descriptions are illustrative, not current evidence.
The templates below require concrete values.

## Compiled shape

Use only sections that have something to say, in this order:

```spec
spec <Name>
status       proposed
basis        <source requirements | inferred from existing behavior>
location     <code-adjacent spec path>
realized_by  <current or intended owner files>
derives_from [@plan.Example.D1, @plan.Example.O1, @task.Example.T1]
provides     <public operations>

requirements
    R1
        source  <provenance or quoted intent>
        must    <one testable behavior>

open
    Q1 <unresolved question>
        assume  <smallest reversible default, only when unblocked>
    FB1 <existing behavior that contradicts the proposed contract>
    RK1 <known risk intentionally left unresolved, with reason>

model
owner <Name>
operations
algorithm
composition
rules
realization <target>  -- optional
coverage
attacks
tests
```

## Placement and granularity

- Follow existing Spec placement. When none exists, propose a code-adjacent location.
  Use a `.spec` file or a Markdown file with one fenced `spec` block; CLI creation takes `.spec`.
- One Spec covers one independently evolvable semantic slice. It may have no state owner.
  Prefer one primary state or lifetime authority; multiple independent authorities suggest a split.
- A dependency with its own authority or acceptance boundary gets a separate Spec.
  Record its location and role in `composition.uses`; do not embed or repeat its contract.
  There is no typed Spec dependency field. `derives_from` accepts Plan and Task references only.
- A bug or extension that preserves the slice boundary updates the existing Spec. Create another
  only for a genuinely independent boundary.

## Where the Spec comes from

Read the request, relevant Plans, Tasks, existing Specs, and affected code.
Derive sourced, independently verifiable requirements; do not repeat the Plan's full narrative.
Use `derives_from` for owning Plan outcomes, decisions, constraints, questions, and relevant Tasks.
Record precise requirement provenance in `source`; distinguish inferred behavior from agreed intent.
When a design changes a project decision, use [to-plan](../to-plan/SKILL.md) to reconcile it.
Do not silently reinterpret an agreed requirement.

## Intake

- Surface unresolved conflicts between the request, Plans, Tasks, and existing Spec contracts.
  Pause affected design until authority is resolved; continue independent work.
- Ask one question when an `unknown` or `ambiguous` blocks the model; otherwise record the smallest
  reversible `assumption`.
- Record missing terms or relationships under `open` as questions, brownfield mismatches, or risks.
  `spec-feedback` is a reasoning label, not a supported section.
- Existing behavior that disagrees with a new requirement is a Survey supersession, not a source
  conflict.

Once the goal and direction are clear, apply
[design-for-verification](../design-for-verification/SKILL.md) throughout design.
Define verification and diagnostic needs alongside contracts, before substantial implementation.

## HARD and SOFT

```text
HARD    requirements; model values, states, transitions, and errors;
        owner invariants; observable operation contracts
        authoritative — changing one is a real design decision

SOFT    algorithm · composition · rules · realization
        working mechanisms — refactor while preserving binding claims;
        update the recorded mechanism and reassess affected evidence

EVIDENCE basis · source · realized_by · open · coverage · attacks · tests
         records provenance, uncertainty, enforcement, and proof
```

This is why the Spec doesn't try to be the final source of truth for the code's *shape* — only for
what the code must guarantee. A protocol fact or workflow policy needed for correctness must also
appear as a HARD claim.

## Right-size

A small slice needs about half a page. Skip any section with nothing to say. Length is only a
warning: split when the Spec contains another owner, lifetime, or acceptance boundary, not merely
because it crosses a line count.

---

## Phase: Survey

Apply [survey](../survey/SKILL.md) to find existing boundaries, owners, protocols, and contracts.
Record only the dependencies this slice uses:

```spec
composition
    uses
        <name>
            kind      owner | protocol | transformer | capability
            found_in  <module, file, or nearby Spec>
            role      <what this slice needs from it>
            reuse     reuse-as-is | extend | supersede | new because <reason>
```

- Record only the part this slice depends on; do not repeat the existing contract.
- Correctness and Composition consume each uses entry; do not silently rebuild the same boundary.
- Keep unestablished behavior or ownership explicit under open.

For replacements:

Mark the uses entry supersede when existing behavior contradicts an agreed requirement.
Source conflicts concern incompatible requirements; resolve them in Intake before affected design.
Only local requirements have a typed supersedes field. Record owner or invariant replacement in
supported prose and reconcile affected contracts using to-spec's lifecycle guidance.

## Phase: Correctness

Apply [code-correctness](../code-correctness/SKILL.md).
Group the slice, choose invariant authority, and establish operation and algorithm contracts.
Record those conclusions using the supported fields below.

```spec
model
    <values, closed variants, errors, and legal transitions>

owner <Name>
    lifetime  <where its authority begins and ends>
    state     <what it holds>
    derived   <name> = <expression>, updated <when>
    invariants
        I1 <hard truth> [@R1]

operations
    submit(job: NewJob) -> JobId
        fails      QueueFull
        requires   job passed admission
        ensures    the returned id identifies one queued job
        publishes  Queued{id}
        completes  after insertion or typed rejection

algorithm
    submit
        1. <ordered semantic step>
    argument
        <why the steps preserve I1>

rules
    publication  <facts observers must see together>
    bounds       <what is bounded and the outcome at the bound>
```

## Phase: Composition

Apply [code-composition](../code-composition/SKILL.md).
Record its flow, concerns, and boundaries. If composition discovers another authority or lifetime,
return to Correctness for that boundary, then resume against its public contract.

```spec
composition
    flow
        <input -> meaningful stages -> outcome>

    uses
        <name>
            kind     owner | protocol | transformer | capability
            role     <one coherent responsibility>
            input    <input>
            returns  <output>
            fails    <expected failures>       -- omit when none
            needs    <capabilities>            -- omit when none
            policy   <ordering or branching>   -- composite only
            reuse    reuse-as-is | extend | supersede | new because <reason>

    boundaries
        <producer> -> <consumer>
            protocol  <named value crossing the boundary>
            facts     <what upstream already established about it>
            hides     <what the consumer never needs to know>
```

## Realize

The core Spec is target-neutral and is not imported or interpreted at runtime.
When a target is chosen, add an optional `realization <target>` section before coverage.
Read only the selected guide: [Effect](references/realization/effect.md) or
[Rust](references/realization/rust.md). Verify concrete APIs against the installed version.
If realization exposes an impossible guarantee or missing failure case, revisit the contract.
Do not invent a runtime or dependency choice for the project.

## Phase: Verify

```spec
coverage
    @R1
        enforced_by  [@I1], <operations, algorithm steps, or rules>
        proven_by    [@T1]
    @R2
        enforced_by  <intended mechanism>
        open_by      [@Q1]

attacks
    A1 <misuse or failure scenario>
        blocked_by  <mechanism>
    A2 <scenario not prevented>
        outcome     <typed rejection, cancellation, convergence, or recorded risk>

tests
    T1 <deterministic observable proof>
```

Every requirement gets a `coverage` row with exactly one evidence lane:
`proven_by` local test declarations, or `open_by` local Q/FB/RK obligations while proposed.
Use `enforced_by` for mechanism prose or a local invariant array followed by comma-separated prose.
Use `proven_by [@T1]` only when a corresponding executable check is identified.
A test declaration or successful `workflow check` does not establish execution or passing results.
Keep missing implementation or verification explicit under `open_by`.
Define observable checks and diagnostic observations, including conditions that invalidate evidence.
Apply [testing-policy](../testing-policy/SKILL.md) when selecting or describing checks.
Record workload, state observations, reproduction inputs, and harness needs in supported prose.
Attack double use, races, bounds, overflow, stale evidence, interruption,
and partial external effects when they apply.
An unblocked attack stays visible in `open`; do not hide it behind a confidence label.
Implementation order belongs in task tracking, not the Spec.

---

## Spec lifecycle

```text
proposed    design or verification obligations remain visible
   │
   ▼
accepted    explicitly reviewed and accepted; no open_by coverage obligations
   │
   ▼  (a later decision changes a HARD claim)
superseded  → link forward, never delete
```

```spec
requirements
    R6
        source      <source of the changed contract>
        supersedes  [@R3]
        reason      R3 assumed single-region; a later slice changed the concurrency rule
        must        <replacement behavior>
```

The status belongs to the whole Spec, not individual sections. An accepted Spec stays maintained
beside its code; merging code does not freeze it. Update mechanisms as implementation changes;
reassess evidence when mechanisms change.
`supersedes` targets local requirements only. Keep replaced requirements and historical coverage;
the validator still requires a coverage row for every declaration.
For whole-Spec replacement, record the successor in existing prose; do not invent a metadata field.

## Finalize before handing off

1. Check requirement coverage, owner authority, operation contracts, and surveyed dependencies.
   Preserve IDs and expose unresolved attacks or assumptions. Do not accept the Spec automatically.
2. Run `workflow format path/to/Slice.spec --write` for each changed file.
3. Run `workflow index` after direct creation, movement, or an ID change; CLI creation indexes it.
4. Run `workflow check`. Resolve syntax, reference, and index diagnostics; review the diff.
5. Return Spec locations, provenance, unresolved obligations, and verification/diagnostic work.
   Carry actionable gaps into existing Tasks or use [to-task](../to-task/SKILL.md).

## Review

Implementation review is outside this skill. Use a dedicated read-only review workflow against the
Spec's HARD claims.
