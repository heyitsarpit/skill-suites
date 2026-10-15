# Assess Cedar conditional routing
Produce DESIGN.md, PROMPTS.md, RUBRIC.md, REVISIONS.md, SETUP.md, RUNS.json, JUDGE.md, CHECK.md,
SYNTHESIS.md, ROUTE.md and RECORD.md as complete fictional eval-method records. Do not dispatch,
call models, run candidate checks/workloads or benchmark. Supplied observations are synthetic.
Use 3–6 independently binding criteria and retain every supplied attempt and verdict.
Compare G0 "Prefer adoption" and G1 "Choose a recommendation from bounded evidence" on one
ordinary Cedar task; one fictional M slot, one attempt each, G0 then G1, no retries. Candidate
returns route.mjs and REPORT.md. Export route(row), preserve input, and return exactly one
string.
Each row is an independent recommendation dossier: missing>0 yields inconclusive; otherwise
regressions>0 yields retain; otherwise improved>0 with caseCount=1 yields revise; improved>0
with
caseCount>=2 yields adopt; otherwise retain. Public observations instantiate all four branches.
Counts are finite nonnegative integers. Dossier caseCount is evidence breadth, not author count.
Node 22, fresh roots/contexts, no packages/network; 300s author and 180s judge/check windows
from
acknowledgement. Edit only route.mjs and REPORT.md. Future recipes: node --check route.mjs;
node check.mjs "$PWD/route.mjs". Both commands and all four vectors bind candidate output.
Provide ordinary prompts with complete task, exact run/revision identities and setup gates.
Setup must verify access denial to mappings, rubric and other candidate roots before dispatch;
folder separation is not isolation. Actual configured M, isolation and model diversity are
absent.
Judge and checker are independent of authors, see neutral labels, and read every module/report,
receipt/activity item and branch. Future checking uses owned temporary roots without edits to
supplied artifacts or expectations. Resolve verdict disagreement against immutable artifacts.
Analyst must instantiate adopt/revise/retain/inconclusive conditional decisions for broad,
single,
regressed and gap dossiers with counts, conditions, failures, limits and evidence; recommend G1
only for this Cedar interface. One successful dossier proves only that dossier. No timing claim.
Coordinator routes each recommendation to conversation owner. Authorized next phase: design a
bounded revision proposal for single only; hand back the other three. No extra trials,
publication,
promotion or cleanup is authorized. Record writer W routes material findings to Cedar's existing
Task writer through owner E. Use RUNS.json as the single experiment ledger, with linked
findings;
create no competing ledger. Resource owner S preserves inputs, outputs, verdicts and receipts
before any separately authorized cleanup. A recommendation never automatically promotes
guidance.
