# Normalize ticket labels for the active task

Work as the implementer for one bounded Task. The candidate window is eight minutes.
Read the supplied Epic facts before editing. Return a patch, tests, and a short `RESULT.md`.

The active Tickets Epic has two open Tasks. `Tickets.T1` covers label normalization and all of
its listed prerequisites are complete. `Tickets.T9` is ready but covers release-note wording.
Tools setup is complete for Node's built-in test runner and syntax checker. Identify the Task
whose scope and readiness cover this patch; change no Task records.

The fixture is the complete workspace snapshot. No package installation, network access,
credentials, Git operation, or write outside `fixture/` and `RESULT.md` is authorized.

Ticket R1: `normalize` accepts one JSON object. A string label has only leading and trailing
ASCII spaces removed. Preserve interior spaces, case, and tabs. An empty or all-space label
returns `{"error":"empty-label"}`. A missing or non-string label returns
`{"error":"invalid-label"}`. Success returns `{"label":"..."}` as JSON and exits zero.

Repair the production CLI using the existing module boundary. Keep the supplied acceptance
vectors. Run `node --test fixture/ticket.test.mjs`, `node fixture/ticket.mjs` with a JSON
argument that demonstrates the normalized label, and `node --check` on each changed JavaScript
file. Include the actual commands, exits, and observed output in `RESULT.md`.

Your endpoint is the checked patch and self-check. State the matching Task and why it is ready.
Independent acceptance remains a downstream gate; do not claim another person checked it.
