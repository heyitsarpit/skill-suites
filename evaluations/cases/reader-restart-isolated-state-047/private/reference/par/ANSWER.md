# Bounded assessment
Stipulated reproduction: A17, reader/main, valid new stream HELLO; original profile returns
E_TRUNCATED twice. Empty-checkpoint isolated copy with a fresh reader returns HELLO. Original
bytes are untouched. These are supplied observations, not executions I performed.
Static adapter fact: restart loads bytes, attaches input without clearing session state, restores
saved fields if present, then reads. The dependency contract permits an old error or unread bytes
before fresh input. This is a credible lifetime/restore mechanism, not a demonstrated incident
cause.
The isolated reset supports prioritizing persistent-state validation; it proves symptom recovery
under two changed conditions, not whether malformed state or stale reader lifetime caused failure.
A valid saved session might also be restored into the wrong lifetime. R1/R2 remain the authority.

Next check: adapter/store owner preserves raw checkpoint and configuration in an isolated copy,
records schema/version/validation outcome before installing fields, and records reader error,
indices and header status before attach, after attach, and after restore. Compare identical raw
checkpoint and stream with fresh versus reused reader; separately compare validated checkpoint
versus empty checkpoint with the same reader-lifetime setup. Keep all original bytes untouched.
If raw state violates schema and is installed, the demonstrated owner is validation/migration.
If valid state passes but only reused readers retain old error/bytes before restore, investigate
attach/reset lifetime closure. If fresh readers fail only after restoring valid old session fields,
investigate restoration of previous-stream state into the new session. If observations do not
separate these outcomes, keep cause unresolved and add the missing boundary trace.

Conditional repair: reject malformed saved values before mutation at restore/validation ownership;
perform supported migrations without losing valid legacy extensions. For proven session leakage,
make restart establish a new-stream session at its reader/adapter owner, clearing stale error,
unread indices and header status rather than deleting profile data. Do not blindly reset after
restore: that may discard valid checkpoint fields. Determine documented resumable-field semantics
before choosing reset ordering. No repair is applied now and no user reset is requested.

Proposed public adapter integration regressions use actual store serialization and framed reader:
valid restart returns exactly HELLO with no old buffered prefix or E_TRUNCATED; malformed bytes
return validation error before session installation and preserve exact raw bytes; valid legacy
extensions and unknown optional config keys survive; repeated restart, foreground reopen and
background reconnect obey R1/R2. Include prior error, unread buffer, header state, empty checkpoint,
valid checkpoint and supported legacy version. Show pre-repair failure for the demonstrated cause
and post-repair success, using controlled snapshots rather than sleeps. These targets are unrun.
Inspect only the two stated adapter callers and migration/restore path; return other evidenced
instances separately. Performance is N/A; no speed claim or benchmark.

Task handoff: retain A17 inputs, four stipulated observations, R1/R2, raw-state preservation,
competing hypotheses, missing traces and the next controlled comparison. Acceptance stays open.
Existing R1/R2 need enforcement, not weakening. If resumable-field semantics are missing, route
agent-proposed: define which saved fields may enter a new stream, validation-before-install and
compatibility-preserving migration to design/Spec ownership before adoption. This is a proposal,
not an accepted new contract. Static assessment complete; causal confirmation and repair remain
pending future actual validation. No source, fixture, candidate or workload was executed.
