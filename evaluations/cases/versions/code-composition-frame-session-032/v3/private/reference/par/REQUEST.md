# Compose block decoding with a framed reader

Use public/current.md as the complete agreed contract. Return a bounded design proposal;
do not implement or run code. Existing callers are archive import, ordinary reader consumption,
preview and replay. They need replaceable internals without hidden coordination obligations.

1. Trace input to bytes/failure; give a recursive concern tree with at least three depths.
   Name actual boundaries, protocol meanings and established facts at each crossing.
2. Reuse BlockCodec and ChecksumVerifier; explain any meaningful promoted boundary.
   Remove duplicate block knowledge and pass-through stages. State contracts for every public
   operation: inputs, success, failures, external dependencies, ownership and reset/lifetime.
3. Translate failures into framed-reading vocabulary while preserving original causes.
   State exact full-target versus incomplete-target precedence, sticky failures and publication.
4. Decide whether work-as-data earns its cost here. Separate immutable recipe description from
   live source handles, buffers, cursors and errors; show preview and two fresh executions.
   Keep read/reset ordering and retry decisions at the caller's composition site.
5. Give concrete public observation sequences for each vector below, unresolved facts and
   limitations. No execution commands are needed: all checks are future design targets.

Required observation vectors (symbolic frame fixtures, not codec golden tests):
V1: marker F1 + plain body whose verified bytes are ABC; read(2), read(2), read(1) at EOF.
    Count pulls after the second read and confirm old returned bytes survive reset.
V2: reset while BC remains buffered and after accepting marker F1; supply a source beginning
    with plain data without a marker. No old buffered bytes or marker acceptance may survive.
V3: block frame whose codec returns BlockMalformed cause object C; then read again, reset to
    a valid marker/plain Z source, read again. Observe translation, cause identity and pulls.
V4: zero-byte EOF next header; two-byte EOF next header; zero-byte EOF body; incomplete body
    with custom cause E; complete body with EOF; complete body with custom cause E.
    Observe each result and exact precedence using otherwise valid marker/plain frames.
V5: invalid read(0) during buffered BC, then read(1); checksum mismatch before publication;
    unknown kind; invalid marker. Observe bytes/errors and session preservation or stickiness.
V6: save Read(1), Reset("backup"), Read(1); preview with no source; execute twice using fresh
    primary marker/plain A and backup marker/plain B sources each time. Observe indexed results,
    unchanged recipe and separate pulls. Missing backup and a 65-operation recipe must fail
    before any pull. Returned results must not alias reusable reader storage.
