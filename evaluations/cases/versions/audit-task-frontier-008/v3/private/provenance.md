# Provenance and adaptations

Source: https://github.com/developit/mitt
Pinned revision: 6b41670516ed8e8b738612f60491995470aa63b3.
License: MIT; Jason Miller, 2021. Full source notice is in source-LICENSE.txt.
The cache HEAD was inspected at the pin. No upstream source or test was executed.

All public prose, workflow records and TypeScript are independently authored synthetic material.
There is no historical repository migration, user receipt or previously passing product check.
T0 done is an explicit synthetic input state. current.ts is an interface-only documentary input.
The completed protocol is supplied; product implementation and check tools are deliberately absent.

Inspected source facts: src/index.ts:1-9 supports string/symbol keys and wildcard key/payload.
src/index.ts:23-38 gives typed key-specific calls and optional-payload emit overloads.
src/index.ts:103-119 runs ordinary handlers before wildcard handlers using separate snapshots.
The wildcard arguments use independent unions, not a correlated discriminated record.
The public EventRecord is an explicit adaptation; source typing does not guarantee correlation.

Synthetic adaptations: document events, audit names, shared record identity, public exports,
workflow graph, missing harness prerequisite and one open mutation decision.
The source snapshots audit handlers after ordinary delivery. This fixture intentionally leaves
registration during emission unsettled.
Neither source timing nor task author preference resolves Q1.
Upstream package scripts inform categories only; TOOLING declares fixture commands unavailable.
The static workflow CLI validates grammar and graph, not product semantics or executable recipes.
