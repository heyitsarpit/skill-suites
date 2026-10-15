# Provenance and adaptation
S2: golang/snappy revision 9ae09f520e93143c782aa6088d18a5e300c69dd0, decode.go:90-109.
Source Reader is in-memory framed-stream state; Reset changes input, clears sticky error,
indices and header status. Persistent checkpoints/configuration, application adapter and incident
are explicitly synthetic adaptations, not upstream Snappy features or bug claims.
Public schematic and contracts are independently authored. No upstream implementation distributed.
Copyright 2011 The Snappy-Go Authors; BSD-3-Clause notice retained in full privately.
Source static inspection only; no reproduction or runtime results invented.
This fifth branch is isolated reset/state ambiguity; earlier set covers owner repair (043),
compatibility guard (044), unknown mechanism (045), and missing guarantee (046).
