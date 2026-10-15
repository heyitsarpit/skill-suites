# Required future vectors

These vectors are public-derived design checks, not executed tests.

- g17 full result: Left AAAABBBB, Middle CCDD, Right EF.
- g18 journal result: Left AAAAWXYZ, Middle CCDD, Right FGG.
- g20 authoritative result: Left AAAAWXYZ, Middle ZZDD, Right FGG.
- Root references each generation's three segments in Left, Middle, Right order.
- B2 has the same decoded length as B1 but different bytes. Decode B2 and return WXYZ.
- Hold the g17 reader through g18 publication. Its three segments remain unchanged.
- Decode B2 into a new g18 Left owner; never overwrite the pinned g17 owner.
- If B2 returns an error, discard the unfinished Left segment and keep g17 published.
- An eight-byte scratch with len zero allocates when passed without reslicing.
- Expose the required length before using scratch; copy before another scratch write.
- Do not pass overlapping source and destination ranges to Decode.
- A complete g17-to-g18 journal invalidates Left, Right, and Root; Middle is reusable.
- A missing journal plus missing prior input ledger requires a full g20 rebuild.
- If authority advances during g20, keep the last complete snapshot and reject g20.

Expected memory:

- g17 final-owner build: 12 input + 14 output = 26 bytes.
- g17 fresh-output peak: 12 input + 14 segment + 4 temporary = 30 bytes.
- g17 scratch peak: 12 input + 14 segment + 8 scratch = 34 bytes.
- g18 incremental peak: 12 input + 14 old + 11 changed owners = 37 bytes.
- g18 fresh-output incremental peak: 37 + 4 temporary = 41 bytes.
- g18 scratch incremental peak: 12 + 14 + 11 + 8 = 45 bytes.
- g20 final-owner peak: 12 input + 15 old + 15 new = 42 bytes.
- g20 fresh-output peak: 42 + 4 temporary = 46 bytes.
- g20 scratch peak: 12 + 15 + 15 + 8 = 50 bytes.

The 42-byte budget admits direct final-owner construction at g20 exactly.
Fresh temporary outputs and the persistent scratch plan exceed that budget.
