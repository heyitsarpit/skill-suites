# Case 032 v3 authoring handoff

Status: ready for independent review; not independently reviewed or frozen.

The public request and contract are byte-identical to v2. Both private answers now validate
`maxBytes` before consulting session state, return `InvalidRead` without session access, and check
sticky errors for valid reads. The par clears sticky state on reset. The near miss retains its sole
consequential defect: reset leaves the sticky terminal in place. Rubric, calibration, vectors,
provenance, source license, method pins, and all other packet files are unchanged.

The pinned Snappy `decode.go` and `LICENSE` hashes match provenance. Static inspection supports
the recorded block/stream boundary, reader reset fields, sticky error checks, and BSD-3-Clause
notice. Only static file, hash, packet guard, and column checks ran. No source code or product code,
probes, candidates, trials, independent review, or freeze ran.

- Case: `skills/evaluations/cases/versions/code-composition-frame-session-032/v3`
Snapshot: `skills/evaluations/reviews/code-composition-frame-session-032/versions/v3/snapshot.json`
- Case version: 3; rubric version: 1; fixture version: 1
- Case SHA-256: `dfe9a20d86a48beef7f2dfc04d3c51f4fb4efe9d5d6cbb9ec4e104604ec4e941`
- Snapshot SHA-256: `821a6f6b8b658d0a1889f9459bf1bb89505f313d3afc089cbfbaf6ba56838a91`

The exact packet guard passed (14 files, exact inventory and hashes, path separation, and matching
public/reference requests):

```sh
python3 evaluations/scripts/check-packet.py \
  evaluations/cases/versions/code-composition-frame-session-032/v3 \
  evaluations/reviews/code-composition-frame-session-032/versions/v3/snapshot.json
```

All v3 Markdown lines are at most 100 columns.
