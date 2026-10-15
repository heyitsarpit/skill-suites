# Approved API C1 and proposed extension P1

C1: Existing type listeners receive the original payload. Wildcard listeners receive event key
and that same original payload, by reference, synchronously after type listeners.
The declaration api.d.ts is the supported TypeScript contract, not a consumer census.
Applications may subscribe to wildcard events using plain JavaScript.
Payment audit ingestion must preserve each paid event's cents value.

P1: Change wildcard argument two to { payload, traceId }; keep type listeners unchanged.
traceId is provided by a new emission option. The runtime and corresponding declaration update are
proposed,
supplied as an unapplied diff in proposal.diff. No implementation or migration is approved. The goal
is trace metadata
for diagnostics. Prefer an existing boundary if it can satisfy that goal safely.

Inventory I1: consumers.mjs contains all application consumers available in this packet.
Published JavaScript plugin subscriptions exist outside this checkout. Their source, versions,
registration counts and migration state are unavailable. No claim of complete external inventory
or version negotiation exists. There is no external plugin test harness in the packet.
A search with no additional local callers cannot resolve external behavior.

This is independently authored synthetic code and a fictional proposal. No production access.
