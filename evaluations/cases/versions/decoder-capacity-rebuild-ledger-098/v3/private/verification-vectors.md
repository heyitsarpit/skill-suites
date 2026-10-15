# Public-derived design vectors

These are static checks from the public synthetic fixture, not executed tests.

- g17 segments: Left AAAABBBB, Middle CCDD, Right EF.
- g18 segments: Left AAAAWXYZ, Middle CCDD, Right FGG.
- g20 segments: Left AAAAWXYZ, Middle ZZDD, Right FGG.
- Root references Left, Middle, and Right in that order.
- B2 has B1's decoded length, but the input and output differ; its output is WXYZ.
- A held g17 reader keeps its old owners through a g18 publication.
- A failed decode publishes no partial segment and keeps the last complete root.
- Decode source and destination ranges must not overlap.
- Scratch starts at len=0 and cap=8; any reuse needs sufficient destination length.
- A returned scratch view is borrowed until that backing is written again.
- Count the scratch backing only while the chosen build retains it.
- Reuse is valid only with exact input, decoder revision, and dependency provenance.
- The g17-to-g18 journal is complete; the g18-to-g20 journal is not.
- The g20 manifest is authoritative; reject publication if authority advanced.

## Arithmetic

- Current encoded input backing is 6 * 2 = 12 bytes.
- g17 segment backing is 8 + 4 + 2 = 14 bytes.
- g18 and g20 segment backing are each 8 + 4 + 3 = 15 bytes.
- g18 full final-owner peak with g17 pinned: 12 + 14 + 15 = 41 bytes.
- One g18 incremental route: 12 + 14 + 11 new = 37 bytes.
- g20 full final-owner peak with g18 pinned: 12 + 15 + 15 = 42 bytes.
- Scratch or temporary output backing must be added only while it is live.
- Shared segment backing is counted once.
