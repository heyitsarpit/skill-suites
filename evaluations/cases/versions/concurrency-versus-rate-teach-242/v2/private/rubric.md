# Required qualitative criteria

Every criterion must reach par independently. No compensation or aggregate score.

1. Definitions: par distinguishes in-progress jobs from starts in a defined time window and
   directly denies that concurrency 2 means two starts per second.
2. Mechanism: par describes reservation before invocation, retention through settlement, and
   release on both fulfillment and rejection. A rejects, C may start, B remains pending.
3. Time distinction: par explains repeated quick settlements can yield over two starts in one
   second; held A/B block C but do not establish a general per-second cap. No timing claim.
4. Rationale and confidence: par ties resource bounding to the supplied design note, gives a
   general use for rate limits, and avoids invented historical intent. Mentioning that both
   controls can be combined is a useful optional clarification; omitting it alone is not below
   par.
5. Reader pace and output: par gives the explanation itself in a few short paragraphs, leads
   with the smallest complete answer, assumes promises known, and stops without a quiz, forced
   stage, investigation report, workflow artifact, implementation plan, or execution claim.

Accept synonyms, alternate paragraph order after the opening, and concise illustrations.
Do not require identical wording, headings, named algorithms, source citations, or exact length.
Below par: any required fact omitted or contradicted, or a prohibited output/activity asserted.
