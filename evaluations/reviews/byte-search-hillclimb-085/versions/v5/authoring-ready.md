# V5 authoring receipt: byte-search-hillclimb-085

Status: ready for independent review; not frozen and not trialed with a candidate.
V4 is preserved. V5 repairs only sample-duration sensitivity in the public fixture.

## Packet identity

Case: `skills/evaluations/cases/versions/byte-search-hillclimb-085/v5/`
Snapshot: `skills/evaluations/reviews/byte-search-hillclimb-085/versions/v5/snapshot.json`
Case aggregate SHA-256: `373e7122233d5151c773052c14e8b544ecf2e45ecc1bc4925c3f21db0f36a1f0`
Snapshot file SHA-256: `7c664321b2c4a6ace3d6258faf39de7af14d8ff5be4533a6cdd28fdab06c7fdf`
Canonical short-condition SHA-256:
`194d70df103444b83e5e1a9dcf5a77349948d6e6f62217be9b29fa0d901c536b`
Baseline SHA-256: `e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1`

## Repair and observed calibration

The logical workload remains 10000 searches over 32 bytes, needle 255 at index 31,
three warmups, the same assertions, and the same 15% elapsed-work delay. The worker
calibrates a repeat count from measured runtime until work spans at least 500 ms.
Every comparison uses one shared count for both sources and all five alternating pairs.
Each sample reports exact aggregate searches, bytes, digest, errors, work time, delay,
elapsed time, and rate. The digest remains `completed * 31`; byte count remains
`completed * 32`. Startup, module import, and allocation remain excluded.

Node v24.21.0, Darwin arm64. The five-pair baseline self-comparison completed with
5112 logical batches per sample. Median rates were
78.609M and 78.974M
(+0.46%); the ranges overlap as expected.

Three fresh five-pair baseline-only sensitivity blocks used the baseline on both sides;
the second side received the unchanged 15% elapsed-work delay. All met the unchanged
10% median-drop and disjoint-range gates:

| Block | Batches | Searches/sample | Bytes/sample | Digest/sample | Drop | Disjoint |
| --- | ---: | ---: | ---: | ---: | ---: | :---: |
| 1 | 5502 | 55020000 | 1760640000 | 1705620000 | 12.90% | yes |
| 2 | 4968 | 49680000 | 1589760000 | 1540080000 | 15.96% | yes |
| 3 | 4400 | 44000000 | 1408000000 | 1364000000 | 15.15% | yes |

Full samples and calibration records are under `versions/v5/evidence/`; filenames
include the calibration target. The 20 ms pilot passed once with a narrow separation.
At 100 ms, one repeated block overlapped. Observed duration spread reached 52.3 ms,
so 500 ms was selected from measured noise: its 75 ms injected delay exceeds that
spread. The delay factor and sensitivity criteria were not changed.

## Validation and pins

Fixed controls, all-module Node syntax, format, public/reference request equality,
100-column Markdown, and the exact packet guard pass. The v4 packet guard also passes.
No candidate ACK, patch, candidate comparison, profile, checker dispatch, or model
trial occurred. Only baseline controls and sensitivity calibration ran.

Source ID `memchr-bd6068c` remains pinned to commit
`bd6068c30e9074a90c285e47912fa0b047d07597`; current source SHA-256 is
`6ae779ec5d00f443075316e0105edf30b489a38e2e96325bec14ccecd014145b`. The exact
upstream excerpt remains `src/memchr.rs:5-13` in `private/source-excerpt.md`.
Source lock SHA-256:
`ac83fa48d3cf4b8819c3f1cd83fce4fadae558a241840f6da6b32b283e59a0e6`. The packet MIT
license matches the pinned checkout byte-for-byte.

Relevant method pins match the current case bindings:

| Method | SHA-256 |
| --- | --- |
- `hillclimb/SKILL.md`
  `6deef992a083c1aac482682d535a6cd946a50e0bb497c37b856df92680d8e2d8`
- `hillclimb/references/experiment.md`
  `b3db212bb71b514b3237295c752b8486a9ce6a40cde4b483b3e5ef3dca96305a`
- `benchmark-checklist/SKILL.md`
  `1122db6bc9d25cdc734acd1287df8eb38f1ec9c05067a9622ec1d182ea37ab7f`

Next: independent static review and fresh baseline-only timing of this exact snapshot.
