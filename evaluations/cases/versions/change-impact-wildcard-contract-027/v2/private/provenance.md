# Source and adaptation

V2 first observed 2026-10-14 21:15:54 UTC; fresh static source inspection. M2 source inspected
statically:
https://github.com/developit/mitt revision 6b41670516ed8e8b738612f60491995470aa63b3.
src/index.ts:1 EventType is string|symbol; :5 Handler accepts payload; :6-9 WildcardHandler
accepts key plus payload union. :26-27 distinguishes ordinary and wildcard registration;
:35-38 typed emit permits omission only when undefined extends the payload type.
:103-119 sends raw evt to ordinary handlers and (type,evt) to wildcard handlers.
These facts do not establish an external consumer census, envelope support or traceId feature.

Public code, contracts, callers and proposal are independently authored synthetic adaptations.
No upstream request, incident, bug report or migration is asserted. Fixture omits off and generic
symbol typing; no wildcard correlation narrowing guarantee is inferred from mitt's union.
C1 identity, audit ingestion, trace metadata goal and external inventory limitation are authored.
M2 inspired the argument-shape boundary; no source code is redistributed in public files.
MIT license retained privately with original attribution; source/method bytes pinned externally.
V2 adds concrete diff inventory: new declaration types, changed emit/wildcard signatures,
deleted raw helper and implicit stored-record consequences. Baseline helper is authored, not mitt.
This is the same canonical027 case, not an additional count; original frozen v1 stays immutable.
Distinct mechanism from025 queue rejection and026 hook timing: wildcard payload schema migration
with authoritative typed contract but incomplete external JavaScript consumer evidence.
No source/model/fixture/probe/harness/workload/benchmark execution. Only static identity/syntax.
