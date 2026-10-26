# Suite architecture and authoring outline

Status: current direction, 2026-10-16. Follow [AGENTS.md](../../AGENTS.md) for suite edits.
The earlier architecture below is retained as historical context, not current role requirements.

## Current rewrite contract

- Source skills live under `suites/workflow/` in the original Git repository.
  `suites/effect/` and `suites/engineering/` contain separately installable specialist copies.
  `archived/` is excluded by installing only selected suite directories.
  Installed skill names and the flat agent directory layout stay unchanged.

- Use named skills through each harness's native loading mechanism; owners select their references.
  Supporting skills retain Codex's `allow_implicit_invocation: false` policy; keep workflow automatic.
  Named dependency loading under that policy needs verification. Report missing loading capability.
- Applicable skill dependencies remain locally owned and required within the assigned phase.
  Review applicability as well as application; use coordination-policy for composition boundaries.
- setup-workflow writes installed workflow-configuration records; configuration lookup is read-only.
  implement-task, check-task, and check-spec own independently assigned bounded methods.

- Speedup, altitude, deepen, and range are standalone exploration methods. The reimagine
  playbook assigns four independent investigations and returns synthesized options to the user.

- `deepen` strengthens a task's methods and evidence.
  It returns a rewritten prompt. Planning, to-design, optimize-software, and design-for-performance
  reference it conditionally at technical decision points.
- Feature preparation proceeds approved Plan -> module design -> Tasks -> readiness -> execution.
  Standalone task drafting may precede module design. Return each
  preparation result and a recommended next action to the user. Honor explicit combined grants.
  Plans require user approval before dependent work; Task creation needs no approval. For large
  behavioral changes, identify whether Spec approval is needed before affected implementation.
- Tasks may be drafted before Specs. One Task may affect multiple modules; one module Spec may
  support multiple Tasks. Refine acceptance and readiness against the behavioral contracts.
- Outcomes state what must work; decisions record chosen approaches and rationale. Plan Verification
  targets
  define how to establish those outcomes. Spec invariants are the corresponding module correctness
  targets, derived from requirements. Tests and other executable checks supply evidence for targets.
- Refine targets as scope becomes concrete. Cover agreed outcomes and module guarantees, build
  missing checks as work, and strengthen checks when defects escape. Judge the integrated result
  against all required targets for the agreed scope; retain failures and unverified obligations.
- Plan Verification entries use stable IDs (`V1`, `V2`, and later IDs) with scenarios, pass
  conditions, and executable links.
  Specs allow both top-level and owner Invariants, with unique IDs across both placements.
  Results belong in Tasks.
- Specs contain requirements, invariants, tests, provenance, coverage, and unresolved obligations.
  to-spec owns behavioral contracts; to-design explores feasibility and missing decisions.
  Optional implementation notes may share the Spec but remain distinct from normative guarantees.
  Module design combines behavior, exploration, reconciliation, and review; code is not required.
  Routine implementation details stay in code.
- Individual skills are standalone methods and principles. Remove external playbook, conversation
  relay, and assigned record-writer machinery. Keep technical ownership and intrinsic independent
  judging, review, and repair steps. Links to useful skills remain allowed.
- Playbooks contain scenario progression, staffing, grants, and endpoints. Do not require an extra
  manager for each method or forbid direct use. Keep all 24 canonical playbooks.
- Authorized execution runs implementation, testing, required review, repair, integration,
  verification, and record updates without routine confirmation. Return genuine objective,
  constraint, or authority decisions to the user; continue unaffected authorized work.
- Offer a prototype with its question, estimated time, and recommendation. Build it only when chosen
  or otherwise explicitly authorized. Keep implementation design optional.
- Require writing for substantial prose authoring, including to-plan; scope mixed methods to their
  writing step. Do not require it for ordinary technical findings or status. Preserve
  design-for-verification, meaningful methods, examples, checks, exceptions, schema, and invocation
  settings. Required independent checks remain independent; planned checks are not passing evidence.
- Make surgical edits: change only passages needed for these decisions. Preserve wording and
  structure elsewhere. Work in batches of five, one writer per skill, with primary-agent review.
- Run suite/link and installation checks. Structural validation alone does not prove agent behavior.

## Historical architecture and research

The following is the prior outline. Where it conflicts with the current contract above, use the
current contract. Its mandatory role hierarchy and handoff rules no longer govern skill authorship.

## Building principles

1. **Write for a known reader.** Every instruction addresses its intended actor. Identify the reader
   before drafting. Do not switch from coordinator to author or checker silently.
2. **Disclose the minimum complete context.** Pass the information needed for the assignment and
   its proof. Keep unrelated workflows, references, and bulk evidence outside the worker's context.
3. **Resolve decisions at their owner.** Establish tools, authority, scope, and commitments
   upstream.
   Leaves use supplied facts; they do not repeat setup or reopen settled decisions routinely.
4. **Give each obligation one owner.** Link its full guidance. Keep brief reminders only where they
   change a decision or prevent a handoff error. A reference does not transfer responsibility.
5. **Keep composition conditional.** Instantiate only needed phases and roles. Required duties
   remain assigned; blocked evidence never becomes an omitted or passing gate.

Explicit, simple, and short applies to meaning, not only word count. Preserve non-obvious method
steps and operational invariants. Remove repeated precaution and routing prose, not necessary proof.

## Spec and implementation design split

`to-spec` owns behavior requirements, invariants, and public-boundary test obligations.
Keep provenance, unresolved questions, and coverage needed to interpret those contracts.
Do not require algorithms, internal models, composition flows, or target realization in Specs.
Keep externally observable ordering, failures, resource bounds, and lifetime guarantees behavioral.

`to-design` owns the extracted implementation design method. Use it when choosing or reviewing
representations, invariant enforcement, algorithms, boundaries, and target realization.
It returns a design assessment or proposal; it does not require a second design document.
Keep implementation details in code. Record only consequential rationale in existing Task prose
when assigned. Return changed behavioral guarantees to `to-spec`.

This split does not remove automatic routing or migrate existing project Specs.
Existing implementation descriptions remain preserved until a separately assigned migration.

## Guidance kinds

| Kind | Purpose | Current examples |
|---|---|---|
| Principle | Guide judgment across assignments | work-reduction, keep-intent-aligned |
| Procedure | Produce a bounded result | code-correctness, runtime-verification |
| Policy | Set working standards and constraints | writing, testing-policy |

Auto-mode names workflows. Assigned owners load relevant principles without a root catalogue.
Guidance kind does not determine disclosure layer, agent count, or permission.

## Disclosure hierarchy and agent tiers

Four skill levels describe what is disclosed:

| Level | Content | Reader |
|---|---|---|
| Entry | Auto-mode and independent direct capabilities | Conversation owner or direct caller |
| Playbook | Scenario phases, loops, handoffs, gates, endpoint | Delegated work-slice owner |
| Procedure | Bounded methods and composite subloops | Assigned phase worker or playbook owner |
| Guidance | Relevant principles, policies, and technical references | Owner applying them |

Three agent tiers describe who owns work: Workflow handles the human conversation and selects
workflows; a delegated playbook owner runs its slice; bounded workers perform its substantive
phases.
Principles are not execution phases. Applicable policies remain binding.
A worker can use several methods. A composite procedure does not create another manager by default.
Parents consume immediate assignment contracts and checked results, not all descendant methods.
Direct capabilities remain available outside a full workflow.

```mermaid
flowchart TD
    A[Auto-mode conversation owner] --> B[Delegated playbook owner]
    B --> C[Bounded author or executor]
    B --> D[Independent checker]
    C --> B
    D --> B
    B --> A
```

The playbook owner supplies actual upstream outputs, scope, authority, method, and return boundary.
Workers return artifacts and evidence. Checkers return snapshot-bound verdicts. Owners route
repairs, questions, stop signals, and records; they do not take over substantive work.

## Phase ownership and naming

Playbooks use names from workflow-configuration routing defaults.
Each owner receives bounded inputs, permitted work, outputs, and gates. Setup defines role/model
preferences. The coordinator binds needed phases to workers after the work is known.
Specialist methods contain no named staffing decisions. A coordinator reads the scenario playbook
and composite procedures; workers receive exact substantive references or sections.
Keep the 24 scenario playbooks. One phase may use several skills; compatible phases may reuse a
worker.

## Role ownership and voice

| Role | Owns | Does not silently perform |
|---|---|---|
| Coordinator | Dispatch, limits, dependencies, gate progression | Substantive artifact work |
| Author/executor | Assigned artifact and self-checks | Independent acceptance of its own work |
| Checker | Completeness, evidence, verdict | Product repairs or changed expectations |
| Integrator/synthesizer | Combine outputs and resolve conflicts | Independent self-approval |
| Record writer | Assigned record updates | Invent decisions, contracts, or completion |

Setup, diagnosis, delivery, explanation, and measurement are specialized assignments within these
roles. A lead reviewer is a checker producing a verdict, not merely a pipeline coordinator.
A Spec author can own requirements intake and document synthesis without being called coordinator.
Roles are responsibilities, not five mandatory managers or five fresh agents per unit.
Reuse compatible roles explicitly. Preserve required independence from the artifact's authors.

The coordinator can check receipt presence, assignment identity, and gate status.
Substantive adequacy belongs to the checker. The coordinator releases the next phase from a current
verdict; it does not rerun every check or override a technical failure to keep the queue moving.
Unresolved technical disagreements go to the assigned specialist or checker. Objective choices
outside the grant go to the human. Continue unaffected branches.

For multi-role procedures, name the role at each handoff. Use "you" only while the reader stays the
same. Do not replace every coordinator with an ambiguous "owner".
Keep coordinator orchestration separate from substantive role instructions. Reuse existing method
skills; put substantial role-specific instructions in references when that improves disclosure.
Do not create one file per role or a router that only redirects to another router.
Expected readers are instruction audiences, not filesystem access controls.

### Obvious top-level skills need no owner declaration

A conversational skill such as `/bro` addresses the current conversation agent directly.
It needs no owner field, role table, upstream setup, or artificial disclosure hierarchy.
A self-contained specialist method can also have one obvious reader.
Define role ownership explicitly when a skill delegates work, spans readers, controls shared writes,
judges another artifact, or depends on an upstream contract. Keep the voice correct without adding
ceremony to skills whose audience and responsibility are already clear.
The reader inventory below describes this suite's mixed architecture, not a required schema for
future skills. Apply progressive disclosure only where there is meaningful detail to defer.

## Target readers for the current procedures

This covers all 32 procedure packages. Mixed procedures use explicit role handoffs.
No new frontmatter fields or role-permission framework is proposed.

### Mode, setup, and coordination

| Skill | Intended reader and result |
|---|---|
| workflow | Conversation owner; select playbooks and consume owner results |
| setup-workflow | Setup owner; confirm intent, model preferences, and project tools |
| orchestrate | Coordinator; dispatch, monitor, route verdicts, and manage resource ownership |

### Procedures composing specialist work

| Skill | Intended readers and handoffs |
|---|---|
| to-spec | Behavior author records requirements/invariants/tests; checker judges coverage |
| to-design | Design owner combines correctness/composition findings; checker judges the shape |
| execute-task | Coordinator routes; designer resolves; coder builds; checker judges |
| arena | Coordinator dispatches; judge selects; integrator grafts; checker verifies |
| eval | Designer defines trials; coordinator dispatches; judge/checker evaluates |
| reflect | Coordinator dispatches; reviewers analyze; synthesizer proposes; assigned author edits |
| hillclimb | Author builds harness/proposes; executor changes; checker judges; writer records |
| how | Coordinator scopes; investigators trace; explainer synthesizes |
| why | Coordinator scopes; investigators collect rationale; synthesizer separates confidence |

These packages separate coordination from substantive work through explicit handoffs.
Do not add another coordinator solely because a method calls a helper.
Hillclimb assigns harness construction and sensitivity proof to the experiment author/executor.
Its record writer records every attempt; name compatible reuse rather than leaving either duty
with the coordinator.

### Bounded specialist methods

| Skill | Intended reader and result |
|---|---|
| automate-me | Mode author; explicit preferences and proposed personal conventions |
| benchmark-checklist | Measurement checker; evidence-backed comparison verdict |
| change-impact | Investigator; affected scope, reuse, risks, and pivotal facts |
| code-composition | Composition designer; boundaries, protocols, dependencies, and closure |
| code-correctness | Correctness designer; model, authority, invariants, operations, enforcement |
| derive-guidance | Learning analyst; missing understanding, mental model, proposed guidance |
| design-for-performance | Performance designer; workload, cost model, strategy, and budgets |
| diagnose | Investigator; reproduction and causal evidence or a next discriminating observation |
| issue-intake | Intake investigator triages; authorized delivery owner writes outcomes |
| optimize-software | Performance analyst; justified candidates for the requested next phase |
| planning | Assigned interviewer; bounded discussion and decisions/open choices |
| prototype | Experiment author; observations that settle an assigned empirical decision |
| recall | Context investigator; scoped prior decisions and current-state evidence |
| restate-goals | Conversation owner; short understanding check |
| review | Independent reviewers and checker lead; findings and revision-bound verdict |
| runtime-verification | Runtime operator; exercised paths and retained evidence |
| teach | Explainer; coherent understanding from established findings |
| to-plan | Plan writer; reconcile and record material decisions |
| to-task | Work designer/Task writer; bounded acceptance and genuine dependency graph |
| workflow-cli | Artifact writer; mechanical operations using supplied invocation |

### Principles and policies

The eight principle packages guide relevant authors and checkers: attack-the-premise,
build-the-lever, design-for-verification, encode-lessons-in-structure, explain-the-number,
fix-root-causes, keep-intent-aligned, and work-reduction.
Writing, testing-policy, and coordination-policy apply to their relevant surfaces. They do not
select another workflow.
Type discipline is disclosed through the assigned design and implementation guidance.

### References also have readers

Phase selection and the worker-brief template serve coordinators. Run-design serves a workflow
designer proposing phases to the coordinator. Pause/checkpoint
guidance includes coordinator control and assigned resource/record owners. Investigation templates
serve investigators or synthesizers. Realization and performance guides serve domain specialists.
Reference location does not imply a specialist reader; classify its actual responsibility.


## Direct entry and the conversation owner

Explicit procedure invocation remains supported without Workflow. The current conversation agent
binds the request to the intended role, supplied inputs, scope, and endpoint before the method runs.
For direct specialist work, it can act as that specialist; it is not labeled a pipeline coordinator.
In Workflow, it delegates the selected playbook to its work-slice owner.
Use narrow setup only for missing prerequisites. A direct artifact edit needs no full staffing
graph.
Keep a short prerequisite line and an actionable missing-input result in the leaf.
Do not copy bootstrap into every method or require the whole root mode for direct use.

Planning is an intent-stage assignment, not an execution leaf. An explicitly assigned interviewer
can own the bounded human conversation. Keep one active conversation owner.
Within Workflow, interviewers return question/recommendation rounds through their playbook owner.
Workflow relays them to the human and returns answers for recording; workers do not start a second
human conversation.
Record writers and execution specialists return unresolved product conflicts; they do not start
another interview or renegotiate settled choices.

## What setup must establish

Setup writes project lint/formatter commands into the installed suite's
workflow-configuration tool records. It owns commands and pass conditions; other
methods reference it.

Setup begins with known intent or one upfront question. It configures available project tools and
model preferences; it does not choose playbooks or generate a staffing graph.
Keep discovery inside the project unless the user supplies an external source. Install only
requested tooling. Return unavailable prerequisites instead of searching neighboring repositories.

Before a dependent phase starts, supply the exact CLI invocation, project root, relevant commands,
accessible methods, model assignments, scope/authority, runtime capabilities, and applicable limits.
Keep model preferences in the installed routing table and lint commands in its reference.
The selected playbook determines run-specific assignments and limits. Use a graph only when
requested
or program complexity warrants it. Link established facts from assignments; do not introduce
another manifest, task database, universal configuration schema, or unsupported harness setting.
A setup document states facts; it does not itself activate tools or workers.

Break the current bootstrap dependency: setup-workflow calls workflow-cli to discover its own
invocation. Move that discovery into setup. Use workflow-cli afterward for artifact mechanics.
Operational syntax help can remain a leaf lookup. Repeated runtime/launcher discovery should not.

## Prerequisites and established decisions

Keep a method's entry assumptions short. The assignment supplies their concrete values.
A leaf may assume supplied prerequisites until an observation contradicts them.
Establish facts at the earliest responsible layer, not every possible project decision in setup.

| Established by | Downstream assignment receives |
|---|---|
| Setup owner | Validated tools, invocation, root, capabilities, models, and limits |
| Conversation/planning owner | Consumer outcome, decisions, constraints, unresolved human gates |
| Design owner/checker | Contracts, chosen shape, proof obligations, design verdict |
| Task/work designer | Scope, inputs, writes, acceptance, dependencies, endpoint |
| Runtime/evidence owner | Revision, conditions, evidence, verdict, validity limits |

Do not equate discovery with installation, a model assignment with a budget, or a planned check
with passing evidence. Do not make a supported setup assumption stronger than what was actually
established.

Example future workflow-cli entry:

> Use the supplied CLI invocation and project root. Read the target artifact, make the assigned
> mechanical edit, then format and validate it. Return the diff and diagnostics.

A failed invocation returns the failure to the caller/setup owner. It does not start bootstrap,
choose another runtime, or install tooling inside an artifact edit.

## Handoff contract

Use a short paragraph for a small assignment. Preserve these five obligations without mandating
an extra file or a rigid template:

1. Role, assigned playbook phase, permitted actions, write scope, and return boundary.
2. Accessible method/reference paths, relevant principles/policies, and applicable inlined rules.
3. Established inputs: project/tool settings, source artifacts, revisions, and upstream findings.
4. Acceptance, evidence requirements, dependency gates, and independence where required.
5. Budget, failure destination, returned artifact/verdict, and remaining unknowns.

Workflow coordinators read the selected playbook. Specialists read their assigned method and needed
references. They need the purpose of their phase, not the whole root or unrelated playbooks.
Carry actual instructions, not only principle names. Do not assume chat history or local paths are
available to every worker. Keep private eval criteria out of candidate-accessible context.

## Decisions, failures, and defensive language

Move decisions upward; keep observations local. A leaf reports a broken premise rather than
inventing a new objective or silently widening its authority.

| Issue | Responsible destination |
|---|---|
| Missing tool, unsupported model, delegation failure | Setup owner/coordinator |
| Missing grant or conflicting product commitment | Conversation owner/coordinator |
| Contract gap or invalid design assumption | Design owner and its checker |
| Product defect or failed operation | Assigned author/executor |
| Stale or insufficient proof | Assigned checker/runtime owner |

Retain operational invariants in the leaf that can violate them: stable IDs, preservation of
unrelated work, input boundaries, actual assertions, partial-write reconciliation, resource cleanup,
and revision-dependent evidence. These are execution rules, not generic defensive boilerplate.
Move repeated authority negotiation, platform discovery, and serial/no-delegation policy upward.
A leaf may name its prerequisite failure and return it without reproducing every recovery branch.
A checker never treats setup confidence as proof of current runtime identity or output correctness.

## Phase and artifact composition

Select phases from the outcome and valid evidence before selecting workers.
Pass settled inputs to consumers. Run their required gates before releasing dependent work.
An integrator or synthesizer creates the combined artifact; assign checks on that combined result.
A single-output task needs no integration phase. A cheap helper needs no dedicated coordinator.
Reuse current evidence within its scope; invalidate only the affected claims after change.

Plans own direction and decisions; Specs own consequential contracts; Tasks own bounded work and
execution evidence. Investigate disagreements before recording them as settled.
Record writers update only assigned artifacts. Checkers supply verdicts; coordinators route updates.
Keep substantial support in workflow/reference/ and packaged conditional methods in references/.
Returning to a caller is not recursively invoking its skill.

## Findings to resolve during implementation

| Current location | Issue | Proposed change |
|---|---|---|
| Setup/CLI | Leaf owns bootstrap | Establish invocation in setup |
| Mode/orchestrate | Coordinator checks/integrates | Assign substantive owners |
| to-spec | Coordinator authors and checks | Assign Spec author and checker |
| execute-task | Coordinator designs/judges | Separate designer, coder, checker, writer |
| Arena/Eval | Parent repeats specialist work | Assign judge, integrator, outcome checker |
| How/Why/Review/Reflect | Repeated fallback/parent work | Set execution mode upstream |
| Planning/records | Interview and writer roles blur | Name conversation owner; route conflicts |
| Runtime/diagnosis | Setup and readiness mix | Supply tools; retain live readiness checks |
| Delivery/intake | Coordinator and writer roles mix | Assign scope to delivery/topology owner |
| Graph/phase selection | Root substitutes for missing roles | Assign duties; keep reuse explicit |

The 23 playbooks need declared role ownership for each stage. Their current second-person voice
mixes pipeline actions with specialist work. Keep names and endpoints while changing those handoffs.
The principle packages need audience/context cleanup, not wholesale technical rewrites.
Domain references already disclose conditionally; preserve their substantive content.

## Lessons from the Poteto comparison

Poteto uses two disclosure patterns. Its poteto-agent wrapper tells ordinary code delegates to read
full poteto-mode. Routed investigations instead use focused role prompts. Architect candidates
receive a runner prompt but are also told to read the entire orchestration skill.
These are instruction conventions, not runtime proof that files were read or roles were isolated.

1. Adopt focused role prompts and standalone briefs. How/Why distinguish fact collection from
   explanation and synthesis; Swarm binds each result to a slice, evidence, and revision.
2. Adopt conditional program coordination and failure routing. Orchestrate assigns integration
   work, returns broken briefs upstream, and reconciles late results with the current frontier.
3. Do not copy full-mode inheritance into every worker. It exposes routing, authority, and other
   phases a bounded specialist does not need.
4. Do not assume Poteto universally separates coordinators and specialists. Ordinary Feature,
   Arena, and autopilot still combine design, judging, grafting, checking, or topology work.
5. Extend our setup contract deliberately. Poteto setup primarily resolves model seats and budget;
   it does not establish the CLI, domain commitments, or our Plan/Spec/Task handoffs for workers.

The source-defined examples are agents/poteto-agent.md,
skills/architect/references/runner-prompt.md,
and the How/Why/Swarm methods plus poteto-mode/playbooks/orchestrate.md in the vendored pstack.
Our own investigation prompts already use some of these narrow-reader patterns; preserve them.
Do not import fixed verification lanes, platform-specific tools, or another task store.

## Peer review changes incorporated

The GPT-6.1 Sol medium review identified four missing contracts: direct invocation, bounded planning
interviews, coordinator-facing references, and Hillclimb harness/record ownership. This outline now
names those readers and duties. The second review compared Poteto's actual instructions and warned
against treating it as a uniform disclosure or role-separation system.
The user's top-level-skill exception is explicit: obvious conversational readers need no owner
schema.
These reviews support an architectural proposal, not a claim that migrated behavior has been tested.

## Migration order

1. Establish this architecture and its coordination/disclosure policy in authoring guidance.
2. Repair setup outputs and the worker brief; define entry prerequisites before deleting fallback
   text.
3. Refactor to-spec, execute-task, orchestrate, arena, and eval into explicit role handoffs.
4. Align the root, all playbooks, record routing, references, and the generated role graph.
5. Run bounded behavior trials for setup reuse, delegation, gate failures, and cold-start recovery.

Do not shorten leaves before their prerequisites are supplied and their callers are migrated.
No new skill is required solely to document a role. Add a policy package only if runtime readers
need a canonical rule; this outline remains the internal authoring reference.
Keep existing kinds, explicit invocation settings, supported model assignments, and source paths
unless an agreed migration requires changing them.

## Distribution

Ship the full suite through the Skills CLI as editable project-local skills.
Keep sibling directories intact. Both agents use one project copy so setup edits remain shared.
Exclude root authoring instructions and development files from installed skills.
Run `scripts/check-install.py` before shipping; preserve project configuration when updating.
Installation checks do not prove agent execution. Keep real workflow trials separate.

## Review every suite change

- Can a fresh reader identify its role, settled inputs, allowed decisions, and returned result?
- Does each action belong at this layer, with one owner and an explicit failure destination?
- Does each link specify what to read/apply without granting another phase or loading unrelated
  work?
- Do authors, checkers, integration owners, and record writers retain their correct boundaries?
- Do realistic trials confirm the handoffs, omissions, failure routing, and claimed evidence?

Check metadata, local links and anchors, changed-line widths, and applicable executable helpers.
Structural validation does not prove behavior. Test changes with ordinary tasks and inspect actual
artifacts and activity. Do not import another suite's platform mechanics or universal role counts.

## Audit scope and limits

The pre-migration inventory had 41 packages: 31 procedures, 8 principles, and 2 policies.
The disclosure/ownership survey screened those entrypoints, all 23 playbooks, and 49
reference documents for role, bootstrap, fallback, and handoff instructions.
Technical reference content was inspected where it affects these boundaries; this is not a fresh
review of every algorithm, API, or language recommendation.
Two read-only peer audits were requested after the initial draft: outline architecture and Poteto
comparison. No live integration actions or new behavior trials ran.
This section records the pre-migration audit. The migration adds coordination-policy, bringing the
inventory to 42 packages.
See the migration report in skill-inventory/evaluations/ownership-disclosure-migration.md for
current checks and trial limits. Historical audits do not establish the new behavior.

## Scenario migration slices

One playbook and its needed downstream edits per slice. Review, fix findings, then advance.
Reviewed means text/structure validation; runtime adherence remains unproved.

| Playbook | State |
|---|---|
| feature | reviewed |
| hillclimb | reviewed |
| perf-issue | reviewed |
| bug-fix | reviewed |
| refactoring | reviewed |
| investigation | reviewed |
| prototype | reviewed |
| runtime-forensics | reviewed |
| trace-forensics | reviewed |
| visual-parity | reviewed |
| multi-phase-plan | reviewed |
| orchestrate | reviewed |
| autonomous-run | reviewed |
| autopilot-full | reviewed |
| autopilot-stack | reviewed |
| opening-a-pr | reviewed |
| babysit | reviewed |
| shipping | reviewed |
| session-pickup | reviewed |
| pause-safely | reviewed |
| worktree-cleanup | reviewed |
| eval | reviewed |
| authoring-a-skill | reviewed |
