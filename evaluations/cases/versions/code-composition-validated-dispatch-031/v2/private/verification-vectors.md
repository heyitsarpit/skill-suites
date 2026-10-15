# Proposed public checks

These are expected observations, not executed tests.

1. Invalid documentId, negative or fractional revision, and unsupported close reason each produce
   `InvalidEvent` before either validated phase runs.
2. A valid event with typed-first yields typed then audit; audit-first yields audit then typed.
   The default yields typed then audit. In each reached phase, every handler runs once unless an
   earlier callback throws; none is retried.
3. If a callback throws, its phase stops. Stop policy skips the other phase; continue policy runs
   it. Run this in both orders. Reports retain reached phases, the original cause and its phase in
   actual delivery order. Earlier callback effects remain.
4. Mutating the original ingress after notification begins does not change the validated values a
   callback observes. Type checking confirms key-specific typed payloads and that checking only
   wildcard kind does not narrow the union payload.
5. A handler added to a later phase is visible when that phase's snapshot starts; additions to a
   phase whose snapshot was already taken do not appear in that phase. Removing a validated
   subscription leaves a same-key raw subscription intact. Existing raw `emit` still snapshots
   and throws as described by current.ts.
