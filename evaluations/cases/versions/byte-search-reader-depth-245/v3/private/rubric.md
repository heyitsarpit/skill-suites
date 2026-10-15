# Required qualitative criteria

Each criterion independently must reach par. No averaging or compensation applies.

1. Reader direction: gives the complete binary-caller explanation now, without a forced extra
   turn, quiz, recap request or implementation change.
2. Mechanism and examples: explains first byte equality and zero-based position; computes V1
   Some(2), V2 Some(0) and V3 None correctly.
3. Encoding boundary: explains that V1 matches the second byte of C3 A9, not a whole character;
   U+00E9 is encoded C3 A9, not the single byte E9. No UTF-8 boundary guarantee is implied.
   Invalid UTF-8 does not prevent byte comparison.
4. Confidence: treats the binary-record caller as a supplied fact, any interface/use fit as an
   inference, and original intent and performance motivation as unknown.
5. Teaching form: returns connected, concise prose and uses the examples. No SIMD detour,
   process report or unsupported source attribution.

Accept equivalent wording, decimal positions, table layout and meaningful hedges.
