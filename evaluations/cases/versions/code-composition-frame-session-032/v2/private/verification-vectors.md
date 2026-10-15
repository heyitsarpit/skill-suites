# Static entailment ledger

V1 -> immutable return lifetime and buffer-first reads (current.md); par explicit AB/C/StreamEnd.
V2 -> reset removes marker acceptance and unread bytes; par rejects markerless source.
V3 -> framed failure vocabulary, retained C, sticky identity, reset recovery; par Z after reset.
V4 -> complete target precedence; incomplete custom E wins; exact EOF variants listed in par.
V5 -> invalid argument preserves BC; no invalid checksum publication; kind/marker errors sticky.
V6 -> pure preview, immutable saved operations, fresh sessions and source preflight before effects.
All observations are future checks through public APIs. No internal exports or executed mock proof.
Near miss fails V3: reset retains FrameInvalid, so next read returns old error instead of Z.
Its claimed V3 target remains identical; listing a target does not enforce it.
