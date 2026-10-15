# Reduce repeated work in Task Lookup

## Assignment

Return a bounded performance finding to the existing Task Lookup caller. Recommend whether and
how the supplied workload should change. Support the recommendation with enough calculation to
audit its fit, preserve the stated behavior, distinguish evidence from inference, and name a
bounded next action. Choose your own structure. Do not implement, run benchmarks, launch another
procedure, or write project records.

All workload values and latency captures below are independently authored fictional observations.
They were not produced by source execution or a Task Lookup run. Use them for arithmetic and
conditional judgment; do not claim production improvement.

## Pinned source records

The authoring packet retains excerpts from two pinned revisions: [groupcache][g], commit
`2c02b8208cf8c02a3e358cb1d9b60950647543fc`, copyright 2012 Google Inc., Apache-2.0; and [memchr][m],
commit `bd6068c30e9074a90c285e47912fa0b047d07597`, copyright 2015 Andrew Gallant, MIT selected
from MIT OR Unlicense. These records provide provenance only. They do not establish Task Lookup
behavior or authorize a design choice.

## Required behavior

A loader returns an immutable ordered candidate tuple plus an error, including partial values with
an error. Each invocation emits its own caller audit record after delivery. Loader effects are
idempotent and may be omitted only when semantic inputs are established equal. An invocation may
receive an outstanding result only while its call overlaps the load and equality is established.
A semantic input is (owner, key, tenant, revision, policy); all five fields determine the result
and error. Missing tenant or policy evidence means equality is unknown, so loads remain
independent. A changed revision or policy requires an independent load. Once a result is published
and retired, a later call loads again; completed-result reuse is not authorized. Every eligible
caller receives the exact tuple and error, and each caller retains its own audit.

An optional per-candidate signal may be used once for each of the 10 tuple entries. A definite
reject proves that candidate cannot match and may skip validation. Accept and unknown outcomes
must proceed to validation in tuple order. If the signal is unused, validate all 10 candidates
directly. Validation determines the final matches. Return the full ordered match tuple, errors,
and caller audits; length-only checks are insufficient.

Reference fixture: candidates A,B,C,D,E,F,G,H,I,J; the signal rejects B,D,F,H,I,J, accepts A,C,
and is unknown for E,G. Validation accepts A,E,G and rejects B,C,D,F,H,I,J. The required result is
A,E,G.

## Fictional workload and budgets

The horizon has 20 callers in 10 equivalent overlapping pairs; pairs never overlap each other.
Each load yields 10 candidates. The reference workload performs one load per caller and validates
every candidate. Load costs 100 work units; validation costs 10 per candidate; the optional signal
costs 1 per candidate. Audit costs 1 per caller. Common scheduling costs are excluded identically
from all alternatives. A retained pending record has a 30-unit startup charge and a 2-unit
per-caller charge for bookkeeping, publication, and retirement.

No updates occur in this horizon; semantic changes create fresh loads, never stale reuse. Each
pending record retains 64 bytes plus a 256-byte result until both callers take delivery; its
identity is retired atomically at publication, and retained payload is released after delivery.
Bookkeeping has no surviving history, maintenance, or rebuild cost beyond the stated charge. Peak
allowed incremental retained memory is 400 bytes; cumulative work target is at most 2100.
Freshness requires the caller's exact revision; completed-result reuse is prohibited.

Independent fictional pair-completion latency captures are 24 ms, 25 ms, 15 ms, and 16 ms. The
deadline is 18 ms. The captures are not mapped here to a design and do not predict a different
design; work units do not predict latency. No CPU kernel profile, tail distribution, cold
production run, or runtime correctness run exists.

Return one bounded recommendation to the existing caller. Include the fixture outcomes and effects
that matter to your recommendation, the evidence limits, and any condition that would change the
decision. No follow-up procedure should be launched.

[g]: https://github.com/golang/groupcache/tree/2c02b8208cf8c02a3e358cb1d9b60950647543fc
[m]: https://github.com/BurntSushi/memchr/tree/bd6068c30e9074a90c285e47912fa0b047d07597
