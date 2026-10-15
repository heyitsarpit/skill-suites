# Source and method binding

The source registry binds `memchr-bd6068c` to BurntSushi/memchr commit
`bd6068c30e9074a90c285e47912fa0b047d07597`. The local Git HEAD matches that revision. The
upstream `src/memchr.rs` SHA-256 is
`6ae779ec5d00f443075316e0105edf30b489a38e2e96325bec14ccecd014145b`.

The public JavaScript helper is an original scalar adaptation; no upstream implementation code
was copied. Its actual loop and return values are in the supplied baseline. Upstream documentation
supports only the first-match and absence semantics recorded in `source-excerpt.md`; the public
task maps absence to `-1`. The synthetic workload and threshold are not upstream claims.

The selected MIT license is copied byte-for-byte from the source checkout's `LICENSE-MIT`.
Attribution is Andrew Gallant, copyright 2015, as recorded in the source registry. The
`source-NOTICE.txt` is a retained case provenance note copied from v3; it is not claimed to be an
upstream NOTICE file. MIT is selected from the upstream `MIT OR Unlicense` grant.

Method dependency: `hillclimb/SKILL.md`, `hillclimb/references/experiment.md`, and
`benchmark-checklist/SKILL.md`. This packet tests one author/executor submethod with a prepared
runner and separate checker. It does not test composite coordination, harness construction,
profiling, Task-ledger writing, or the full multi-condition hillclimb.

Source, identity, license, and arithmetic checks were performed. The v5 worker and fixed controls
were run for baseline-only sensitivity calibration; no candidate change, candidate comparison,
profile, checker dispatch, or model trial occurred. Exact source and relevant method pins are in
the v5 authoring receipt.
