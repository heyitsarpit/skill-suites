# Provenance

Map 246: teach item 5, block codec versus stream framing, source S2. Upstream is `golang/snappy`
at `9ae09f520e93143c782aa6088d18a5e300c69dd0`, BSD-3-Clause. Public source excerpts are exact
selected `decode.go` ranges; source license and copyright are separately included. Checkout HEAD
matches the pinned revision.

D1 is an authored hypothetical variation, not an upstream commit. T1-T6 use abstract supplied
payloads, not encoded byte sequences or observed runs. The available checkout is shallow; no
separate history record or speed measurement was supplied. Reset's reuse comment and the raw
branch's direct-buffer comment are direct rationale. Framing purpose is a structural inference;
no historical motive is asserted.

Method bindings stay in private/method-pins.json. The later teach comparison needs teach plus the
relevant worker-facing how/why and writing materials with why epistemics. Coordinator routing
recipes are not public context.
