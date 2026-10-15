# Provenance

Source https://github.com/BurntSushi/memchr at
bd6068c30e9074a90c285e47912fa0b047d07597. Static inspection UTC
2026-10-15T08:46:00Z; local checkout HEAD matches this pin.
`src/memmem/mod.rs` lines 53–57 document reusing a Finder for the same needle across
haystacks. Lines 641–643 document that FinderBuilder can disable heuristic prefilters.
The provided excerpt is exact and limited to those source facts.

The record-summary filter, candidate-set reuse, workload, records, costs, captures,
budgets and results are independently authored adaptations. They are not claims about
memchr internals or performed measurements. The source supports mechanism context only;
it does not establish any synthetic outcome or performance result.

The MIT license was copied from `evaluation-sources/memchr/LICENSE-MIT`; the public
excerpt includes the same license text. No source, model, workload or benchmark ran.
Only static source, packet, license, identity and arithmetic checks are in scope.
