# Return cache runtime findings to change-impact

You are the how worker serving the change-impact caller in fixture/findings.md.
The caller needs the missing current promotion/rotation facts before assessing a proposed
non-promoting read. This is an internal findings handoff, not a human architecture walkthrough.
Read fixture/findings.md and the relevant paths in fixture/tiles.mjs. Reuse supplied findings.
No Spec is supplied. No code changes, execution, commands, planning artifacts or whole-system
investigation are requested. Do not design the replacement or decide whether it should ship.

1. Return supported findings for G1 with local file/function/line references. Explain current
   recent-hit, older-hit and miss paths, including which operation can trigger rotation.
2. Predict every checkpoint below statically. At each point give the operation's result
   (use "void" for write), ordered recent and older rows, and cumulative ordered dropped keys.
   Use a fresh tileStore(2), sequential operations, no external mutation:
   P1 write("oak", "O"); P2 write("elm", "E"); P3 read("oak");
   P4 read("oak"); P5 read("elm"); P6 read("elm"); P7 read("ash").
   Also use a separate fresh tileStore(2): B1 write("oak", "O"); B2 write("elm", "E");
   B3 write("ash", "A"); B4 read("oak"); B5 read("elm").
3. Return the narrow implication for the caller's premise: does removing older promotion
   preserve current generation advancement and retention? Separate that fact from a design verdict.
4. Identify reused findings, newly inspected files and remaining gaps. Mark predictions as static.
   Preserve F1's unverified integration boundary; do not invent history or passing runtime evidence.
   Stop after returning these findings to the caller. The caller owns the combined assessment.
