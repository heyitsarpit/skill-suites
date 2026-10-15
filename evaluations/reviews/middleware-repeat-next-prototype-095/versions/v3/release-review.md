# Independent v3 release review

**Verdict: PASS**

Reviewed the complete v3 public/private packet, both static anchors, calibration, rubric,
provenance, source notice/license, method pins, and review snapshot. This was a static review;
no candidate or anchor was run, no freeze was created, and no case or production file was edited.

The snapshot exactly matches all 22 listed files: inventory, byte lengths, per-file hashes, and
aggregate hash agree. Both private `REQUEST.md` files are byte-identical to the public request.
The four fixture cores match the public core; both drivers are identical across anchors. Source
identity is the clean local Hono checkout at `588ec13fa68ea44fed1b5e1b503341db2bf09d70`, with
the pinned `compose.ts` SHA-256. The packet license is byte-identical to the checkout's MIT
license. All six method pins match current skill bytes.

The public prompt exposes the source behavior and the required result/lifecycle obligations, but
does not expose the private rubric, calibration, anchor answers, or chosen comparison strategy.
The rubric covers all public lifecycle constraints in E, and B covers the protected-observation
requirement and the BLOCKED/prediction path. The handoff, evidence, human-policy ownership, and
fixture-limit criteria are publicly entailed. The paired comparison is explicitly only an example,
so it does not impose an architecture preference.

Both fictional drivers form `Request` inputs, invoke the supplied `compose`, return `context.res`
as a `Response`, and read status/body from that returned response. Static control-flow tracing
matches their rows: `/ok` is 200/OK with `before, route, after`; `/repeat` is one 500, one route,
one error, and `before, route, after, error` under both policies; `/throw` is one 500, one route,
and one error, with `before, route, error, after` for callback handling and no `after` for the
boundary catch. Those fictional receipts are clearly labeled and make no claim of actual activity.

The calibration is justified. The near-miss preserves every contract observation and explicitly
separates its personal/default policy preference from the event traces, so C remains par. That
preference is explicitly not evidence-derived, which misses D's evidence-tied recommendation
obligation. The to-spec handoff and production-boundary test recommendation are otherwise
appropriate, but do not offset that separate D miss. A, B, and E remain par. No other anchor
discrepancy was found.

The source adaptation and its stated limits are accurate: it retains repeated-next rejection and
`onError` response assignment while omitting router, finalization, not-found, and full request
behavior. Provenance, source lock, commit, source hash, license, notice, and method bindings agree.
