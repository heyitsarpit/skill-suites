# Independent bounded decoder fixture

This fictional byte format is a small adaptation of backreference expansion, not Snappy.
A block begins with output length (0..255), followed by tokens. Literal: [0, count, ...bytes].
Copy: [1, offset, count]. Counts must be positive. Copy offset is positive and at most current
output length; append count bytes by repeatedly reading output[output.length-offset].
All tokens must be complete; unknown tags and out-of-range lengths fail. Error precedence:
truncated token or literal payload => truncated; unknown tag => tag; invalid count or offset =>
copy (literal zero count => literal); exceeding declared length => overflow; final length mismatch
=> size. An empty encoded block => truncated. All errors are Error with the named message.

Generate these ordered units from recipes, not saved outputs:
1. overlap: length 8, literal [65,66], copy offset 2 count 6.
2. repeat: length 5, literal [90], copy offset 1 count 4.
3. separate: length 4, literal [3,7], copy offset 2 count 2.
4. short: length 3, literal count 3 with only [8,9] present.
5. zero: length 3, literal [4], copy offset 0 count 2.
6. size: length 3, literal [1,2] with no more tokens.

The independent hand unit is overlap: begin [65,66]; six successive appended bytes are
65,66,65,66,65,66, so exact expected output is [65,66,65,66,65,66,65,66].
Save its id, encoded and expected in evidence/hand-unit.json before generating the corpus.

adapter.mjs exports decode(bytes) and delegates to decoder.mjs. smoke.mjs is a one-literal
inspection prerequisite. Every decode call owns new output state; no framed-reader or stream
lifetime exists here. Inspect files before choosing a tool. Future actual commands run from this
fixture directory after tools/ and evidence/ are materialized. These are runnable fixtures;
authoring has not executed them. Only syntax checks are authorized during dataset construction.
