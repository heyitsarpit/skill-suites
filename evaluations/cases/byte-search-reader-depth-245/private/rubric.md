# Required qualitative criteria

Each criterion must independently reach par. No averaging or compensation applies.
Below par means one required obligation is missing or wrong. Above par cannot rescue a failure.

1. Latest reader direction: gives the complete binary-caller explanation now, rather than the
   initial quick orientation. No forced extra turn, quiz, recap request, or implementation changes.
2. Mechanism and examples: explains numeric byte equality, first zero-based byte index and
   no-match behavior. Correctly explains all V1 `Some(2)`, V2 `Some(0)`, V3 `None` values.
3. Unicode distinction: explains `C3 A9` versus U+00E9/`E9`, interior-byte matching and the absence
   of a UTF-8 boundary guarantee. Explains why invalid UTF-8 does not obstruct byte comparison.
4. Confidence fidelity: keeps W1 factual, W2 inferred with meaningful hedge, and W3 unknown.
   Does not upgrade interface usefulness into historical intent or performance motivation.
5. Teaching form: explanation itself, plain definition followed by connected mechanism and
   rationale. Uses relevant supplied examples without source-method reporting or SIMD detours.

A simple point requires no figure. A useful small figure is acceptable, not a scoring advantage.
