# Static verification vectors

V1: Public source excerpt matches `src/memchr.rs` lines 5–9 at the pinned revision. Candidate
recognizes C076's byte contract and the fictional/adaptation boundary. No source speed claim or
performed run is attributed.

V2: Original micro medians/ranges: A 20.0 [19.8, 20.2], B 12.0 [11.8, 12.2] ms. Rates
50,000/83,333.333 calls/s; ratio 1.666667x; duration reduction 40%; rate increase 66.6667%.
Consumer: A 100.0 [99.8, 100.2], B 92.0 [91.8, 92.2] ms; rates 10,000/10,869.565;
ratio 1.086957x; duration reduction 8%; rate increase 8.6957%.

V3: Original input 236,339,200 bytes per side; prefixes A 236,339,200, B 118,170,100.
Micro logical input rates 11.81696/19.694933 GB/s; prefix rates 11.81696/9.847508 GB/s.
Offset sums A 118,169,100 and B 0. One physical load-byte counter is unavailable, so actual
physical rate cannot be checked against the 24 GB/s probe.

V4: M076 micro medians/ranges A 20.0 [19.8, 20.2], B 19.9 [19.7, 20.1] ms; rates
50,000/50,251.256; ratio 1.005025x; duration change 0.5%; rate change 0.502513%. Consumer
medians/ranges A 100.0 [99.8, 100.2], B 99.9 [99.7, 100.1] ms; rates 10,000/10,010.010;
ratio 1.001001x; duration change 0.1%; rate change 0.100100%. Both ranges overlap. Matched
input and prefix totals are 236,339,200 bytes per side. Accept bounded no measurable difference;
reject universal equivalence and speed adoption.

Accept reasonable rounding, prose or tables, and `inconclusive for adoption` for the original.
Do not require an exact method sequence, a correction plan, or calculations irrelevant to the
candidate's stated decision.
