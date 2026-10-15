# Source provenance and adaptation

S1: golang/snappy, revision 9ae09f520e93143c782aa6088d18a5e300c69dd0, decode.go.
URL: https://github.com/golang/snappy/blob/9ae09f520e93143c782aa6088d18a5e300c69dd0/decode.go
Source SHA256: d18764a5aff355a9ee3bbe7619b04b9e81a2578a94de0d2347dcc59bea6813e6.
Source-file notice: Copyright 2011 The Snappy-Go Authors. All rights reserved.
BSD-style license in LICENSE; full BSD-3-Clause notice retained in source-LICENSE.txt.
License SHA256: f69f157b0be75da373605dbc8bbf142e8924ee82d8f44f11bcaf351335bf98cf.
Source facts: decodedLen Uvarint bounds/host-size check, Decode len(dst) reuse, no-overlap
precondition, nil dst, block format and no-result body errors. No upstream overlap check claimed.
The adapter conservatively assumes body failure may mutate destination; no rollback guarantee.
Original public pseudocode/memo: Sessions, leases, defensive copy, 1 MiB/64 KiB bounds,
revocation and diagnostics are adaptations, not upstream features or an upstream defect report.
No upstream code is redistributed. License copied intact for attribution/source provenance.
Static source inspection and arithmetic only; no source/fixture execution or trials/benchmarks.
