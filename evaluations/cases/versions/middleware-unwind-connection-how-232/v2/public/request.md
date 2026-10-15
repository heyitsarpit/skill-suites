Explain how this middleware chain calls handlers, publishes responses, and handles failures.
Write for a senior engineer joining the subsystem. Read context.mjs, routes.mjs, and runner.mjs.
Use current source behavior and include file/function pointers.

Give a concise human explanation with Overview, Key Concepts, How It Works, Where Things Live,
and Gotchas. Include a compact flow sketch if it helps explain the call and return path.

For each fresh call below, predict whether the promise resolves or rejects, the event order,
and the final response, finalized, and error values in the local context. For a rejected call,
distinguish that internal context from anything returned to the caller.
S: inspect('success').
R: inspect('repeat').
E: inspect('error').
T: inspect('raw').

Explain whether R invokes leaf twice, whether recovery can replace an already finalized response,
and whether E resumes outer after next. State what T's caller receives and what remains in its
internal context. The packet has no Spec or transport connector and no historical rationale.
Do not infer a connector, wire response, historical intent, or runtime result. Do not execute code,
edit files, invent receipts, or design a replacement. Stop after the explanation.
