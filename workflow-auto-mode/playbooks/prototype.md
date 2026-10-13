# Prototype

Build the smallest experiment that separates alternatives; return observations and a chosen
direction.
Authorized production implementation follows [Feature](feature.md).

1. `agent:experiment-author`: Name the uncertainty and the observation that separates alternatives.
   No discriminating question means no prototype. Reuse settled direction and existing evidence.
2. `agent:evidence-synthesizer`: Gather references when the design space is open. Recommend
   meaningful alternatives; involve the user in product preferences, not factual behavior that a run
   can establish.
3. `agent:experiment-author`: Use [prototype](../../prototype/SKILL.md) to build the smallest
   disposable experiment outside production source. For visuals, render and drive the interaction;
   for behavior, observe the real output, timing, or state that decides the fork.
4. `agent:experiment-author`: Label visual alternatives; provide a switcher when useful.
   Run behavioral alternatives through one repeatable recipe. `agent:evidence-synthesizer`
   compares the observations under the same conditions. If independent candidates could change the
   choice, return that need to the coordinator for [arena](../../arena/SKILL.md).
5. `agent:planning-interviewer`: Present the observed tradeoffs and recommendation. Keep guesses and
   unproved questions visible. Obtain an unresolved product decision when needed; do not turn a
   factual result into another question.
6. `agent:workflow-coordinator`: If the current grant includes building, carry the chosen direction
   into Feature or contract design. Otherwise return the scratch artifact and decision evidence. Do
   not ship the prototype as proof.

**Reply:** question, alternatives, observations, recommendation, scratch paths, and unresolved
choices.
