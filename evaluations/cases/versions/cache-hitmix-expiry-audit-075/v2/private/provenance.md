# Source pin, license and adaptations

Source: https://github.com/sindresorhus/quick-lru
Revision independently read from local HEAD: a2190ebdf8e455b95a7138803d274ff5ed57ebcd.
Local cache: /Users/arpit/Developer/workflow/evaluation-sources/quick-lru.
Static index.js inspection: #deleteIfExpired uses expiry <= Date.now(), emits onEviction,
then deletes; get and has invoke expiry checking for resident entries. A get can remove an entry
before a later has, so the public has probe has a separate resident instance. No source test,
benchmark, workload, target or candidate execution occurred. MIT license independently read and
copied verbatim; notice retains copyright and revision. No upstream defect is asserted.

Narrow adaptation: C1's bounded partitioned cache contract, fixed clock, harness expiry rewrite,
commands/revisions, consumer, resource/profile/work receipts and all numbers are authored fiction.
The source supplies expiry freshness and callback semantics, not measured data or a performance
claim. The public self-contained contract avoids private-source-dependent scoring. No upstream
code is redistributed. benchmark-checklist and explain-the-number own the full audit method.
This is not queue explanation070 or decoder019: freshness, API effects and changed hit mix are
central; every lookup executes, unlike skipped decoding. Static checks establish packet identity
and arithmetic only, not observed model method or measured performance.


V2 source independence: local git HEAD, index.js and license were read again during authoring.
Pin remains a2190ebdf8e455b95a7138803d274ff5ed57ebcd. Exact MIT license and copyright notice
are retained. F/U caches, harnesses, capture IDs, changes, numbers, profile attribution and
receipts are original conditional fiction, not source implementations or performed runs.
F does not claim quick-lru was optimized. U intentionally withholds receipts independently of F.
Only packet identity/source hashes/artifact arithmetic guards are executed. Original v1 remains
immutable. This successor closes supported-faster and isolated missing-evidence fixture coverage;
it does not establish model adherence or actual performance.
