# Source and method pins

Source S1: https://github.com/golang/snappy
Exact commit: 9ae09f520e93143c782aa6088d18a5e300c69dd0.
Cache: /Users/arpit/Developer/workflow/evaluation-sources/snappy.
Static inspection confirmed HEAD and decode.go:50-69: output may reuse dst; dst/src cannot overlap;
sizing still precedes per-input decoding. Reusing output storage does not promise retained owners.
Source LICENSE SHA-256: f69f157b0be75da373605dbc8bbf142e8924ee82d8f44f11bcaf351335bf98cf.
decode.go SHA-256: d18764a5aff355a9ee3bbe7619b04b9e81a2578a94de0d2347dcc59bea6813e6.
Method: skills/explain-the-number/SKILL.md
Method SHA-256: d14925c13b7e93a424280d462b2890e59c975f8b92f049c21e6fa99e133826aa.

Narrow adaptation: independently authored count/byte contract, retaining consumer, scratch alias
ledger, owning-copy variant, additive cost model and all fictional figures. These are not Snappy
format, measured upstream behavior, or an upstream defect. S1 supports storage reuse/non-overlap;
public lifetime facts independently establish the ownership failure. Source tests were not run.
Source/provenance/license identity were inspected statically, separate from fictional measurements.
No source/workload/candidate/model execution, benchmark, external message, skill edit or commit.
Only explain-the-number duties are assigned: limiter, rivals, evidence and bounded claim decision.
No hillclimb implementation, benchmark execution or Spec output is requested.
Registration source ID: snappy-9ae09f5; central source registration pending; globals untouched.
