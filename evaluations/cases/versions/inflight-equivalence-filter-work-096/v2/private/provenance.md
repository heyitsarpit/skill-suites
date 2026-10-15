# Provenance and adaptation

This version uses two pinned, licensed source excerpts as implementation context.

- G1: `groupcache-2c02b82`, Apache-2.0, commit
  `2c02b8208cf8c02a3e358cb1d9b60950647543fc`,
  `singleflight/singleflight.go:23-63`; exact file SHA-256
  `52545d8d1acb1288a8225eecc630156ae0e150d79b92178a45c44b11f977e803`.
- M1: `memchr-bd6068c`, MIT selected from MIT OR Unlicense, commit
  `bd6068c30e9074a90c285e47912fa0b047d07597`,
  `src/memmem/searcher.rs:965-978,981-992`; exact file SHA-256
  `da0581eabbd3a27127e578f4e178e519399b1dddba7856f5b1968d69f096efd5`.

The groupcache excerpt defines a string-keyed pending-call map, duplicates waiting for the same
value/error, and deletion after `wg.Done()`. This case independently specifies five-field semantic
equality and atomic retirement at publication. That is an explicit adaptation; it is not a claim
that upstream source is defective. The memchr excerpt shows a byte-search prefilter call and source
comment on candidate confirmation. It does not establish Task Lookup's filtering semantics.

The public contract supplies the lookup identity, loader effects, audit ownership, result ordering,
filter certainty, lifecycle, and all workload inputs. Every count, cost, memory allowance, and
latency capture is independently authored fiction for arithmetic only. No source tests,
implementation, benchmark, production run, or runtime correctness check was performed.
