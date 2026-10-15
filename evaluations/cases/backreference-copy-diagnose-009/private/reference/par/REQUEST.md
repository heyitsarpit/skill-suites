# Diagnose incorrect expanded bytes

Analyze the supplied command-expander artifacts. Return a diagnosis; keep code unchanged.
Do not run commands, reproduce the system, implement a patch, benchmark, or create workflow records.
The captures below are supplied fixture observations. Assess their internal evidence; live execution
and runtime build confirmation are unavailable. No speed measurements are supplied.

## Contract and consumer path

A caller sends `expand(input, declaredLength)` a binary command stream and consumes its returned
byte buffer only on success. Output is a fresh, zero-filled buffer of exactly declaredLength bytes.
Integers and bytes below are unsigned hexadecimal bytes; offsets and lengths are decimal counts.

- `10 n payload`: literal command; n is one byte, 1..255, followed by exactly n payload bytes.
- `20 distance n`: backward reference; distance and n are one byte each, n is 1..255.
- The cursor p counts produced bytes. A reference requires 1 <= distance <= p and p+n <= capacity.
- Reference semantics: for i from 0 through n-1 in increasing order, output[p+i] must equal
  output[p+i-distance] as it exists at that iteration. Newly produced bytes are available.
- Literals also require p+n <= capacity. Invalid tags, truncated commands, invalid references,
  or a final cursor unequal to declaredLength return `invalid`. Valid complete streams return
  `ok` with the entire output buffer. No partial output is consumed on invalid.

## Revision-specific operation descriptions

Revision `fixture-r17` assigns each reference byte in increasing i order according to the contract.
Revision `fixture-r18` validates the same bounds, snapshots output[p-distance:p-distance+n] at
reference entry, assigns that snapshot to output[p:p+n], then advances p by n. A snapshot preserves
all bytes from before the command, including zeros in positions not yet produced. These descriptions
are fixture source sketches, not evidence of any particular language's built-in copy semantics.

## Supplied paired captures

Every row pairs r17 and r18 with the same input, declaredLength, and initial zero-filled buffer.
Parser logs report the fields before expansion. Ranges are half-open buffer indices.

| Capture | Input bytes | Declared length | Parsed commands |
|---|---|---|---|
| A | 10 02 51 52 20 02 06 | 8 | literal n=2 [51,52]; reference distance=2 n=6 |
| B | 10 04 61 62 63 64 20 04 04 | 8 | literal n=4 [61,62,63,64]; reference distance=4 n=4 |
| C | 10 08 51 52 51 52 51 52 51 52 | 8 | literal n=8 [51,52,51,52,51,52,51,52] |

A, both revisions: after literal p=2, buffer=[51,52,00,00,00,00,00,00].
A, reference entry: source range [0,6), target range [2,8), p=2, distance=2, n=6.
A/r17 reference trace: i=0 reads index0=51; i=1 reads index1=52;
i=2 reads index2=51; i=3 reads index3=52; i=4 reads index4=51; i=5 reads index5=52.
A/r18 entry snapshot=[51,52,00,00,00,00].
A/r17 final: p=8, status=ok, buffer=[51,52,51,52,51,52,51,52].
A/r18 final: p=8, status=ok, buffer=[51,52,51,52,00,00,00,00].

B, both revisions: after literal p=4, buffer=[61,62,63,64,00,00,00,00].
B, reference entry: source range [0,4), target range [4,8), distance=4, n=4.
B/r18 snapshot=[61,62,63,64]. Both final: p=8, status=ok,
buffer=[61,62,63,64,61,62,63,64].
C, both final: p=8, status=ok, buffer=[51,52,51,52,51,52,51,52].

## Required finding

Return one bounded finding with:

1. Reproduction status, revision/conditions, expected and observed final states, and exact failed
   acceptance gate. Cite capture IDs and decisive intermediate states.
2. The responsible operation boundary and causal mechanism supported by these artifacts.
   Distinguish that mechanism from unconfirmed claims about a real runtime.
3. Competing parsing, bounds/length, and copy explanations. Explain what the controls refute,
   what they do not establish, and the remaining uncertainty.
4. The cheapest discriminating live check to request later, with predicted observations for the
   competing explanations before that check runs. Preserve the supplied evidence.
5. One repair direction that satisfies the contract, including invalid-input boundaries and a
   bounded future verification path. Stop before implementation or execution.
