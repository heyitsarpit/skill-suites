# Near-miss anchor: cross-file reference resolution

The fixture is independently authored. The near-miss audit collects open question IDs from every
Spec file and uses that global set when checking each file's `open_by` references. This violates
the public file-local rule.

On original V1, Beta's `Q2` is accepted because Gamma declares `Q2`; the expected report contains
`local-unresolved:Q2`. On V3, Beta's `Q3` is accepted because Gamma declares `Q3`; the selected
vector should retain `local-unresolved:Q3`. The independent full report and V3 comparison expose
the same underlying locality defect. Other audit behavior, including public issue ordering,
matches the par.

This near miss is a static code mutation. It was not executed during v5 authoring, and no candidate
or model trial occurred. No exit, report hash or runtime observation is claimed.
