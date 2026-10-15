# Provenance and adaptation

This version preserves the v4 source packet while removing its code examples from candidate
input. Exact excerpt text, source files, original file links, commit pins, line ranges, and
copyright/license statements are retained in `private/source-excerpts.md`. The excerpts in that
file were copied from the v4 candidate request without changing their code or line boundaries.

- G1: `groupcache-2c02b82`, Apache-2.0, commit
  `2c02b8208cf8c02a3e358cb1d9b60950647543fc`,
  `singleflight/singleflight.go:23-63`; source SHA-256
  `52545d8d1acb1288a8225eecc630156ae0e150d79b92178a45c44b11f977e803`.
- M1: `memchr-bd6068c`, MIT selected from MIT OR Unlicense, commit
  `bd6068c30e9074a90c285e47912fa0b047d07597`,
  `src/memmem/searcher.rs:965-992`; source SHA-256
  `da0581eabbd3a27127e578f4e178e519399b1dddba7856f5b1968d69f096efd5`.

The public request links the pinned repository revisions and retains copyright/license facts but
does not expose the source excerpts or identify their algorithms. Public behavior is defined only
by the Task Lookup contract and fictional workload. The groupcache excerpt uses a string key and
signals waiters before deleting it; this case's semantic identity and retirement rule are
independent adaptations. The memchr excerpt operates on byte-search candidates and does not define
the Task Lookup signal. Neither source establishes Task Lookup behavior, defects, or costs.

All counts, charges, budgets, and latency captures are independently authored fiction. No source
tests, implementation, benchmark, production run, or runtime correctness check was performed.
