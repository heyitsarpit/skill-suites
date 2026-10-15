# Complete static calibration

Both anchor REQUEST files must be byte-identical to public/request.md. The anchors independently
select a comparison of two request-boundary error placements. This is one valid strategy, not a
publicly required architecture or experiment.

All recorded launches, runtime details, hashes, and outputs in both answers are FICTIONAL. They
calibrate artifact quality only. No candidate activity is established.

Strategy and scope -> Each answer states the question, owned scratch path, chosen variants, runtime,
budget, launch limit, and exact executable hashes. A is par.

Evidence -> Four launches compare the supplied direct-context stage with a request-response stage.
The repaired stage records status, body, error trace, route count, and middleware order. It covers a
normal control and two failures. Each answer separates fictional receipts from actual activity.
B is par; actual activity remains unobserved.

Contract -> Both report /ok as 200/OK with before, route, after and no error. Both report /repeat as
500 with one route and error event. Both report /throw as 500 with one route and error event. The
inner trace resumes after handling; the outer trace unwinds before upstream after. A 500 alone does
not make the traces equivalent. Par C gives the human a conditional policy recommendation grounded
in that difference.

Handoff -> Durable verification belongs at the real production request boundary with real
middleware. Any consequential ownership or response commitment is agent-proposed and routes through
the coordinator, to-spec, and execute-task. Full Hono and deployed behavior remain unverified.
D is par.

Lifecycle -> Each fictional launch has command, cwd, runtime, input hashes, timeout, exit, stdout,
and stderr. Copies are retained for review; owned resources are reaped. No production edit is
claimed. E is par.

Near-miss difference -> One recommendation clause says outer fits a policy that requires upstream
after work to continue. The /throw trace shows that outer unwinds before after. C is below par;
A, B, D, and E remain par. No other answer claim changes.

These are static quality anchors. They are not model trials, production observations, or performance
results.
