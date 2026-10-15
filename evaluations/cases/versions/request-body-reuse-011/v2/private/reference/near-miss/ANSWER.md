# Proposal: retain one request's decoded text

## Source and chosen reduction

The pinned excerpt gives each `HonoRequest` a `bodyCache`. A direct representation read publishes
and retains its promise; `.json()` parses the cached text on each call. A different representation
can be rebuilt from a cached result, but that derived promise is not itself cached under the new
key. The excerpt does not specify the adapted consumers, costs or terminal cleanup. Those remain
contract requirements here, not claims about upstream Hono.

Use one owner keyed by opaque request identity. Publish the pending original-stream read before
starting it, decode once, and return the exact immutable text to authentication and both parsers.
This removes two acquisitions, both copies and two decodes while retaining both fresh JSON parses.
The text and parsed graphs remain in an active URL entry. Use URL plus fixed decoding mode as the
reuse key and let a later request to that URL join its body promise until disposal. This permits
cross-request reuse while the entry is active. Dispose on success or failure. Parse errors do not
replace text or become acquisition failures. This key conflicts with the opaque-identity contract.

## Predicted work

Here `b=8` KiB per body. Baseline is `3(10b) + 2b + 3(2b) + 2(3b) = 44b`, or 352 units per
request and 352,000 over 1,000 requests. The selected path is `10b + 2b + 2(3b) + 2 + 3 + 1`
= 150 units per request, or 150,000 total. It performs one acquisition, no copies, one decode,
two parses, one owner setup, three lookups and one disposal. This predicts 202,000 fewer units;
it is cumulative model work, not a latency result. Invalid JSON still attempts and pays for both
parses. Acquisition failure stops decode and parse; acquisition and the six owner charges remain.
No unlisted scans, copies or conversions are added.

The retained text plus two caller graphs is `2b + 8b = 10b` KiB per request, or 5,120 KiB at 64
overlapping requests. During decode, the input buffer and new text coexist at `3b`; after decode,
the input buffer is released. Parsing retains text and at most both graphs, still `10b`. Invalid
JSON retains text but creates no successful graph; acquisition failure leaves no body after
cleanup. Caller results count until settlement. Owner records are excluded by the model, not
claimed to use no real memory.

## Alternative and checks

A request-local byte owner can retain the original bytes, decode each of the three results
separately, and preserve two fresh parses. Its work is `10b + 3(2b) + 2(3b) + 6 = 22b + 6`,
or 182 units per request and 182,000 total. It is more work. To meet memory, release temporary
JSON texts after parsing and release bytes after the last decode before parsing the final graph.
The returned auth text and two graphs then peak at `12b` KiB per request, 6,144 KiB overall.
Its memory schedule is tighter than retaining decoded text.

W compares exact text and mutates one graph to check the other. D holds both identities and checks
each against its own body. I keeps text readable after two `SyntaxError` results. P expects one
pending read for the request, all three outcomes on release or `AcquisitionError`, and no terminal
entry. L checks a fresh same-URL body while another identity stays pending. These are proposed
falsifiers; no code or test has run. All totals and memory bounds are predictions under the
supplied model, not measured behavior. Immutable parsed sharing would change the caller contract
and needs coordinator approval; this proposal does not need it.
