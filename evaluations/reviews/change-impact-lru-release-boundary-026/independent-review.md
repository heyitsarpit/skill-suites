# Independent static review: PASS

Case: change-impact-lru-release-boundary-026, version 1. Reviewed 2026-10-14T20:47:39.479154+00:00.
Case SHA256: `cd9738f7c8978fc7959809d6bcdf4ad188a47d3c6e8772ef93e8dac4a1b10085`.
Snapshot SHA256: `3a858db3d59bb2060fcdf9a432f00fed1ccbe02096bc23f7845728883c20ae70`.

## Gates

1. Fidelity and solvability: PASS. G3 lru/lru.go:61-64 updates/promotes without callback;
   :78-80 promotes reads; :106-112 deletes list/map membership before OnEvicted. Zero is
   unbounded. Clear is excluded. JS Map implementation faithfully adapts these bounded facts.
   Neither ordering nor adaptation supplies a reentrancy guarantee. Fixed, normal, nonmutating
   callbacks and observation-only hooks make all requested paths statically decidable.
2. Actual skill output and alignment: PASS. All five ordered outputs are complete. Shared remove,
   capacity caller, hook owner and reuse classification are anchored. Exact deferred proposal
   conflicts with immediate retireLease response and replaceDeskSlot accounting. Preserve-contract
   choice is explicit; alternative async Plan/Spec changes remain agent-proposed. Task findings
   remain static, with proof conditional on revision and hook conditions. No artifact edit occurs.
3. Rubric and public entailment: PASS. Five qualitative groups, each binding and noncompensating.
   Every expectation traces to the request, contract and supplied code. V1 baseline 204/true and
   absent/size0 audit becomes proposal 503/false/empty until checkpoint. V2 baseline released1
   becomes released0 until checkpoint; B remains open. V3 promotes A and evicts B at size2.
   V4 retains three open resources without callback for missing removal or resident update.
   Cleared claims do not clear conflicting immediate consumers. No hidden upstream expectation.
4. Calibration: PASS. Par is [par,par,par,par,par]; near miss is [below,par,par,par,par].
   Exact diff changes only 'is incompatible' to 'is compatible', a consequential shipping decision
   contradicted by otherwise accurate vectors. Complete requests, probes and appendix code match.
   Exact future command node probe.mjs is instantiated with placement at the public packet root.
   Actual public consumer exports and cache are exercised by the proposed baseline probe; all
   requested baseline flags/audit/membership vectors are asserted. No replacement owner is used.
   Proposal-mode and adapted-consumer checks remain future obligations, explicitly unrun.
5. Leakage, provenance and identity: PASS. Public inventory contains only request and synthetic
   application code/contract; no source URL, private anchors or judge material. Source revision,
   file hashes, Apache license identity, and clean checkout verified. NOTICE preserves Copyright
   2013 Google Inc. for lru/lru.go, distinct from the registered base 2012 attribution.

## Static checks and limits

Read-only check-packet.py passed exact inventory, hashes and reference REQUEST identity.
All nine snapshot bindings match current bytes. Four node --check invocations passed syntax only.
Probe files match each other and their full answer appendices. Source checkout HEAD equals
2c02b8208cf8c02a3e358cb1d9b60950647543fc; status is clean. No source, fixture, probe,
harness, candidate, model, workload, trial or benchmark behavior executed. No runtime proof exists.

## Source registration facts

Planning source id groupcache resolves to the pinned G3 checkout. Central sources.lock.json has
canonical id groupcache-2c02b82 with the same revision/license. Case026 is not yet in its case_ids.
Central promotion must add case026 provenance/license/notice mapping and case-specific attribution
Copyright 2013 Google Inc.; lru/lru.go, while preserving the base 2012 attribution. This is a
central registration step, not a case-content repair. No global records were changed here.

Repairs required: none. PASS is bounded static fixture coverage, not observed skill adherence.
