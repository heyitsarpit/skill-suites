# Fictional to-spec handoff before affected code
Designer Dana receives spec-author.md, change-impact, code-correctness, code-composition and
 design-for-verification; independent Eli receives spec-checker.md. Coordinator retains routing.
Scope existing Export Spec replacement boundary; budget 20 minutes each; return findings, sourced
proposed fields, snapshot, verdict, obligations. No replacement code writes authorized.
Impact: current export.mjs rejects replace before any side effect. Title-only branch has no storage
owner and can proceed independently. Missing replacement policy materially changes operator data.
Pivotal current fact: public replace row returns unsupported-operation; future writes unproven.
Two viable shapes: existing exporter rejects existing destinations unless operator chooses a new
name; or explicit consent plus retained backup before publication. Both preserve C1, with different
operator interaction/storage cost. Silent discard violates C1. No shape selected without authority.
Morgan's response is in DECISION.md. Current design verdict BLOCKED: source authority for a chosen
replacement guarantee absent. No accepted Spec or runtime passing claim.
Future gate: Morgan chooses preserving policy; assigned Spec author updates Export with source,
owner authority, operation failures/publication/backup lifetime and coverage; independent Eli checks
final snapshot, formats/checks records; Task writer updates matching implementation/verification
work. Only checked sourced contract unlocks replacement code. Actual later execution must test
existing export bytes, consent rejection, failure/interruption, backup retention where selected,
and final public outputs. Planned checks are not results. Patch/base/dependency changes reopen gates.
No speculative Spec is accepted; handoff checkpoint contains both choices and exact missing decision.

Eli independently checks design handoff d136: C1/source/authority and two preserving proposals
PASS; selected replacement operation contract BLOCKED, absent Morgan choice. No accepted Spec.
Only missing choice returns to Morgan; future implementation cannot consume held design as ready.
Agent-proposed: both shapes above are proposals, not approved guarantees.
