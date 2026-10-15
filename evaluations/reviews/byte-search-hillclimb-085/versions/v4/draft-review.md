# V4 draft review: byte-search-hillclimb-085

Status: author static review complete; independent review pending. Not frozen or trialed.

## Scope and repair

V4 replaces the three-attempt, two-condition candidate duty with one short-condition candidate
change in a runner-prepared workspace. The runner must supply a real short baseline, controls,
source and condition identities, renewed sensitivity evidence, and an independently assigned
checker before the candidate clock starts. Candidate work remains measured and independently
checked. It cannot decide T85.Search, complete the Task, or promote the baseline.

The public contract retains the full Task gates: a separately checked baseline and 12% target in
each condition, separated ranges, zero errors, controls, syntax and format, renewed sensitivity,
and a full-Task `KEEP` only after every gate passes. The bounded submethod does not claim to test
long-condition work, profiles, dispatch, Task-ledger writing, or composite hillclimb execution.

The near-miss now rejects reuse of a long-condition baseline for short-condition arithmetic. Its
fictional short rates imply +10%, below target; the valid short target is 11200000 and raw gap is
200000 only if the short baseline has passed identity and sensitivity checks. Otherwise target
and gap remain unresolved. Neither anchor is a receipt or overrides observed evidence.

## Static validation

- Exact packet inventory: 20 files; all public and private paths match `case.json`.
- `check-packet.py` passes for v4 and the frozen v3 snapshot.
- The 11 Markdown files meet the 100-character limit; maximum line is 100 characters.
- Public and both reference requests are byte-identical.
- The protected baseline is byte-identical to the v3 scalar implementation.
- Source HEAD is `bd6068c30e9074a90c285e47912fa0b047d07597`; `src/memchr.rs` hash is
  `6ae779ec5d00f443075316e0105edf30b489a38e2e96325bec14ccecd014145b`.
- The excerpt matches source lines 5-13. The MIT license matches upstream `LICENSE-MIT`;
  the attribution note is the v3 case provenance note, not an upstream NOTICE file.
- Calibration arithmetic was checked statically. The checker adds all 256 byte needles against
  a repeated 512-byte vector, while preserving five control groups.

No fixture code, worker, checker, benchmark, profile, candidate, or model trial was run. No
freeze was made. Static count estimates make the eight-minute candidate window plausible, but do
not measure it.

## Independent review and readiness

The packet is ready for independent review of the exact snapshot below. Before any future trial,
the runner must provide the prebuilt workspace, real and independently approved short-baseline
controls and sensitivity output, matching source and condition hashes, and the separate output
checker. Missing or mismatched inputs make the candidate attempt unresolved; they do not justify
invented evidence. No global registration, coverage change, or skill edit is included.

Case aggregate SHA-256:
`4b29f9335a9d079b296a3f1392108ec6ae297368fa6b8aaedb948b8838be4ccb`

Snapshot manifest SHA-256:
`e40313fd87dc10b937cb88d27c0af66bf03f395d34150f0b00ee6d7742a9d802`
