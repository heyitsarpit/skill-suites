# Reduce repeated webhook body work

Propose a bounded work reduction grounded in `source/request-excerpts.md`. Separate Hono facts from
this contract adaptation. Workload and charges are synthetic. Stop at static analysis: no code,
execution, service setup, artifacts or benchmark. Do not claim an upstream defect.

## Source boundary

Exact MIT excerpts are from Hono `src/request.ts` at the pinned revision. The excerpt places
`bodyCache` on one `HonoRequest`; `.json()` parses cached text on each call. It does not establish
the adapted contract or its costs. The contract below governs this proposal.

## Contract

Each request has a unique opaque identity, URL and immutable one-shot UTF-8 byte stream. Before any
read, its current owner creates two independent readable full-body copies. Authentication consumes
the original; validation and audit consume one copy each. Each acquires and decodes its own stream.
Authentication returns exact decoded text. The two JSON consumers use the same parser and return
fresh, separately mutable values; changing one cannot affect the other. No consumer needs raw bytes
after decoding.

The baseline copies are legal; their charges do not model native clone timing. Consumers may
overlap, and readers may be routed through a request-local owner. Outside readers and changing
streams are out of scope. Preserve text whitespace and key order; serialization is not equivalent.
Invalid JSON rejects both JSON calls with the parser's `SyntaxError` category while text succeeds.
Acquisition failure rejects all three with `AcquisitionError`. Exact error wording and identity do
not matter. Dispose retained state after all consumers settle on success or failure. Never reuse
state across identities based on URL, method, route or length.

Sharing an immutable parsed graph requires an explicit contract adaptation and coordinator
approval, with an ownership rule. Fresh results need no approval.

## Synthetic workload and cost model

`b = 8` is the body size in KiB. The horizon has 1,000 successful requests, at most 64 overlapping;
each invokes all three consumers once. Charges predict cumulative units, not latency, and apply
even during overlap.

| Operation | Charge |
|---|---:|
| Acquire one readable body stream | `10b` units |
| Create one full readable copy | `b` units |
| Decode bytes to text | `2b` units |
| Parse text, success or `SyntaxError` | `3b` units |
| Create a shared owner | 2 units |
| Consumer lookup through that owner | 1 unit |
| Dispose that owner | 1 unit |

Baseline counts are three acquisitions, two copies, three decodes and two parses per request. Owner
charges apply only if used. State extra scans, conversions or copies and keep their cost unknown.
Plain retention adds no model work.

For memory, each buffer or readable copy is `b` KiB, decoded text is `2b` KiB and a parsed graph is
`4b` KiB. Bound peak across 64 overlapping requests whose consumers retain results until settlement.
Include caller graphs and transient coexistence; release temporary buffers after last use. Owner
records have no charged bytes. Goals: at most 200,000 horizon work units and 6,144 KiB peak memory.
Count attempted failed parses when extending work estimates to errors.

## Public fixtures

Fixture bodies are semantic checks, not padded workload. Each uses `/incoming`; identities are
distinct unless noted. Fenced text has no final newline.

- W: text is exact; each graph has `b=2` and `a=1`. Changing validation's `a` to 9 leaves
  audit's `a=1`. The body is exactly these characters:

  ```text
   {"b":2, "a":1} 
  ```
- D `{"n":1}` and `{"n":2}`: overlap, then repeat sequentially. Same URL and length; each gets
  only its own value.
- I `{"n":`: text returns all five characters; both JSON calls reject as `SyntaxError`; late text
  still succeeds.
- P: hold W acquisition, start all consumers, release, then state expected ledger/checks.
  Repeat with `AcquisitionError`; all settle and terminal state is gone.
- L: after W settles, a new same-URL `{"a":7}` returns 7; cleanup leaves a distinct pending request
  alone.

## Deliverable

In at most 750 words, choose a strategy and ground it in the excerpt and adaptation. Give
before/after operation counts and horizon work, added costs, transient peak memory, and
success/failure cleanup. Compare one distinct viable alternative by work and memory. State any
approval needed. Give concise fixture falsifiers for text/results, identity, errors and cleanup.
Label calculations as predictions and distinguish evidence still to collect. Report no measured
speedup, observed defect or executed reproduction.
