# Model preferences

Model and reasoning effort for delegated work, by role. The current session keeps its own model.
`inherit` means the worker uses the delegating session's model. Roles are defined in
`policy-delegation`; a preference here does not authorize starting a worker.

| Role | Model | Reasoning effort |
|---|---|---|
| Author | inherit | inherit |
| Checker | inherit | inherit |
| Investigator | inherit | inherit |
| Coordinator | inherit | inherit |

Setup records confirmed changes here. Explicit overrides in a request take precedence.
