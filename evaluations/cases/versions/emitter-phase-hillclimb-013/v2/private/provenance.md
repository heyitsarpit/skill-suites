# Provenance and adaptation

Source: https://github.com/developit/mitt
Pinned revision: 6b41670516ed8e8b738612f60491995470aa63b3.
Private cache: /Users/arpit/Developer/workflow/evaluation-sources/mitt.
Source `src/index.ts:66-90` appends/removes registrations.
Source `src/index.ts:103-119` copies ordinary handlers, invokes them, then fetches/copies wildcards.
Source `test/index_test.ts:165-201` asserts payload and wildcard key/payload delivery.
Mutation consequences follow from static control flow; no upstream implementation was executed.

Public code is independently authored JavaScript, with new names, loops, checks and harness.
It adapts the source's two-phase snapshots, duplicate first-match removal and synchronous
exceptions. Unknown removal is a no-op in both: upstream indexOf returns -1, unsigned
conversion produces 4294967295, and splice clamps that start to the list length. Omitted-handler
removal sets an empty list in both. It omits exposed handler-map access, TypeScript types and
direct '*' dispatch.
Fixture throughput, workload, target, budgets and Task are synthetic task adaptations.
No upstream benchmark, speed result or product incident is asserted.
Private source license and notice retain source attribution for the adapted semantics.

Present authoring permits only source/identity/syntax/interface inspection.
No benchmark, candidate implementation trial, model evaluation or source application was run.
The reference answers are explicitly fictional complete records for static calibration.
They cannot prove current capability performance, actual checking or candidate skill adherence.
Future observed-activity judging requires real authorized runs and independent receipts.

Source setup lint is unconfigured and blocked; this synthetic case explicitly supplies its own
Node syntax lint and whitespace-format gate. These are narrow fixture adaptations, not claims
that upstream or suite lint passed. Runner seed commit is preparation, not a candidate commit.
