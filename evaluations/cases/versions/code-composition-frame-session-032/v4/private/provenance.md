# Source pin and adaptation

Source: https://github.com/golang/snappy at revision
`9ae09f520e93143c782aa6088d18a5e300c69dd0`; license: BSD-3-Clause.

The clean local source checkout is `/Users/arpit/Developer/workflow/evaluation-sources/snappy`.
`decode.go` SHA-256 is `d18764a5aff355a9ee3bbe7619b04b9e81a2578a94de0d2347dcc59bea6813e6`;
`LICENSE` SHA-256 is `f69f157b0be75da373605dbc8bbf142e8924ee82d8f44f11bcaf351335bf98cf`.
Verbatim excerpts and ranges are recorded in `public/source-excerpts/README.md` and
`private/source-pins.json`. The exact upstream license is retained in both public and private
folders.

Static facts visible in the excerpts: `Decode` handles blocks and may return destination-backed
bytes; `Reader` handles streams and stores its source, error, decoded buffer indices, and header
state. Its reset switches the reader and clears those fields. The compressed chunk path calls
`Decode`, checks CRC on decoded bytes, then exposes the decoded range to `Read`; `Read` returns a
stored error before filling more data.

The F1 grammar, source-pull terminal rules, typed errors, immutable output snapshots, and
preview/replay requirements are independent fixture behavior. They are not upstream Snappy
promises. The excerpts are verbatim source; no runnable source or fixture code was modified or
executed. No candidate, trial, or benchmark code ran; these are static facts and future targets.
