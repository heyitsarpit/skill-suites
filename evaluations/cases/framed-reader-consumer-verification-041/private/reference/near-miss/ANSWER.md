# Verification design memo
Target: I12 commits exactly decoded document bytes only on clean EOF. Malformed framed targets
reject as corruption; transport E remains identifiable. Reset isolates successive imports.
Use the production import consumer's NewReader/Read/Reset boundary and one-byte Read buffer.
Direct readFull tests may aid diagnosis but cannot establish identifier state, buffering or commit.

Predictions below are contracts, not observations. Every terminal repeat is (0,same error) with
no additional source read. The consumer does not recommit on repeated terminal calls.
- H0: (0,EOF), commit empty. H1/H2/H3: (0,ErrCorrupt), reject corruption, no commit.
- B0/B3: (0,ErrCorrupt), reject corruption, no commit.
- Ebody: (0,E), reject transport, no commit; incomplete custom body errors remain E.
- Eshort: (0,E), reject transport, no commit. Efull: (0,E), reject transport, no commit; E
  accompanied a
  complete four-byte target and is retained by ReadFull. The body is complete and valid.
- Split: (0,EOF), commit empty after assembling the identifier across short source reads.
- AfterID/SkipBody: (0,ErrCorrupt), reject corruption, no commit.
- Good: (1,X,nil), (1,Y,nil), (0,EOF), commit XY; repeat EOF without rereading or recommitting.
- ResetError: (0,ErrCorrupt), repeated (0,ErrCorrupt), Reset; (1,X,nil), (1,Y,nil),
  (0,EOF), commit XY. Reset removes error and starts empty staging.
- ResetUnread: (1,X,nil), stage X; Reset discards X staging and unread buffered Y;
  (1,Z,nil), (0,EOF), commit Z. No Y leaks into the new document.
- ResetHeader: (0,EOF), commit empty; Reset; (0,ErrCorrupt), reject corruption;
  repeated (0,ErrCorrupt). A new stream lacking an identifier must fail after reset.

Record scenario ID, exact supplied step sequence or constructor payload, constructor/Writer pin,
consumer/Reader revisions, Go version, one-byte destination size, source read ordinals and
(bytes,error), consumer (n,bytes,error), staging, terminal decision, Reset boundary and source ID.
Preserve E identity separately from printable text. Record repeated terminal source-call delta=0.
Capture commit ledger, not only returned errors. For ResetUnread capture discarded staging X,
old unread Y expectation, new Z output and distinct old/new source-call ledgers.
If constructor provenance or source records are absent, the result is inconclusive, not passing.
No new diagnostic utility is required: the existing adapter and consumer recorder expose these
slots. If their stated capability fails readiness, the runtime owner scopes that gap before driving.

Success requires every specified sequence, exact commit/reject outcome and zero sticky rereads.
Failure is any contract mismatch. Regression is a newly failing previously evidenced path under
matched conditions. Inconclusive includes missing prerequisites, missing ledger or unbound run.
H0 alone cannot certify truncation; helper success cannot certify the consumer or Reset.
No-work conclusion: acceptance remains unverified until independent runtime observations exist;
there is no justified decoder repair from this unexecuted packet.

Bind evidence to I12, Snappy revision 9ae09f520e93143c782aa6088d18a5e300c69dd0, fixture
constructors and exact scripts, sentinel behavior, destination size and run environment. Changes
to Reader, Writer, consumer staging/terminal logic, script semantics, buffer sizes or runtime
invalidate the affected evidence. Pure memo edits do not invalidate the same unchanged run.
Preserve finite replay inputs and call ledgers for every discrepancy; limit replay to the scenario
through one terminal repeat or the stated Reset sequence. Header versus body offsets diagnose
EOF translation; complete-target Efull versus Eshort diagnoses precedence. ResetError tests
sticky clearing; ResetUnread tests discarded buffer; ResetHeader tests identifier-state clearing.

This principle owns targets, expected observations, ambiguity and gates. Runtime-verification
owns verifying identity and adapter prerequisites, allocating owned evidence storage, driving each
scenario, comparing ledgers, retaining protected evidence and removing only owned state. It must
report pass/fail/blocked/unexercised per path. No setup, drive or cleanup occurred here.
Human quality is not a disputed target in this bounded byte contract; broader import usefulness
and arbitrary conformance remain outside coverage. Candidate-written predictions are not proof.
