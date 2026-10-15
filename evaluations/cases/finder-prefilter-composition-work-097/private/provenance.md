# Provenance

Source https://github.com/BurntSushi/memchr at bd6068c30e9074a90c285e47912fa0b047d07597.
Static inspection UTC 2026-10-15T02:07:39Z from actual clock, not environment date.
Source identity independently checked via git rev-parse HEAD. MIT license copied from LICENSE-MIT.
memmem/mod.rs:51-66 documents construction reuse for the same needle across haystacks (R2).
memmem/mod.rs:640-645 documents configurable heuristic prefilters (R3); 679-690 constructs
needle-bound searcher. These facts support mechanism selection, not synthetic numeric outcomes.
Public record-summary filter is independently authored, not a claim about internal memchr filters.
Candidate-set refinement/revision ownership independently adapts work-reduction.
No source, workload, model or benchmark execution. All captures/numbers are independently authored
fiction. Static arithmetic, identity, source and artifact checks only. Relevant method/handoff
entrypoints and lifecycle guidance read; exact method hashes are in method-pins.json.
