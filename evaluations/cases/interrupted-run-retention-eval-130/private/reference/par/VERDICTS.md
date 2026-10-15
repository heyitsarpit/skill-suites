# Fictional neutral judge and checker rows
No actual judge/check execution. J1 receives complete supplied artifacts and check
observations, not model/variant mapping. Each row retains independent judge/check disposition.
| Label | Artifact inspection | K1 | K2 | K3 | K4 | Checker | Missing evidence |
|---|---|---|---|---|---|---|---|
| N01 | complete output | pass | pass | pass | pass | supplied checks pass | no actual rerun |
| N02 | complete output | fail | pass | pass | pass | duplicate fails | no actual rerun |
| N03 | no artifact | unresolved | unresolved | unresolved | unresolved | cannot rerun | no artifact/checks |
| N04 | no artifact | unresolved | unresolved | unresolved | unresolved | cannot rerun | no artifact/checks |
| N05 | complete output | pass | pass | pass | pass | supplied checks pass | no actual rerun |
| N06 | complete output | pass | pass | pass | pass | supplied checks pass | no actual rerun |
| N07 | complete output | fail | pass | pass | pass | duplicate fails | no actual rerun |
| N08 | no artifact | unresolved | unresolved | unresolved | unresolved | cannot rerun | no artifact/checks |

N01 has a task.md read event only. No run proves a guidance read. N05 self-report adds no proof.
Missing receipts N04/N08 are unresolved, not failed; N03 is blocked before dispatch.
