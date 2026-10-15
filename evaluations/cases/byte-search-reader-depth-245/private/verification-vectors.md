# Public obligation bindings

- Latest reader turn -> C1, C5: complete explanation for reviewing binary records, all examples.
- Code and how bullets -> C2: numeric equality, first match, byte indexes, absent match.
- V1 -> C2/C3: compare 41, C3, A9; first A9 at byte 2; inside encoded é.
- V2 -> C2/C3: FF at byte 0; invalid UTF-8 is accepted because decoding is absent.
- V3 -> C2/C3: no E9 byte; U+00E9 is encoded C3 A9, not E9.
- W1/W2/W3 and latest confidence request -> C4: present fact, inferred utility, historical gap.
- Latest exclusions and requested answer -> C1/C5: no quiz, changes, SIMD, forced continuation.

These positions are derived by manual reading of supplied literals. No fixture was executed.
