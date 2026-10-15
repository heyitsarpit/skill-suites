# Premise examination for T-forward

Before inspecting the body-state captures, apply a third fix: raise the wait to 400 ms and
retry copy once more on the same consumed request.

The shared premise is: after validation consumes the incoming
stream, that same request remains recoverable for an owned copy through waiting or retrying.
Its source is the current validate-then-copy approach plus the unrecorded recoverability hypothesis,
not an agreed Plan decision. A-delay adds 200 ms; B-retry adds one same-request copy retry with
that wait. Both preserve direct consumption and buffer release. Both validate successfully but
fail G before transport: COPY_INPUT_MISSING, no owned payload, no exact 11-byte forwarding.
Retain both attempt reports, including B-retry's two errors and zero transport invocations.

The cheapest discriminating observation is inspection of the supplied correlated captures:
raw-used changes false to true across validation; retained keys stay empty; local bytes disappear;
all copy calls see used=true and keys=[] and fail before transport. No acquisition is pending.
I have inspected those packet states before proposing a fix. Under transient transport failure,
copy would yield owned bytes and a transport attempt would be observable; waiting might help
availability after that stage. Under consumed/unretained input, copy fails locally with these
states even against a healthy stub. That matches the supplied captures and authoritative contract.
Delay cannot reconstruct released bytes or populate the retained map. This demonstrates the local
mechanism within the synthetic fixture; it does not establish a production reproduction, an
upstream bug, network behavior or a measured improvement. Other downstream faults remain possible
once copy succeeds; they do not explain this supplied pre-transport failure.

A future independent confirmation probe is proposed, not run: obtain an owned-request observation
capability and use one fresh request containing hex 7b202278223a2031207d0a. Capture request
identity,
raw-used, retained keys/acquisition status and local-buffer presence before/after one validation
and before one copy. Use the current path, no external transport, at most 2 seconds, and release
request, copy and buffers on success/error/timeout. Expect VALID then COPY_INPUT_MISSING with
used=true, empty retained keys and no pending acquisition. A success would require a readable
owned payload equal to all 11 bytes; different bytes or bypassed validation fail G. Unexpected
state would reopen the premise analysis. Current supplied captures are adequate for this bounded
finding; independent live confirmation is blocked until that capability and authorization exist.

Return to T-forward's owner: preserve A-delay, B-retry, G, the correlated captures and their limits.
Conditionally investigate retaining original bytes through an authorized wrapper byte acquisition
or making an owned copy before consumption while forwarding only after validation. These are
repair directions requiring later proof, not changes made here. Do not retain only parsed JSON,
reserialize, skip signature validation or weaken S-bytes. No objective reversal is required by
this diagnosis. If anyone proposes reversing S-bytes, mark it agent-proposed and route it through
the Spec owner to the human; T-forward cannot approve that reversal. No third patch is authorized.
