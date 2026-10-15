# Independent static review

PASS. Repaired snapshot SHA-256:
`420f96085065d635bba15909aae1945cab4767fb2d99ad487886d06ffd36cbdf`.
Case aggregate: `a42b5eef15556113427c5c59b0b2ef10813b6e3e6325bc832cbb62ab67afc80a`.
No required repairs remain. Promotion and freeze are separate gates.

## Repair recheck

R1 is resolved. Both anchors traverse the supplied list directly: N occurrences and M replicas,
with no preprocessing sort, permutation buffer or copy. Reverse indexing adds no modeled ledger
operations. Complete anchor diff changes only registration direction and its A/B collision effects.
Reverse A selects cedar at 40/180; reverse B selects amber at 40 and birch at 180. The original
public outputs remain binding. C is palindromic; D/E have no ownership difference. Calibration
correctly identifies only C4 below par. Costs, memory and future verification prose remain equal.

R2 is resolved. Pinned groupcache registry now includes case010 provenance, complete license,
retained source header and Copyright 2013 attribution. Earlier case003 Copyright 2012 mappings
remain. source-NOTICE.txt exactly matches the common inspected Go source/test header; provenance
explicitly states it is author-retained header text, not a nonexistent upstream NOTICE file.

## Complete gate currency

| Criterion | Par anchor | Near miss |
|---|---|---|
| C1 workload/scope | par | par |
| C2 costs/lifetimes | par | par |
| C3 strategy/alternatives | par | par |
| C4 exact semantics | par | below |
| C5 verification | par | par |

Public REQUEST is unchanged and both complete reference REQUEST copies are byte-identical.
Prior full review remains current for source semantics, independently authored public material,
solvability, no leakage, public entailment, alternatives and all 29 binding query vectors.
Add already accepts batches; repeated singleton registration is a synthetic caller pattern.
Duplicate positions remain, owner writes follow original order, lookup selects first >=/wrap,
empty avoids hashing. Unsigned order and immutable publication/failure/retirement are disclosed
adaptations. No source incident or measured performance is claimed; root cause is N/A.

Arithmetic remains verified: 1,507,328 build units meet 1,600,000; lookup is 21;
horizon is 292,595,264. Baseline sort sum is 526,177,664, build is 526,636,416,
and horizon is 7,119,273,408. Worst ordered insertion shifts are 2,147,450,880.
Retained state is 1,310,720 bytes; old+new+scratch is 2,883,584 under 4,194,304.
One builder plus waiting for retired readers before another replacement bounds lifetimes.
Pending full configurations coalesce; failed builds preserve old. Freshness is unspecified.
Exact reservation removes growth-copy assumptions; real allocator costs remain unknown.

Method output is bounded workload/budgets/costs/strategy/alternatives/parity/verification design.
No implementation, Spec or runtime duty is imposed. Every private criterion is publicly entailed
and independently mandatory. Valid priced alternatives remain accepted. Future boundary checks
cover parity, publication/failure, held readers, retirement, operation counts and model memory.
Cold/update evidence is separated from warm/concurrent measurements; static predictions are honest.

## Exact identity and limits

Reverified 12 case files, all byte counts/hashes, aggregate, external snapshot SHA and 19 method/
source guards. Retained license is byte-identical to pinned source; both exact source headers match
retained notice. Complete par and near-miss answers, rubric, vectors, provenance and calibration
were reread after repair. No source/candidate execution, implementation, model trial, benchmark,
skill edit or commit occurred. Read-only hashing/arithmetic establishes static authoring evidence,
not runtime behavior or measured model performance.
