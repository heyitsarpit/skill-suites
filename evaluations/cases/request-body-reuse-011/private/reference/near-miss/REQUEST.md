# Reduce repeated webhook body work

Return a work-reduction proposal for this bounded pipeline. The interface and budgets below are
its authoritative contract. Propose reductions and checks; stop before implementation, execution,
Spec/index artifacts, service setup or benchmarks. All ledgers below are synthetic model inputs.
They are not observed failures or performance measurements.

## Interface and ownership

Each incoming request has a unique opaque identity, a URL and one immutable UTF-8 byte stream.
The stream may be consumed once. Before any read, the current owner creates two independent,
readable full-body copies. Authentication consumes the original, validation consumes one copy,
and audit consumes the other. Each performs its own acquisition and UTF-8 decoding.
Authentication returns the exact decoded text. Validation and audit each call the same JSON parser
on their decoded text and return fresh, separately mutable parsed values. A caller mutating one
result must not affect another. No consumer needs raw bytes after decoding.

This baseline is legal: copies exist before consumption. Copy charges are model abstractions,
not claims about when a native stream clone materializes bytes. All body readers may be routed
through
one chosen request owner. Outside readers and changing body streams are out of scope.
The consumers may overlap; validation can start while authentication's acquisition is pending.
Authentication compares lexical text, including whitespace and key order. Serialization of parsed
JSON is not a substitute. Successful JSON calls preserve values; invalid JSON makes each JSON
consumer reject with the parser's SyntaxError category while authentication still returns text.
Exact engine-specific error wording and error-object identity are not required. Acquisition
failure rejects all three consumers with AcquisitionError; it must not become a parse error.
A terminal request ends only after all its consumers settle. All retained body state must then
be disposed, including on acquisition or parse failure. Never reuse another request's body merely
because its URL, method, route or length matches. These identifiers are not input equivalence.

An optional contract adaptation may share one immutable parsed graph only if explicitly proposed
for coordinator approval, with a concrete ownership rule. Do not silently change mutable results.
A proposal preserving fresh parsed results is sufficient and requires no such approval.

## Bounded workload and model

The horizon contains 1,000 successful requests. Each has b = 8 KiB of ASCII JSON including padding.
Every request invokes each of the three consumers once. At most 64 requests overlap.
The model below charges each operation even if other work overlaps. Units predict cumulative
work, not latency. Include failed attempted parses when extending the calculation to error cases.

| Operation | Charge per request operation |
|---|---|
| Acquire a readable body stream | 10b units |
| Create each full readable copy | b units |
| Decode bytes to text | 2b units |
| Parse text, successful or SyntaxError | 3b units |
| Create proposed shared owner | 2 units |
| Each consumer lookup through owner | 1 unit |
| Dispose proposed owner | 1 unit |

Baseline has three acquisitions, two readable copies, three decodes and two parses per request.
For a proposed owner, charge its setup, three lookups and disposal in addition to transformations.
If adding scans, conversions or copies not listed, state their counts and a separate unknown cost;
do not hide them in a zero-cost operation. Plain retention adds no model work but consumes memory.

Retained bytes count b KiB per byte buffer or readable copy, 2b KiB per decoded text,
and 4b KiB per parsed graph. Bound peak body-related memory using 64 overlapping requests whose
consumers all retain results until their request settles. Include caller-owned parsed graphs.
For this model charge no other allocation bytes; owner records are outside this byte budget.
The target is at most 200,000 horizon work units and at most 6,144 KiB peak body-related memory.
Release temporary buffers once their last use ends. Include any transient coexisting bodies in
peak reasoning; reducing retained state does not excuse a transient budget breach.

## Public verification fixtures

These small bodies check semantics independently of the padded workload; do not treat their sizes
as the 8 KiB model. Text shown in code fences contains exactly those characters, without a final
newline. Every request uses URL `/incoming` and a distinct identity unless marked same request.

1. W: ` {"b":2, "a":1} `, with the leading and trailing spaces shown. Authentication returns that
   exact text; each JSON consumer returns values b=2 and a=1 in independent mutable results.
   Mutating validation's a to 9 leaves audit's a equal to 1.
2. D1: `{"n":1}` and D2: `{"n":2}`. Start both before either finishes. Both have the same URL and
   length. D1 consumers see only n=1; D2 consumers see only n=2. Repeat with sequential requests.
3. I: `{"n":`. Authentication returns all five characters. Both JSON consumers reject with
   SyntaxError. A late text read within the same request still returns those characters.
4. P: hold W's acquisition pending, start authentication, validation and audit, then release it.
   Show the acquisition invocation ledger and the result checks. Repeat with rejection by
   AcquisitionError. Every consumer must settle; no retained state survives terminal completion.
5. L: settle W, dispose its state, then create a new request at the same URL with `{"a":7}`.
   Its JSON results contain a=7. Disposing W must not cancel a distinct pending request.

## Required output

1. Identify eliminated and remaining work. Explain stability, input equivalence, invalidation,
   pending-work ownership and lifetime for every retained result.
2. Give stage-by-stage before/after counts and horizon arithmetic for the chosen proposal.
   Price added and shifted work once. Bound peak memory and cleanup for success and failure.
3. Compare one distinct viable reduction, including its work and memory costs. State any proposed
   contract adaptation and route it for approval before dependent implementation.
4. Preserve every fixture outcome. Give observable checks, expected ledgers and falsifiers;
   distinguish predicted model counts from observations still to be collected.

No measured speedup, diagnosed historical root cause or executed reproduction is supplied.
