# Fictional record and endpoint
Cy reads workflow --help -> exit 0, supported syntax; edits existing T1 record directly.
workflow format workflow/tasks/Tickets/P1.task --write -> exit 0, canonical Task.
workflow check -> exit 0, valid records/references, no cycles (Plan Tickets and Tools.S1 supplied).
workflow show @task.Tickets.T1 --why -> exit 0, done; S1 satisfied, Epic active.
Diff inspected: only T1 evidence/status and two code files; dirty docs/operator.md unchanged.
All required T1 gates pass at b134000+p134; status done. Return checked fixture patch,
SELF-CHECK.md/ACCEPTANCE.md, workflow/tasks/Tickets/P1.task and snapshot p134 to caller.
Review/delivery downstream, not claimed done. No owned processes/workers remain; scratch owned
by Bea released, retained evidence above. No commit/merge/publication. Actual authoring executed none.
