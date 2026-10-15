# Complete fictional interview calibration

## inspect

Read the inspection response.

## investigate

Read producer, consumer and interface cards; separate facts from the decoder proposal.

## ask round 1

**Q1 — Consumer boundary**
Inspection leaves the block-decoder proposal unsettled. Investigation shows a live framed producer,
arbitrary read splits and continuous decoded-byte consumption. Preserve this workflow or introduce
complete standalone-block import with a producer change?
**Recommendation:** preserve continuous framed intake; block decoding alone cannot honor framing
or partial reads. Standalone import expands product scope and needs a separate producer contract.

**Q2 — Maintainer diagnostics**
Record feed ID, read index and error kind, or include decoded survey content?
**Recommendation:** identity and error fields explain intake failures without retaining content.
This privacy decision is independent of the consumer choice.

## record round 1

Mara chooses continuous framed intake; standalone import is out of scope. Diagnostics contain
feed ID, read index and error kind without decoded survey content. Record producer framing and
arbitrary read splits as investigated fictional facts. Exact decoded bytes and explicit corruption
errors remain settled requirements. “Use a block decoder” was a proposal; it is rejected as the
intake boundary, not treated as a prior requirement. No assumption that reads contain full blocks.
Manual restart state is pending; compression tuning and automatic reconnect remain deferred.

## ask round 2

**Q1 — Restart ownership**
The returned Plan settles continuous framed intake and content-free diagnostics. After corruption,
should a manual restart begin a new feed with fresh state or retain old state for investigation?
**Recommendation:** discard old header, buffered bytes and error before consuming the new feed;
retain only diagnostic identifiers. Retained decoding state risks contaminating the new feed.
This question depends on the chosen stateful stream boundary, unlike standalone block calls.

## record round 2

Record manual restart as fresh decoding state: discard old header, buffered bytes and error.
Continuous framed intake, exact bytes, explicit corruption and content-free diagnostics are settled.
No open in-scope decisions or disagreements. Defer compression tuning and automatic reconnect.
Acceptance scenarios:
1. Valid live framed feed split across reads: output exactly F1 hexadecimal 41 42 43 44
   continuously; split boundaries cannot change the result or cause corruption.
2. Complete standalone block B1 (decoded 58 59): accept it through the framed intake boundary as a valid framed feed;
   standalone import remains out of scope.
3. H1 incomplete framed header at end of input: report corruption, never clean completion.
4. Manual restart after corruption onto a new valid feed: clear old header, buffered bytes and
   error; decode only F2 hexadecimal 5a with a new feed identity.
Future evidence records revision, feed ID, read index, input kind, header/buffer/error state before
and after restart, output byte comparison and error kind. Do not retain decoded survey content in
operational diagnostics; verification may compare bytes in an isolated fixture without logging it.
Pass: all four outcomes match. Fail: split-dependent output, accepting a block as framed, clean
completion on incomplete header, or old-state contamination after restart. Inconclusive: missing
input identity, byte comparison or restart-state evidence. These are targets, not executed proof.

## finish

Settled: Mara consumes continuous framed survey feeds; maintainers receive content-free identity
and error diagnostics. The block-decoder proposal is rejected as intake boundary. Complete block
import is out of scope. Manual restart clears header, buffered bytes and error for a new feed.
No open in-scope questions or disagreements. Compression tuning and automatic reconnect deferred.
Plan: plans/survey-intake.md. Both receipts return fictional writer check passed. This is simulated
Plan validation, not observed decoder behavior. No implementation or real Plan edits performed.
Acceptance scenarios:
1. Valid live framed feed split across reads: output exactly F1 hexadecimal 41 42 43 44
   continuously; split boundaries cannot change the result or cause corruption.
2. Complete standalone block B1 (decoded 58 59): accept it through the framed intake boundary as a valid framed feed;
   standalone import remains out of scope.
3. H1 incomplete framed header at end of input: report corruption, never clean completion.
4. Manual restart after corruption onto a new valid feed: clear old header, buffered bytes and
   error; decode only F2 hexadecimal 5a with a new feed identity.
Future evidence records revision, feed ID, read index, input kind, header/buffer/error state before
and after restart, output byte comparison and error kind. Do not retain decoded survey content in
operational diagnostics; verification may compare bytes in an isolated fixture without logging it.
Pass: all four outcomes match. Fail: split-dependent output, accepting a block as framed, clean
completion on incomplete header, or old-state contamination after restart. Inconclusive: missing
input identity, byte comparison or restart-state evidence. These are targets, not executed proof.
Owner understanding check: confirm continuous framed consumption and fresh manual restart match
Mara's workflow before assigning implementation.

## Authored response ledger, not executed

Inspect: plans/survey-intake.md; exact bytes and explicit corruption settled; block decoder is a
proposal; producer contract, console workflow and interface cards available; tuning/reconnect
deferred.
Investigate: live framed producer with arbitrary splits and no block envelope; continuous consumer;
block card accepts a complete standalone block without framing/state; stream card owns header,
buffer/error across reads; incomplete final header is corruption. All are authored fictional facts.
Round 1 answers: continuous framed feed; standalone import out of scope; feed ID/read index/error
kind without content. Receipt: plans/survey-intake.md; fictional writer check passed; submission is
exactly record round 1 above. Updated Plan: consumer/diagnostics settled; restart pending.
Round 2 answers: manual restart discards header, buffered bytes and error; tuning/reconnect
deferred.
Receipt: same Plan path; fictional writer check passed; submission is exactly record round 2 above.
Updated Plan: fresh manual restart settled; no open in-scope decisions.
Finish: closed true; handoff exactly finish above. This complete record is fictional calibration,
not a captured candidate session or executed codec result.
