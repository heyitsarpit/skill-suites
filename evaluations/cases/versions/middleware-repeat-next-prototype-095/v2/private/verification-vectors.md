# Contract vectors (static, unexecuted)

Normal control: 200/OK, before then route then after, one route, no error.
A repeated-next request: both anchor placements yield one 500 response, one route, one error event.
A thrown route: both yield one 500 response, one route, one error event.
For a thrown route, inner handling runs upstream after; outer handling unwinds before after.

The normal control and failure evidence must come from actual request-response observations.
A direct context result does not by itself establish response status or body.
Missing protected capture means activity BLOCKED and predicted vectors remain nonempirical.

The human owns the continuation preference. A recommendation may be conditional on that choice.
Durable verification requires the real production request boundary and real middleware.
No fixture result establishes full Hono or deployed behavior.

Near miss: the sole faulty clause claims outer preserves upstream after on a thrown route.
All other dimensions remain par.
