# Static checkpoint vectors

Each request call uses a fresh context. Event order includes every event pushed before settlement.

S resolves: outer:before, leaf, publish:leaf, outer:after; response leaf, finalized true,
error null.
R resolves: outer:before, leaf, publish:leaf, outer:after, recover:repeat-next,
publish:recovered; response recovered, finalized true, error repeat-next. Leaf runs once.
E resolves: outer:before, leaf, recover:offline, publish:recovered, outer:after;
response recovered, finalized true, error offline. Outer resumes after next.
T rejects with string offline: outer:before, leaf; internal response null, finalized false,
error null.
The rejected promise does not return its local context.

Recovery passes true to publish, so it bypasses the finalized gate. These are manual source
deductions, not observed traces. The fixture has no transport or response-sending integration.
