# Static vectors

V1 lexical whitespace plus validator mutation: auth/forward bytes identical; fresh auditor object.
V2 overlapping identical URL/different bytes: one acquisition per request, no cross-request result.
V3 non-UTF8 FF61: raw forwarding exactly FF61, not EFBFBD61; display replacement+a.
V4 two JSON calls on `{` both parser errors; later text `{` succeeds. E_IO beats parsing.
Near miss poisons text cache after first parse failure: later display rejects; fails only D3.
V5 bypass raw-consumed uncached:500/E_RAW despite any other request cache.
V6 shared parsed mutable object: contract proposal through caller/to-spec before implementation.
Memory boundary under two overlaps:8192 raw; two cached texts add8192 and fill16384; one parse
temporary adds4096 (20480). Per-request sequentiality does not prove cross-request serialization.
A's peak is unproven under the cap; no attempt justified.
Counts:300->100 conversions,200 parses remain;30->10 conversion ms;80-ms ideal bound.
B medians100/60,40% time,1.666667x; C100/100,99-ms bound,1.010101x. No vectors executed.
