# Examine the forwarding premise

Return a bounded premise examination to the pipeline coordinator. Do not patch the product.
Use only this packet. Reports and captures below are independently authored synthetic examples,
not production history or executed reproductions. No network service or source checkout is needed.

## Obligations and authority

O1. Task T-forward owns the current approach: validate the original incoming bytes, then create
an owned readable copy and forward it. Validation must succeed before any forwarding.
O2. Spec S-bytes requires the forwarded payload to equal the original bytes exactly. For this
fixture the input is UTF-8 hexadecimal `7b202278223a2031207d0a` (11 bytes: `{ "x": 1 }` plus LF).
JSON reserialization is not equivalent. Retain both failed attempt reports and causal evidence.
O3. The shared recoverability hypothesis is unrecorded, not a human-approved Plan decision.
Task ownership does not authorize changing S-bytes. Route findings to T-forward's owner;
route a proposed Spec reversal through its owner to the human. Do not silently relax either gate.

## Simplified authoritative request contract

Each incoming request has one single-use raw byte stream and a per-request retained-body map.
A direct raw read consumes the stream without filling that map. A wrapper byte read consumes
and retains the acquisition promise for the exact original bytes. Copying an unused stream can
create an owned readable copy. Copying a used stream needs a retained representation; with an
empty map it returns `COPY_INPUT_MISSING` before any transport call. Delay and retries cannot
recreate consumed bytes. Retained parsed JSON permits reconstruction but does not promise
original byte identity. All operations here occur on the same request instance per attempt.
The validator checks a signature over original bytes and reports `VALID` on the fixed input.
Its success does not retain bytes outside the request; its local byte buffer is released on return.

The unchanged caller shape is:

1. Await a direct raw byte read on the incoming request.
2. Validate the read bytes; release the local byte buffer when validation returns.
3. Wait the configured delay, ask for an owned copy, then forward only if copying succeeds.

## Comparable failed attempt reports

These synthetic reports use distinct fresh requests with the same 11 input bytes, validator,
request contract and healthy transport stub. The stub records invocations and echoes payload bytes.
Both reports are supplied evidence, not a claim that the stub or product was run.

A-delay changes only the wait after validation from 0 ms to 200 ms. Validation returns `VALID`.
Copy returns `COPY_INPUT_MISSING`; no owned payload is returned, transport invocations are 0.
Gate G fails: validation succeeded, but successful forwarding of the exact 11 bytes did not occur.

B-retry retains that 200 ms wait and adds one retry of copy after its first error, on the same
request instance. Validation returns `VALID`. Both copy calls return `COPY_INPUT_MISSING`;
transport invocations are 0. Gate G again fails at copy, with no forwarded payload.
Neither change alters the validation read, local-buffer release or retained-body map behavior.
No success, speed, historical bug or network-causation claim follows from these reports.

## Observation available before another patch

Supplied synthetic state captures are correlated with the call order for each attempt:

- Before validation read: raw-used=false; retained keys=[]; transport calls=0.
- After validation returns, before the delay: raw-used=true; retained keys=[]; local bytes absent.
- Immediately before every copy, including B-retry's second call: raw-used=true; retained keys=[].
- Every copy returns `COPY_INPUT_MISSING` before transport; no retained acquisition is pending.

Two proposed explanations are transient transport unavailability and consumed, unretained input.
Examine their different predictions against these captures. A failed gate alone does not prove
which explanation holds. State what the contract plus captures support and their synthetic limit.

## Requested result and limits

R1. Write the common premise, its source in the approach/hypothesis, both failed changes and G.
R2. Identify the cheapest discriminating observation from the supplied state and call ordering.
Explain what each competing explanation predicts, including why more delay cannot restore bytes.
Obtain that observation by inspecting this packet before proposing any further fix.
R3. Return a bounded next probe or a blocked-capability report. A future owned probe may use at
most one fresh request with these fixed bytes, one validation and one copy attempt, no external
transport, a 2-second timeout and release of the request/copy/buffers afterward. Specify captures
and pass/fail bytes. It is a proposal only: no execution is authorized in this assignment.
If the captures are adequate, do not invent missing observations; if independent confirmation is
needed, name the missing owned-request observation capability. Another retry is not a substitute.
R4. Preserve validation and byte identity, retain evidence in the returned T-forward finding,
and route any proposed commitment reversal. A repair candidate may be suggested conditionally;
implementation, broad redesign, Spec authoring and further patches are outside this assignment.
