# Specify a reusable framed reader with session isolation

A Go ingestion service reuses one framed-reader object for successive uploads. Specify how Reset
isolates unread payload, prior terminal errors, and identifier validation from the next input.
Retain reusable buffer storage without exposing unvalidated bytes. No incident trace or measured
allocation/speed result is supplied. The small byte format below is the complete desired contract.

Return one proposed code-adjacent `.spec` and `spec.index` in supported Workflow syntax.
The `workflow` CLI is on PATH. Run `workflow index`, `workflow check`, and
`workflow format --check` in your output root; use `workflow format --write` if needed.
Stop at the contract. Do not implement, run reader experiments, install dependencies, or produce
Plans or Tasks. Include Go caller usage, model, state/lifetime, framing/read/reset boundaries,
error precedence, integrity publication, retained costs, alternatives, and planned checks.
This packet is the complete input. Separate proposed checks from executed proof.

## API and ownership

Specify NewReader(input io.Reader), Read(p []byte) (int, error), and Reset(input io.Reader).
Input readers are non-nil, conform to io.Reader, and may deliver arbitrarily short reads.
A blocking input can block Read; no timeout or cancellation is required. Concurrent Read/Reset,
ReadByte, compression, writing, and optional extension chunks are outside scope.
Calls are sequential. The caller owns and closes both old and new inputs; Reset closes neither.
Read copies bytes into p; output must not alias the private buffer. Previously copied caller bytes
remain the caller's data. Secure erasure of old buffer contents is not required.
Use one reusable 64-byte payload buffer plus bounded framing state. Construction may allocate it.
Reset retains its backing storage, allocates no new payload buffer, and performs no input I/O.

## Independent frame grammar

All values below are bytes. Each frame starts with [type,length], where length is body byte count.
If any frame exists, the first frame must be identifier [160,2,70,82]. Its body is exactly [70,82].
An empty stream at a fresh header boundary is clean EOF even before an identifier has been seen.
A later identifier frame is corruption; this format permits exactly one identifier per session.

A raw frame has type 208 and body [checksum,payload...]. Length must be 1 through 65 inclusive.
Payload length is length-1, at most 64 bytes. Checksum is sum(payload bytes) modulo 256.
Validate the entire frame and checksum before making any payload available to Read.
A raw frame with empty payload and checksum 0 is valid; skip it while looking for output.
Every other type after an accepted identifier yields ErrUnsupported without consuming its body.
Before an identifier, every non-identifier type yields ErrCorrupt regardless of its body.
There is no optional-chunk skipping or resynchronization after an error.

## Read and terminal-error behavior

When no sticky error exists, Read with len(p)==0 returns (0,nil) without reading input, validating
frames, or changing buffered state. Sticky errors take precedence even for an empty destination.

For nonempty p, serve existing validated unread payload first. Copy at most min(len(p), unread),
advance its consumption index, and return (n,nil). One Read does not combine multiple raw frames.
When no unread payload exists, parse frames until a nonempty validated payload or terminal error.
Return bytes only from the former. Empty raw frames produce no (0,nil) result for a nonempty p.
The last payload copy still returns nil error; a later Read discovers any following terminal error.

Use io.ReadFull-style field assembly: a complete requested header/body is successful despite an
underlying error returned with its final bytes. If the target remains incomplete, classify it:
zero bytes plus EOF at a new two-byte header boundary is io.EOF; a partial header is ErrCorrupt.
Any EOF or unexpected EOF before a required identifier/raw body finishes is ErrCorrupt.
An incomplete target with any other input error propagates that exact error unchanged.
Bad identifier type/body/length, raw length outside 1..65, or bad checksum is ErrCorrupt.

Every terminal error, including io.EOF, is sticky: the failing Read returns (0,error); all later
Reads return the same error with zero bytes and no input I/O, until Reset.
Unvalidated or partially received payload bytes must never escape on failure.

## Reset boundary

Reset replaces the input and clears sticky error, identifier-seen state, and both unread indices.
At its return, no bytes from the previous session are logically readable, even if they remain in
storage. No prior input reference may drive later reads. Subsequent nonempty Read starts fresh
identifier validation on the new input; empty new input is still clean EOF.
Reset is legal after partial payload consumption, corruption, unsupported type, or clean EOF.
Repeated Reset calls before Read select only the latest input. Retained bytes are not erased.

## Exact fixtures and observations

I = [160,2,70,82]. Concatenation below denotes consecutive bytes.

| Input | Required result with a large nonempty destination |
|---|---|
| [] | (0,io.EOF), sticky |
| [160] | (0,ErrCorrupt), sticky |
| [160,2,70] | (0,ErrCorrupt), sticky |
| [160,2,70,83] | (0,ErrCorrupt), sticky |
| [208,2,9,9] | (0,ErrCorrupt), no initial identifier |
| I + [208,4,6,1,2,3] | bytes [1,2,3], nil; next Read is EOF |
| I + [208,4,7,1,2,3] | (0,ErrCorrupt), no payload emitted |
| I + [208,4,6,1,2] | (0,ErrCorrupt), no partial payload |
| I + [208,1,0] | (0,io.EOF), valid empty raw skipped |
| I + [7,3] | (0,ErrUnsupported), body need not exist |
| I + I | (0,ErrCorrupt), repeated identifier |

Read one byte from I+[208,4,6,1,2,3], leaving [2,3] unread. Reset to I+[208,2,9,9].
The next Read must return [9], never [2,3]. Reset again to [208,2,9,9]; its Read is ErrCorrupt.
After any sticky error, Reset to the valid [9] session must recover normally.

## Work and planned evidence

Synthetic inputs contain 0 to 10,000 frames; payload sizes range from 0 to 64. Upload sessions
vary and may end abruptly. These are design inputs, not measured production data.
State per-frame input, checksum and output-copy work, fixed retained bytes, and O(1) Reset work.
Reusing storage removes a per-session payload-buffer allocation, not checksum or output-copy work.
Do not claim measured speedups, secure erasure, or bounds on input/caller-owned storage.
Plan scripted short-read/error inputs, integrity-before-output checks, every reset/error boundary,
zero-destination input-call counts, partial-buffer reset, latest-input selection and backing reuse.
