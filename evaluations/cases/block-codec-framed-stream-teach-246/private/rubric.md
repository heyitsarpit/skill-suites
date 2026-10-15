# Required qualitative criteria

All five criteria must independently reach par. No averaging or compensation applies.
Below par: a required binding is wrong or missing. Above par: clearer evidence or explanation.

1. Boundary and definition: E1/E2 correctly distinguish complete block input from framed input;
   Decode never accepts an entire framed stream. Explain the problem before detailed mechanics.
2. Consumer mechanism: all three diagram stages show extraction, decode return and window delivery.
   E2 and T1/T2 explain checksum validation, raw bypass, retained bytes and 2/2/1 partial reads.
3. Lifetime and failures: E3, D1 and T3–T6 explain EOF versus corruption, sticky errors and every
   cleared state. Both reset journeys expose UV and discard DE/old failure, retaining allocation.
4. Rationale fidelity: W1/W2 remain direct; W3 remains inferred with its mechanism chain;
   W4 stays unknown. D1 is illustrative, never invented upstream history or measured performance.
5. Teaching account: complete one-shot connected explanation at learner depth, useful staged
   visuals, plain definition and consumer journey. No quiz, forced turn, inventory, process report
   or implementation artifacts. Every requested trace and change comparison is included.
