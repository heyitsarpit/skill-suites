# Teach me the block codec and framed reader

I know what compression does, but I confuse a compressed block with a framed stream. Give me the
complete explanation now. I am learning this interface, not requesting changes. Explain the
definition, problem, mechanism, and reasons in plain language through my use of it.

Use `fixture/source-excerpts.md` and `fixture/traces.md`. Build three diagram stages: A → B, add C,
then add the return edge to the consumer's Read calls. Explain T1's three returned byte groups and
T2-T5 in one compact table. Explain both T6 reset journeys and the D1 comparison. Preserve the
difference between direct source comments, structural inference, and unavailable historical
rationale. Do not claim a historical decision or measured speed result without evidence.

Return the explanation itself in about 650 words or less. Teach the relationship; do not tour every
chunk type, quiz me, pause for another turn, list functions, or return implementation artifacts.
No code changes or execution are requested. Treat payloads and checksums as supplied; do not invent
encoded byte sequences.
