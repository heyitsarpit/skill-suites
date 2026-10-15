# Source and method provenance

## Upstream source

Source: golang/snappy, https://github.com/golang/snappy.
Checkout: evaluation-sources/snappy.
Pinned HEAD: 9ae09f520e93143c782aa6088d18a5e300c69dd0.
The checkout was clean when inspected.

Pinned decode.go SHA-256:
d18764a5aff355a9ee3bbe7619b04b9e81a2578a94de0d2347dcc59bea6813e6.
Pinned LICENSE SHA-256:
f69f157b0be75da373605dbc8bbf142e8924ee82d8f44f11bcaf351335bf98cf.
The license is BSD-3-Clause. Its exact bytes are in public and private
source-LICENSE.txt.
The source copyright header is in source-NOTICE.txt and retained in the public excerpt.

The public excerpt reproduces decode.go lines 50-74, plus the file header at lines 1-3.
The source body reads the decoded length, uses dst when that length is no greater than
len(dst), otherwise allocates, then decodes the current source bytes. It returns nil
and an error on invalid input. The excerpt says source and destination must not overlap,
and that Decode supports blocks rather than framed streams.

No source code, test, workload, candidate, or model was executed.

## Fixture and adaptation

All records, outputs, generations, ownership rules, counters, and budgets are synthetic.
They are not Snappy bytes, traces, measurements, or upstream performance claims.
The excerpt is narrow source evidence; no repository or additional implementation is
included. The fixture remains a work-reduction decision task for an incremental builder.

The request and synthetic fixture text are CC0-1.0. That grant does not cover the
embedded Snappy excerpt or workflow method text. The full source license and attribution
are retained with this packet.

## Bound method and authoring bytes

The v3 source snapshot records these exact working-tree inputs:

- skills/AGENTS.md
- skills/writing/SKILL.md
- skills/work-reduction/SKILL.md
- skills/work-reduction/references/lifecycle.md
- skills/evaluations/README.md
- skills/evaluations/docs/authoring.md
- skills/evaluations/planning/source-problem-map.md
- skills/evaluations/scripts/check-packet.py

No skill, registry, coverage file, source lock, prior packet, review, or trial was changed.
No trial, implementation, source execution, test, or benchmark was run.
