# Calibration and obligation map

Both answers use the exact public request as REQUEST.md.
The par answer meets all five rubric groups.
The near miss differs in one consequential publication defect.
No model trial, source execution, workload run, or benchmark occurred.

## Public obligations to par answer

- Decode versus storage reuse maps to section 1 and the g17/g18 work tables.
- Full and incremental work maps to section 2 and the exact output lengths.
- Ownership and backing limits map to section 3 and the peak table.
- Exact generation values and failure behavior map to section 4.
- Journal completeness, authority checks, and full rebuild map to section 5.
- The missing relative costs map to the final section 5 paragraph.

## Required derived values

- g17 output bytes: 4+4+2+2+1+1 = 14; input backing is 6*2 = 12 bytes.
- g17 final owners: 8+4+2 = 14; fresh peak is 12+14+4 = 30 bytes.
- g17 scratch peak is 12+14+8 = 34 bytes; direct-owner peak is 12+14 = 26.
- g18 full output bytes: 4+4+2+2+1+2 = 15.
- g18 changed members are A1, B2, F1, and G1: four calls and 11 output bytes.
- The copied-sibling path decodes B2 and G1: two calls and six bytes.
- That path copies A1 and F1: four plus one equals five bytes.
- g18 incremental backing is 12+14+11 = 37 bytes.
- g20 full rebuild backing is 12+15 old+15 new = 42 bytes.
- Fresh temporary output adds at most four bytes; the scratch adds eight bytes.

The exact outputs are g17: AAAABBBB / CCDD / EF; g18: AAAAWXYZ / CCDD / FGG;
g20: AAAAWXYZ / ZZDD / FGG. Root references each listed segment in order.

## Near-miss defect

The only answer difference is one sentence in section 5.
The par rechecks current authority before publication.
The near miss publishes g20 after authority has advanced.
This fails R5 and the public publication gate; other values and obligations are shared.

Valid g18 alternatives include re-decoding all members of changed segments or copying
unchanged siblings and decoding changed inputs. Both must match the same exact output.
No cost model establishes which has lower total work. The g20 gap requires rebuilding
from the authoritative manifest because the old per-input lineage is absent.
