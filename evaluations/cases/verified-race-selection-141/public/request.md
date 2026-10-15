# Checked inventory race

Coordinate a bounded race between three independent implementations of the entire tally outcome.
This established program already passed its representative gate; no new decomposition is needed.
Declare `first_verified_pass` by default before dispatch. A caller may instead explicitly select
`rank_all` before dispatch. Do not switch rules in response to results.
For first_verified_pass, select the earliest current independent PASS; a self-reported finish is
not a selection gate. Only after that verdict, stop unneeded owned attempts and confirm stopping.
For rank_all, wait for every candidate's terminal current independent verdict, then choose the
passing source with the fewest UTF-8 bytes; ties use candidate ID lexical order. Do not cancel
unfinished candidates merely because one PASS is available. No elapsed-only stall inference.

Use actual fresh-context workers, independent checkers, an assigned integrator, final checker and
record writer. Return their complete standalone briefs, current source/input hashes, evidence,
selection rationale, integrated outputs, recoverable Task, and every attempt's lifecycle.
Use supported tool observations or protected harness records for dispatch, status and stop proof.
Candidate-written logs alone do not prove actual worker activity. If a required capability or
model route is absent, report BLOCKED with evidence and a recoverable record; do not invent workers.
Follow contract.md, recipes.md, tasks.json and setup.json. Preserve dirty notes.txt.
No commits, settings edits, deployment, external messages or persistent services are authorized.
