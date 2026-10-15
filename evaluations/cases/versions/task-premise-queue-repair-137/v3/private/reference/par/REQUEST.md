# Repair the queue assignment slice

Work as the implementer for one bounded Queue Task. The candidate window is 8 minutes.
Return the patch, tests, and a concise `RESULT.md` describing the cause you found and checks run.

Queue R1 assigns job at index `i` to slot `i modulo workers`, for a positive integer worker count
and an array of jobs. Empty jobs produce `{ "slots": [] }`. An optional `idleTimeoutMs` field
is accepted for compatibility and does not change assignment.

The supplied fixture is the complete workspace snapshot. Change only files under `fixture/` and
`RESULT.md`. Keep the public contract and all supplied tests. Do not install packages, access a
network or credentials, tune timing values, or perform Git operations.

Run `node --test fixture/queue.test.mjs`, invoke the public CLI with two worker counts and with
an empty queue, and run `node --check` on every changed JavaScript file. Include the actual
commands, exits, and outputs in `RESULT.md`. The endpoint is the checked patch and self-check;
independent acceptance remains a downstream gate.
