# Current import boundary and capability inventory
Fictional import revision I12 uses the pinned Snappy Reader contract adapted below.
A consumer keeps one Reader. It calls Read with a one-byte buffer until an error, recording each
(n, byte-if-n>0, error) result. Bytes are staged, never committed if termination is non-EOF.
EOF commits all staged bytes, including the empty document. ErrCorrupt rejects malformed input;
custom error E rejects as a transport failure. Reset(newSource) starts a new document, clears the
consumer's staging and terminal status, and discards decoder buffered bytes and sticky errors.
Normal Reset occurs between documents; the explicit unread-buffer probe tests aborted imports.

## Supplied boundary contract
NewReader(source), Reader.Read(p), and Reader.Reset(source) are public interfaces.
ReadFull internally assembles each target across short source reads. On a complete target it
returns success even if the source returns E with the final bytes. An incomplete target retains E.
At a four-byte chunk-header boundary: zero bytes plus EOF gives EOF; 1-3 plus EOF gives ErrCorrupt.
Once a body is required, zero or partial body plus EOF gives ErrCorrupt.
Error is sticky: subsequent nonempty Reads return (0,same error), without another source read.
Reset clears error, unread indices and identifier-seen state.
Each new stream must begin with the ten-byte identifier ff 06 00 00 73 4e 61 50 70 59.
A skippable header 80 02 00 00 requires two arbitrary body bytes and emits no consumer bytes.
A valid uncompressed data frame with payload XY emits X then Y, each with nil error, then EOF.
Data-only XY omits the identifier and must be rejected on a fresh or reset Reader.

## Existing capabilities and inputs
The import test adapter can construct a source from ordered (bytes,error) steps and log source
read ordinal, supplied bytes, source error, and attempted read after exhaustion. Exhaustion is EOF.
It obeys io.Reader: each step fits the requested buffer; remaining bytes split with nil until its
final fragment, when its error is returned. E is one stable sentinel distinct from EOF.
The adapter supplies validFrame(payload) using the project's existing Snappy Writer, then strips
its identifier for dataOnly(payload). These constructors are available; no new writer is needed.
The consumer recorder captures Read results, staging, commit/rejection, and Reset events.
None of these cases has been run at I12. There is no claimed observed result.

## Required scenarios
H0: empty source; H1/H2/H3: first 1/2/3 identifier bytes then EOF.
B0: identifier header alone then EOF; B3: header plus first three identifier-body bytes then EOF.
Eshort: first two identifier-header bytes returned with E.
Ebody: complete identifier header, then first three body bytes returned with E.
Efull: all four identifier-header bytes returned with E; then complete identifier body, then EOF.
Split: identifier delivered one byte per source read, all nil, then EOF.
AfterID: complete identifier followed by first two bytes of a skippable header, then EOF.
SkipBody: complete identifier, complete skippable header, only one body byte then EOF.
Good: validFrame(XY), followed by EOF. Repeat terminal Read for every scenario above.
ResetError: on the same Reader, H2; repeat terminal Read; Reset(validFrame(XY)); read to EOF.
ResetUnread: validFrame(XY); Read once; Reset(validFrame(Z)); read to EOF.
ResetHeader: complete identifier then EOF; Reset(dataOnly(XY)); read and repeat terminal Read.

Claims cover these finite streams and import actions, not arbitrary Snappy conformance or speed.
