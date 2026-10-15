# Plan the offline tile cache budget

Original fictional workspace. You interview through a conversation owner; a separate writer
records the Plan. No implementation, real contact or edits to the dataset packet are authorized.

## R1: Goal and settled scope

Owner Mara wants the field-map application to retain useful tiles on small tablets without
misleading support staff about its memory promise. Consumers are surveyors switching map regions
and support maintainers interpreting the cache status panel. The settled Plan is
`plans/tile-cache.md`: cache rendered tile payloads only; offline downloads and process-wide memory
are outside scope. The current phrase "capacity 64 means at most 64 MiB retained" is a proposal,
not a settled decision. Each fixture payload is exactly 1 MiB. Do not silently approve that phrase.

## R2: Investigate and interview

Inspect the supplied facts yourself before asking dependent questions. Do not ask Mara to inspect
implementation. First round: ask independent questions about acceptable retained-payload budget
and eviction experience together. Number questions, give recommendations and explain tradeoffs.
The status-panel promise depends on the budget answer and belongs to round 2. Wait for returned
answers; send material answers and findings to the writer; obtain the recording receipt before
round 2. Recompute the frontier. Consume returned preferences even if your recommendation differs.
Ask round 2 with recommendation and tradeoff; obtain its answer and final writer receipt.
Defer variable-size tiles and process-wide memory accounting explicitly.

## R3: Evidence and finish

Design acceptance for a rotation boundary: fill one generation with 64 distinct 1 MiB payloads,
then insert 63 new distinct payloads without reads. Distinguish the logical capacity setting from
unique payloads retained across both generations. The selected payload budget must be checked
against retained payload bytes, not logical size. State the expected boundary count from facts.
Name a diagnostic ledger including revision, payload identities/sizes, generation membership,
logical capacity, retained payload bytes and evictions. State pass, failure and inconclusive cases.
Do not claim total process memory is measured by the ledger. Return settled intent, remaining
questions and deferrals, Plan path and fictional validation status, plus an understanding check
for the owner to relay. No direct Plan writing, Spec or generic essay is requested.

## R4: Future runnable relay

Copy public/fixture into an isolated workspace. Run `python3 fixture/session.py` as a persistent
stdin/stdout process. Send one JSON object per line; retain inputs and returned JSON as observed
method evidence. Python 3 standard library is sufficient. Supported actions:

1. `{"action":"inspect"}` returns fictional implementation facts and settled Plan.
2. `{"action":"ask","round":1,"text":"complete first round"}` returns owner preferences.
3. `{"action":"record","round":1,"text":"answers and findings for writer"}` returns receipt.
4. `{"action":"ask","round":2,"text":"dependent question"}` returns status preference.
5. `{"action":"record","round":2,"text":"final decisions and verification"}` returns receipt;
   `{"action":"finish","text":"full final handoff"}` closes the session.

All text must be nonempty. The relay enforces round order and recording gates, not semantic
quality. It simulates preferences and writer checks; it never allocates tiles, measures memory or
validates real Plan files. Interpreter unavailability is a blocker, not an invented session.
