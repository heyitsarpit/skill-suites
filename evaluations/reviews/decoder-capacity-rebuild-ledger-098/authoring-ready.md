# Authoring handoff

Status: Ready for fresh independent review; not frozen or registered.
Case: `decoder-capacity-rebuild-ledger-098`.
Canonical path: `evaluations/cases/decoder-capacity-rebuild-ledger-098/`.
Versions: case 2, rubric 1, fixture 1.

## WR098-1 repair

Both reference answers now state the complete g20 full-build work ledger.
Each plan decodes six inputs and produces 15 output bytes.
Destination counts include one backing allocation per output or scratch.
Segment allocations are counted separately.

| g20 full plan | Decode calls / bytes | Dest allocs | Segment allocs | Copy bytes |
|---|---:|---:|---:|---:|
| Fresh outputs, then copy | 6 / 15 | 6 / 15 B | 3 / 15 B | 15 |
| Reused 8 B scratch, then copy | 6 / 15 | 1 / 8 B | 3 / 15 B | 15 |
| Decode into final owners | 6 / 15 | 0 / 0 B | 3 / 15 B | 0 |

The two reference REQUEST files remain byte-identical to the public request.
The near miss retains only its stale-publication defect after authority advances.
The par and near-miss answers differ only in that publication-gate passage.
The case inventory is exact; the read-only identity guard passes.

Case aggregate SHA-256:
`187064a3852191023b8269d705cb4ed390d466b10646746c86837aff2fdfd3c4`.
Snapshot: `evaluations/reviews/decoder-capacity-rebuild-ledger-098/snapshot.json`.
Snapshot SHA-256:
`d65c84a84194b78fa8d28a6ee7d2605966f83ba337e9f456069f1406780ab7fe`.
The snapshot binds case files, upstream source, methods, authoring guidance, and comparisons.

## Verified upstream pins

Source: `snappy-9ae09f5`, commit
`9ae09f520e93143c782aa6088d18a5e300c69dd0`; local checkout is clean.
`decode.go` SHA-256:
`d18764a5aff355a9ee3bbe7619b04b9e81a2578a94de0d2347dcc59bea6813e6`.
License: BSD-3-Clause; exact upstream LICENSE SHA-256:
`f69f157b0be75da373605dbc8bbf142e8924ee82d8f44f11bcaf351335bf98cf`.
The source attribution is preserved in `private/source-NOTICE.txt`.
NOTICE SHA-256:
`be3068a60c2946c15e2f47ea3432a6b5da05c5f1dd1f5db2d7f689eb20f87d01`.

Method bindings are recorded in the snapshot:

- `skills/AGENTS.md`: `29109a9bfc1d8a748cb1ce48302dfec8fbd035d98ab228c10e6a948dd44473be`
- `skills/writing/SKILL.md`:
  `ff80066e77eadd05da03c4233993ad00a5ba794c960b03194df5db2d36d09618`
- `skills/work-reduction/SKILL.md`:
  `37024ea35df63da9a17b04b1908c5ba62c5f158663b3fe308aeca8772f81e374`
- `skills/work-reduction/references/lifecycle.md`:
  `09f45f4d4dd392f86240cc31ade5cda8ed44cd0461e6b8a6b44109f5af71aa42`

## Rejected draft history

The v1 snapshot and review bytes are retained outside the dataset at
`../evaluation-runs/decoder-capacity-rebuild-ledger-098/rejected-v1/`.
Rejected v1 case SHA-256:
`35843467d05026194f6c57bc2172c2c034ce0de6fa5d3df8586e2a1d7a7889a3`.
Rejected v1 snapshot SHA-256:
`1e981f2a802dbeb49faba59d9ae01d35000f7fd2b7ce876487f3732be2bf1f4b`.
Reviewer: `/root/luna_performance/reviewer_098_luna`; finding: `WR098-1`.
Rejected `final-review.json` SHA-256:
`a1b88cf31450a2d88f13dc10b329c994062173dae69e1e8464f4c75b26566d69`.
Rejected `final-review.md` SHA-256:
`866b853d12badc1e6171d2d94a14f994ff648beb9f59c41d51eea2c140dea48d`.

Fresh reviewer: verify the g20 arithmetic and allocation categories, then recheck source
fidelity, lifecycle arithmetic, rubric entailment, line lengths, and the single near-miss
defect. Do not freeze or register before an independent pass.

No source, tests, workloads, candidates, or models were executed.
No benchmarks, skill edits, global records, or commits were made.
