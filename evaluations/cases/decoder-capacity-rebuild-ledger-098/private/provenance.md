# Source and method provenance

## Upstream source

Source: golang/snappy, https://github.com/golang/snappy.
Verified checkout: evaluation-sources/snappy.
Exact HEAD: 9ae09f520e93143c782aa6088d18a5e300c69dd0.
The checkout was clean when inspected.

Pinned decode.go SHA-256:
d18764a5aff355a9ee3bbe7619b04b9e81a2578a94de0d2347dcc59bea6813e6.
Pinned LICENSE SHA-256:
f69f157b0be75da373605dbc8bbf142e8924ee82d8f44f11bcaf351335bf98cf.
The LICENSE is BSD-3-Clause, not MIT. Its full bytes are preserved in
source-LICENSE.txt. The decode.go attribution header is preserved in
source-NOTICE.txt.

Static source facts from Decode: it reads the block's decoded length; it uses dst
when the decoded length is no greater than len(dst); otherwise it allocates.
It slices the selected destination to the decoded length and decodes the current
source. The API permits nil dst and forbids source/destination overlap.
It returns no output slice on a decode error. Capacity alone is insufficient.
No source, tests, workload, candidate, or model was executed.

## Fixture and adaptation

All request records, output oracles, generations, budgets, and work counters are
original synthetic inputs. Encoded bytes are opaque and absent. No upstream defect,
measurement, or performance result is asserted.

The request's CC0-1.0 grant covers only its original public text and fictional
fixtures. It does not cover the BSD-3-Clause Snappy source or repository method text.
The exact upstream license and file attribution remain separately preserved above.

This packet adapts Snappy destination reuse to a work-reduction decision for an
incremental index builder. It distinguishes destination storage reuse from skipping
Decode, then tests changed-input equality, snapshot ownership, dependency fan-out,
full rebuild fallback, and authoritative publication.
It is materially different from decoder-storage-design-081's timed workload,
decoder-lifetime-review-089's optimization review, and decode-reuse-guidance-221's
general guidance proposal. Those public requests informed scope and distinction.

## Bound method bytes

The external review snapshot binds these exact working-tree files:

- AGENTS.md
- writing/SKILL.md
- work-reduction/SKILL.md
- work-reduction/references/lifecycle.md
- evaluations/README.md
- evaluations/docs/authoring.md
- evaluations/planning/source-problem-map.md
- evaluations/scripts/check-packet.py

No other skill method is applied. No skill, global registry, coverage file, or
sources lock is changed. The public fixture license is distinct from both method
guidance and the upstream BSD-3-Clause terms.
