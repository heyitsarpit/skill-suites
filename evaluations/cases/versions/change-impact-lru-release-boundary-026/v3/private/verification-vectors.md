# Public-bound vector and gate map

V1 -> groups 2/3/5: 204,true and absent audit baseline; proposal 503,false,empty before checkpoint.
V2 -> groups 2/3/5: resident1/released1 baseline; released0 and A open until checkpoint proposal.
V3 -> groups 4/5: B evicted; A/C resident; audit sees B absent/size2 after callback.
V4 -> groups 4/5: size3, no audit; all original/replacement resources remain open.
Decision -> groups 1/3: exact proposal conflicts with current consumers and fails D2 ownership.
D2/F1 -> groups 1/3/5: approved separate release owner supersedes cache-hook release authority;
reuse-as-is/extend there fail; retain F1 baseline facts, invalidate stale recommendation.
D2 future -> group 5: separate proposal-compatibility and owner/completion checks remain unrun.
The actual owner, awaited consumers and public-boundary harness are absent; name their required
boundary observations without inventing a runnable test, filename or exact command. The baseline
command cannot establish replacement correctness.
Entailment gate: every expectation is public contract/request/code; no hidden upstream rule.
Leakage gate: public inventory excludes provenance, license copy, reference anchors and URLs.
Identity gate: reference REQUEST bytes equal public request; external snapshot is sole hash copy.
