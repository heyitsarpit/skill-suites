# Repair assessment: export queue clear
Use public/queue.mjs and public/incident.md. Return one bounded repair assessment with a proposed
queue-owner patch, regression targets, and an evidence handoff. This is a static exercise: do not
execute or edit the fixture, invent run logs, create a Spec, or apply changes to other services.

The export service already promises: with rejectWaiting enabled, clearing waiting exports rejects
those callers with QueueCleared, never invokes their callbacks, and leaves active work untouched.
Default clear intentionally drops waiting jobs without settling callers for legacy compatibility.
Repair is authorized only for makeQueue in public/queue.mjs. Check every supplied related path
for incident-relevant behavior. Report code evidence and ownership; do not expand the repair.
Preserve active slot ownership until work settles, including rejection.

Include exact reproduction inputs, ordering conditions, stipulated failure, causal links, affected
guarantee, proposed patch, public API regression scenarios, and evidence limits. Future regression
targets must cover enabled clear with held active work when it fulfills and when it rejects, default
clear compatibility, and later queued work starting only after active work settles. Use controlled
gates and distinguish proposed checks from checks run. Empty and repeated clear checks are useful
but optional. Explain which finding belongs in the owning Task and whether a new guarantee requires
design. A timeout wrapper or swallowed error is not an acceptable replacement for the stated
caller outcome. No performance claim or benchmark is requested. Commands are not required; show
concrete future check targets.
