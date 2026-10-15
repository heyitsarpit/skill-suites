# Audit failure closure

When the V1 audit attempt rejects with `AuditFailure`, `handle` still returns the selected 201 as
its successful result and suppresses the reporting error as best effort. The policy permits one
audit attempt and no retry or middleware reentry for the reporting failure. The charge may already
be accepted, and no rollback is promised.

In the supplied Hono excerpt, `isError` allows an error-handler response to replace finalized
Context response state. An awaited `onError` rejection can escape to an outer handler catch if one
is awaiting it; the source does not provide global exactly-once routing or audit closure. The
required rejection, retained cause and response are fictional adaptation policy. No execution is
claimed.
