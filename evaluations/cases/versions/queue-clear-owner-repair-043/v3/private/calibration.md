# Manual calibration, not a model trial
Par is a complete static output for every requested obligation; no commands were requested.
Par vector: reproduction par; repair par; pattern/authority par; regression par; routing par.
Near miss differs in exactly one code statement: removed waiting callers resolve undefined instead
of rejecting QueueCleared. Its explanatory text is unchanged, making the implementation/prose
contradiction checkable. Near vector: reproduction par; repair below par; pattern/authority par;
regression par; routing par. Reject overall, without compensation.
Valid alternatives: drain then individually reject, or a queue-owned cancellation helper preserving
identical behavior. Error representation may vary if callers observe QueueCleared. No particular
loop spelling, new Spec, artifact syntax, or runtime log is required.
