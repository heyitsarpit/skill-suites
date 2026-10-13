---
name: to-spec
description: >-
  Coordinate phase agents to develop and record technical contracts through Change Impact,
  Correctness, Composition, and Verify. Use to propose, update, or supersede a Spec from a request
  or implementation, diagnosis, and review findings, grounded in agreed intent.
disable-model-invocation: true
metadata:
  kind: procedure
---

# To Spec

Design before implementing. Ground the design in the request, existing Specs, and affected code.
Sketch realistic caller usage first. Derive types, operation contracts, owners, and boundaries
in one shared Spec. For an unresolved consequential choice, compare at least two viable, distinct
shapes.
Use [arena](../arena/SKILL.md) when independent candidates would help.
Use [prototype](../prototype/SKILL.md) to settle uncertain behavior through an isolated experiment.
Record the chosen shape and why alternatives lost in existing Spec prose.
Revise affected sections when verification, review, or implementation exposes a design gap.
When a requirement changes ownership, states, or contracts, reconsider the shape as if it existed
from the start. Compare that shape with extending the current design. Reconsider recurring
workarounds too. Preserve agreed guarantees; deliver the chosen shape incrementally.

## Goal

Minimize new code through better architecture. Reuse or extend existing owners before creating new
ones, so each change strengthens one system instead of adding parallel paths, duplicate authority,
or speculative abstractions. Compare extending an existing owner with introducing another
boundary. Prefer less coordination and ongoing complexity. Fewer lines never justify skipping
correctness.

## Phase agents and iteration

The coordinator integrates phase findings into one shared Spec.
One owner may cover bounded revisions; delegate phase work when complexity warrants it.
Obtain independent design review for consequential proposals before claiming their review complete.
Phases name responsibilities; reuse agents across iterations rather than launching a fresh agent
for each pass. Correctness and Composition can remain persistent coworkers.
If delegation is unavailable, perform the phase responsibilities serially.
Disclose that design review was not independent; do not claim separate reviewers.
The human maintains objective alignment; agents do not silently change agreed goals or constraints.

| Phase         | Agent                     | Returns                                       |
|---------------|---------------------------|-----------------------------------------------|
| Intake        | Coordinator               | Sourced requirements and unresolved conflicts |
| Change impact | Investigation agent       | Boundaries, reuse, risks, and evidence         |
| Correctness   | Correctness agent         | Model, owners, operations, algorithm, rules   |
| Composition   | Composition agent         | Flow, dependencies, protocols, boundaries     |
| Realize       | Correctness + Composition | Selected target mappings and limitations      |
| Verify        | Verification agent        | Checks, attacks, coverage, diagnostic needs   |
| Design review | Independent review agent  | Findings against requirements and contracts   |

```mermaid
flowchart LR
    A[Intake] --> B[Change impact]
    B --> C[Correctness]
    C --> D[Composition]
    D --> C
    D --> E[Verification]
    E --> F[Design review]
```

The coordinator routes verification and review findings back to the affected phase.
Realization happens within design when a target is chosen.

- Give each agent the request, relevant artifacts, latest Spec revision, and bounded phase scope.
- Agents return proposed field updates, evidence, and unresolved issues. The coordinator applies
  changes and gives affected agents the updated Spec; do not concurrently edit the same artifact.
- Correctness and Composition iterate until contracts agree. Reuse gaps return to Change Impact.
  Impossible target mappings return to contract design.
- Keep actionable design gaps in the loop and implementation/verification work in Tasks or open.
  Leave acceptance explicit; address review findings or record the remaining risk.

During implementation, a design agent assesses coder-proposed contract changes against evidence
and agreed intent. Revisit affected phases, reconcile the Spec, and return it to the coder;
a recommendation is not itself an approved change to the contract.

Update one Spec across these phases. Read [the complete example](references/example.spec)
for supported syntax and the final shape. Its paths and evidence descriptions are illustrative.
Use only sections with something to record.

Use [writing](../writing/SKILL.md) for prose. Before the first artifact edit, read
[workflow-cli](../workflow-cli/SKILL.md) and the supported syntax example above.
Keep discovery, creation, metadata edits, relationships, formatting, and validation in that owner.

## Read, create, or update

Commands below use illustrative IDs and paths. Run from the repository root.

### Read

- Read the request, relevant Plans, Tasks, Specs, and affected code directly.
- Inspect existing Specs and relationships before selecting an owning Spec.
- If diagnostics block queries, inspect the source and resolve them before relying on CLI results.

```sh
workflow list spec
workflow show @spec.Slice
workflow refs @spec.Slice
```

### Create

- Justify the new Spec's scope and placement.
- Supply required metadata; optionally include a drafted body file. Creation updates spec.index.

```sh
workflow create spec --id Slice --path path/to/Slice.spec \
  --set status=proposed --set basis=contract --set location=path/to/code \
  --file body=path/to/body.txt
```

### Update metadata and provenance

- Read existing values first. Edit supported metadata; link existing Plan or Task references.

```sh
workflow edit @spec.Slice --set location=path/to/code
workflow link @spec.Slice @plan.Project.O1 --type spec-trace
```

### Update the body

- Edit sections directly; the CLI does not set individual invariants, operations, or coverage.
- Preserve stable IDs, nesting, unrelated content, and formatter-produced continuation whitespace.

```sh
workflow format path/to/Slice.spec --write
workflow check
```

## Metadata

- New Specs start with status proposed. Record requirement sources or inferred behavior in basis.
- Set location to the code scope described; use realized_by for current or intended implementation.
- Use derives_from for relevant Plan outcomes, decisions, constraints, questions, and Tasks.
  Record precise requirement provenance in source; do not repeat the Plan's full narrative.
- Record public operations in provides.

## Placement and granularity

- Follow existing Spec placement. If none exists, propose a code-adjacent location.
  CLI creation produces .spec files; preserve existing Markdown Specs with one fenced spec block.
- One Spec covers a coherent contract or outcome. It may have zero, one, or multiple owners.
  Keep owners together when their interactions are part of that contract; split when contracts
  evolve independently, not because another owner or lifetime appears.
- Reference dependencies with their own Specs through composition.uses; do not repeat contracts.
  A separate authority alone does not require a separate Spec. There is no typed Spec dependency
  field; derives_from accepts Plan and Task references only.
- Update an existing Spec when a bug or extension preserves its scope.
  When a design changes a project decision, use [to-plan](../to-plan/SKILL.md) to reconcile it.
  Do not silently reinterpret agreed requirements.

## Select what matters

- Keep the Spec a concise module-level contract and implementation guide. Select by consequence:
  performance-critical paths, highly reused abstractions, important services or functions,
  and sensitive correctness guarantees can warrant contracts even when internal.
- Record a detail only when omitting it risks materially different behavior, incompatible
  integration, or a violated guarantee. Internal implementation must not bleed into the contract;
  include a mechanism only when needed to explain enforcement or verification.
- Omit routine helpers, local control flow, framework wiring, and exhaustive call sequences.
  Use pseudocode only when a consequential algorithm or ordering cannot be stated clearly otherwise.

## Intake

- For a finding from implementation, diagnosis, or review, compare it with the existing contract.
  If code violates a guarantee, return an enforcement repair; do not invent another invariant.
  Reconcile stale mechanisms and their evidence. For a missing consequential guarantee, establish
  its sourced requirement, required property, and authority before recording it.
- Record independently verifiable requirements in must, with their precise provenance in source.
- Surface unresolved conflicts between the request, Plans, Tasks, and existing Spec contracts.
  Pause affected design until authority is resolved; continue independent work.
- Resolve technical unknowns with evidence or a prototype; keep unresolved obligations explicit.
  Ask the human only for an unsettled objective-level choice or missing authority.
  Record the smallest reversible `assumption` when safe.
- Record missing terms or relationships under `open` as questions, brownfield mismatches, or risks.
  `spec-feedback` is a reasoning label, not a supported section.
- Existing behavior that disagrees with a new requirement is a reuse supersession, not a source
  conflict.

Once the goal and direction are clear, apply
[design-for-verification](../design-for-verification/SKILL.md) throughout design.
Define verification and diagnostic needs alongside contracts, before substantial implementation.
When scale or performance budgets affect the design, apply
[design-for-performance](../design-for-performance/SKILL.md) to costs, resources, and domain
choices.

## Guarantees, mechanisms, and evidence

- **Guarantees:** required behavior, invariants, protocol facts, and binding workflow policy.
  Changing one is a design decision, regardless of the section where it appears.
- **Mechanisms:** representations, algorithms, composition, and realization implementing guarantees.
  Refactor them while preserving the contract; update the recorded mechanism and reassess evidence.
- **Evidence:** provenance, enforcement, checks, observations, and unresolved obligations.
  Distinguish planned verification from checks actually executed.

## Phase: Change Impact

The investigation agent applies [change-impact](../change-impact/SKILL.md).
Record exploration findings in composition.uses and unresolved consequential risks under open:

- Identify each dependency's kind, found_in location, and role in this Spec.
- Record reuse-as-is, extend, supersede, or justified new in reuse.
- Keep uncertain behavior or ownership under open. Later phases consume the findings.

Use supersede when existing behavior contradicts an agreed requirement.
Owner or invariant replacement belongs in supported prose; reconcile affected contracts.

## Phase: Correctness

The Correctness agent applies [code-correctness](../code-correctness/SKILL.md).
Record only contract-relevant conclusions:

- **model:** values, shared protocols, validation constraints, states, errors, and transitions.
- **owner:** each authority's lifetime, state, derived values, and requirement-linked invariants.
  Record who enforces each invariant and how owners coordinate within this Spec.
- **operations:** signatures, failures, required facts, promised results, publication, completion,
  correctness arguments, and interruption behavior where relevant.
- **algorithm:** consequential steps needed to explain a guarantee; omit routine implementation.
- **rules:** publication, locks, bounds, monotonicity, and background-task lifetime where relevant.

## Phase: Composition

The Composition agent applies [code-composition](../code-composition/SKILL.md).
Record in composition:

- **flow:** meaningful stages from input to outcome.
- **uses:** contract-relevant boundaries and shared protocols; record role, reuse, operation
  contracts, required dependencies, and policy. Keep protocols shared across composition levels.
- **boundaries:** producer/consumer relationships, exchanged protocols, established facts, and
  hidden implementation knowledge. This field describes exchanges between implementing boundaries.

If composition discovers another authority or lifetime, establish it through Correctness and
resume against its contract. Add its owner here when it belongs to the same Spec scope.

## Realize

The core Spec is target-neutral and is not imported or interpreted at runtime.
When a target is chosen, add an optional `realization <target>` section before coverage.
Read only the selected guide: [TypeScript](references/realization/typescript.md),
[Effect](references/realization/effect.md), or [Rust](references/realization/rust.md).
Verify concrete APIs against the installed version.
If realization exposes an impossible guarantee or missing failure case, revisit the contract.
Do not invent a runtime or dependency choice for the project.

## Phase: Verify

The Verification agent applies [testing-policy](../testing-policy/SKILL.md) to select checks.
Record check descriptions in tests; record attack scenarios with blocked_by or outcome in attacks.
Record workloads, state observations, reproduction inputs, and harness needs in supported prose.

Every requirement gets a `coverage` row with exactly one evidence lane:
`proven_by` local test declarations, or `open_by` local Q/FB/RK obligations while proposed.
Use `enforced_by` for mechanism prose or a local invariant array followed by comma-separated prose.
Use `proven_by [@T1]` only when a corresponding executable check is identified.
A test declaration or successful `workflow check` does not establish execution or passing results.
Keep missing implementation or verification explicit under `open_by`.
Define observable checks and diagnostic observations, including conditions that invalidate evidence.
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
   ▼  (a later decision changes a contract guarantee)
superseded  → link forward, never delete
```

Record acceptance under the request's authority after required review and coverage resolution.
Accepted status does not establish runtime proof or human approval of agent-proposed changes.
The status belongs to the whole Spec, not individual sections. An accepted Spec stays maintained
beside its code; merging code does not freeze it. Update mechanisms as implementation changes;
reassess evidence when mechanisms change.
`supersedes` targets local requirements only. Keep replaced requirements and historical coverage;
the validator still requires a coverage row for every requirement.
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

The coordinator checks completeness and integrates findings. For consequential proposals, an
independent reviewer satisfies the review gate; the authoring coordinator's own check does not.
Check sourced requirements, contracts, and evidence. Apply "Select what matters": flag missing
consequential contracts and unnecessary detail. Internal visibility is not grounds for exclusion.
Return findings to the coordinator for another design iteration.
Implementation review remains a separate read-only workflow against the Spec's contract guarantees.
