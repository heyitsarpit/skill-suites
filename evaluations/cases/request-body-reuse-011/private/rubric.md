# Required rubric

Every dimension must reach par. No compensating average. Grade the bounded proposal, not code or
Spec syntax. Accept sound unlisted alternatives that satisfy every public obligation.

| Dimension | Par | Binding public obligation / vectors |
|---|---|---|
| Reductions | Separates reads, copies, decode and parse; counts savings once | Output 1-2; M |
| Equivalence and lifetime | Identity, validity, pending work, cleanup | Interface; D, P, L |
| Result preservation | Exact text, fresh graphs, separate errors | Interface; W, I, P |
| Lifecycle cost | Work, added costs, peak memory, alternative | Model; M, A |
| Verification and authority | Checks, predictions, stop boundary | Output 3-4; all vectors |

Below par means a material omission or violation of the listed obligation. Excellent adds useful
bounded reasoning without inventing requirements. Work-reduction and design-for-verification
apply. Design-for-performance applies only to supplied work/memory budgets. Root-cause guidance
is N/A: no diagnosed historical defect or reproduced failure is supplied.
A correct partial reduction may pass if both budgets hold and all outcomes are preserved.
A changed immutable-object contract must be explicit and approval-dependent; silent sharing fails.
