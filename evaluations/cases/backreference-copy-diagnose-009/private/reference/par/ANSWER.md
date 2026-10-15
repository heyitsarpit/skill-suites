# Finding

Artifact analysis only: no live reproduction or verification was performed. The supplied A-C
captures compare fixture-r17 with fixture-r18 under identical inputs, capacities and zero-filled
initial output. Their operation descriptions identify the fixture revisions, not a real deployed
build. Runtime source/build attribution and capture authenticity remain unconfirmed.

The failed gate is byte-value correctness on A, not successful completion or output length.
Expected output is [51,52,51,52,51,52,51,52]; r18 reports ok and p=8 but returns
[51,52,51,52,00,00,00,00]. The first wrong byte is index4. The consumer would consume incorrect
bytes because success permits use of the whole buffer. C provides the same correct values through
a literal-only route. B is a passing non-overlap control, not proof that all references are correct.

The responsible boundary is reference expansion at p=2 in A. Parsing agrees across revisions:
distance=2 and n=6, source [0,6), target [2,8). The entry buffer has only indices0 and1 produced.
The r17 i=2 trace reads index2=51 after i=0 writes it. The r18 snapshot instead retains index2=00
from reference entry. Assigning its six bytes therefore inserts zeros at indices4..7. Under the
stated contract this establishes the intra-command dependency failure in the fixture. It does not
establish historical reproduction or identify an actual runtime primitive.

Parsing error is disfavored for these supplied rows because parsed fields, ranges and literal
state agree. A parser elsewhere could still be defective. Length/bounds failure does not explain
A: distance=2 is within p=2, p+n=8 equals capacity, and both final cursors match. A length-only gate
misses corruption. B's source is entirely produced at entry, so the snapshot and forward meanings
agree; C bypasses references. Neither control validates invalid input handling or every offset.
The copy explanation predicts A's exact zeros from the recorded entry snapshot rather than merely
correlating a changed revision with a changed result. A real implementation's correspondence to
these sketches still requires evidence; there is no performance conclusion.

Request one isolated A replay on an owned future environment with the actual r18 build identity,
logging decoded distance/n/p plus source reads at reference i=2 and returned bytes. Do not run it
now. A parse hypothesis predicts differing decoded fields or ranges; the snapshot hypothesis
predicts the same fields, an entry value00 for source index2, and zeros at output indices4..7.
Forward semantics predict source index2=51 after its earlier write and the repeated pattern.
A bounds hypothesis predicts invalid or a cursor/capacity discrepancy rather than the recorded
valid p=8. Preserve the original capture; attach any future log separately. This single trace is
cheaper and more discriminating than broad stress runs, while invalid-input coverage comes later.

Repair direction: expand references in increasing byte order, reading the current output at each
source index so newly produced bytes feed later writes; a proven equivalent expansion is acceptable.
Retain validation before writes: positive distance <= produced prefix, positive length, target
within capacity, input completeness and tags, and final cursor equality. Future verification should
compare exact bytes and status for A, B and C, an offset1 repetition, and invalid offset0, distance
beyond p, output overrun, truncated command and final-length mismatch. Establish the actual build
and repeat the failing consumer path after repair before calling it verified. No patch, Spec or
Task is needed for this finding.
