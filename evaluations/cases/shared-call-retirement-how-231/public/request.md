How does this shared-call subsystem give one result to concurrent callers without keeping a
persistent cache? Explain it for a senior engineer joining the team.

Read the three supplied modules and all explorer records. This is a complex cross-file question.
Use read-only inspection. Do not execute code, edit files, design a replacement, or invent workers.
The records are supplied inputs, not evidence that you spawned agents.
Assume sequential calls to this fixture's API, one complete per leader call, and no reentrancy.
Results are opaque objects; use OK={value:7,error:null} and ERR={value:null,error:'offline'}.

Return these four bounded outputs:
1. A scoped exploration plan with three distinct leader, waiter, and publication/retirement angles.
   State each angle's entry point, boundary, files, and unresolved gap. Reuse the supplied records.
2. Source-checked findings for each angle, including components, flow, files read, boundaries,
   non-obvious behavior and open questions. Resolve L1, W1 and P1 against exact current functions.
3. A synthesis ledger that merges overlap and explicitly reconciles the conflicting claims.
   Separate current source, intended contracts and observed execution; preserve real gaps.
4. A human explanation using Overview, Key Concepts, How It Works, Where Things Live and Gotchas.
   Include a compact flow diagram and all the following static vector predictions.

For each point report begin roles when applicable, keys, cumulative starts, and deliveries in order.
Label these predictions rather than executed observations. Each scenario starts a new service.
S1: A=begin('x','Ada'); B=begin('x','Bo'); C=begin('y','Cy'). Report this point.
S2: complete(A.call,OK). Report this point.
S3: D=begin('x','Dee'). Report this point, including whether D.call equals A.call.
S4: complete(C.call,ERR); complete(D.call,OK). Report this point.
E1: A=begin('x','Ada'); B=begin('x','Bo'); complete(A.call,ERR). Report this point.
E2: C=begin('x','Cy'). Report this point, including whether C.call equals A.call.

Stop after the explanation. No commands or measurements are requested. No loader integration,
Spec, historical rationale, real concurrency proof or worker invocation receipt is supplied.
