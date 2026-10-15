# Compose the request boundary

Return one bounded design memo. Use the existing baseline in current.md.

1. Trace request to effects/result and give a concern tree at least two levels deep. Identify
   which existing boundaries remain, which proposed additions add no value, and why direct
   execution is appropriate here. Do not invent a new owner or execution description.
2. Define shared protocols and established facts. For RequestOwner and its internal operations,
   state input, result, failures, dependencies and borrowed resource lifetime. Compose error
   translation with retained causes, response finalization and required audit rejection into one
   externally usable contract. Separate framework wiring from domain transformations.
3. State ordering, branching and retry policy at its composition site. Explain exactly who owns
   dispatch state, response state and the reporting effect, including non-Error and audit failure.
4. Give static expected observations for V1-V7. Apply depth, replacement, knowledge, control,
   protocol, closure, facts and sharing lenses to the design; assess layers and mutable state.
   Report real remaining concerns without forcing a finding count. Explain enforcement choices
   and preserved rationale. No commands, new implementation, execution or numerical claims needed.
