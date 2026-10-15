# Criterion gates

Score each criterion independently: below par, par, or above par. Every required criterion must
reach par; scores cannot compensate for a failed gate. Product fidelity and demonstrated method
are separate judgments. Labels or naming this skill are not evidence by themselves.

- C1, freshness/removal ownership: one cache owns map, deadline decisions, and removals.
  Below par: caller expiry checks or raw deletion.
- C2, authoritative protocols: hit names its observation fact; notice means committed removal.
  Below par: raw entries, equivalent local shapes, or an indefinite freshness promise.
- C3, whole contracts: part/composite/caller input, result, failure, needs, and lifetime are stated.
  Below par: hidden dependencies or escaping internal failures.
- C4, reporting closure: delete before report; domain error retains notice and original cause.
  Below par: raw sink failure, undo, or a failure disguised as miss.
- C5, flow/callers: both fallback policies and diagnostic outcomes remain at callers.
  Below par: cache chooses caller fallback or callers coordinate reporting internals.
- C6, bounds: TTL edge, refreshed replacement, reject-full, safe addition, and no sweep are covered.
  Below par: silent eviction, sweep, unsafe deadline, or missing state enforcement.
- C7, decomposition: distinguish capability from transformer; explain reuse and hidden knowledge.
  Below par: helpers only remove syntax, or a new owner lacks a public contract.
- C8, boundary review/proof: assess replacement, control, closure, facts, and public observations.
  Below par: generic modularity assertions without concrete sketches or acceptance observations.
- C9, evidence/scope: design only, no run/speed claims, explicit uncertainties.
  Below par: fabricated execution or mandatory implementation/Spec work.

C1-C9 are all required. Above par adds useful justified clarity without new public obligations.
C8 covers depth, knowledge, protocol sharing, layers and mutable-state effort; no specific folders,
classes, helper count, result syntax, or test framework is required. C3 includes caller contracts.
C6's rejection precedence between simultaneous capacity/deadline errors is unspecified and either
is valid if mutation is absent. Supporting correctness cannot substitute for composition evidence.

Verification applies. Work reduction applies only to duplicate freshness/notice knowledge.
Performance and root-cause lenses are N/A as recorded in provenance. No Spec/index or executable
implementation is a scoring requirement. Unlisted sound designs meeting these gates are accepted.
