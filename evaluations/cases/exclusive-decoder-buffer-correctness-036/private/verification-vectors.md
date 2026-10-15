# Public entailment map

V1 -> read-copy separation; V2 -> len versus capacity; V3 -> failed-attempt invalidation.
V4 -> owned input separation; V5 -> numeric/header/body distinction and host-specific precedence.
V6 -> allocation limits, active rejection and close lifetime; V7 -> identity/use-time checks.
Each vector exists verbatim in public/request.md; private criteria add no hidden requirement.
Literal byte arithmetic: 03/04 are output lengths, tags 08/0c encode literal lengths 3/4.
80 is incomplete Uvarint; ff ff ff ff 10 exceeds uint32; 80 80 80 80 08 is 2^31.
81 80 04 is 65537. These are static derivations, not executed decode outputs.
