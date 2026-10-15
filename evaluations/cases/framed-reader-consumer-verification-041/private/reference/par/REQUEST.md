# Design the import consumer's framed-reader acceptance evidence
Return a bounded verification design memo before changing the decoder. Use current.md.
Define concrete consumer outcomes and exact predicted read/error/reset sequences for every row.
Distinguish success, regression, failure and inconclusive. State what evidence is absent today.
Use the public Reader boundary; a direct readFull helper probe is insufficient acceptance evidence.
Name representative conditions, evidence slots, revision binding and invalidation conditions.
Identify diagnostic gaps only where needed. Separate this principle's targets and evidence from
runtime-verification's setup, driving and cleanup ownership. No Spec or implementation required.
Do not execute anything. No runnable utility is requested. A future observation recipe is enough.
