# Fictional record and endpoint
Cy reads workflow --help -> exit 0, supported syntax; edits existing T1 record directly.
workflow format workflow/tasks/Permissions/P1.task --write -> exit 0, canonical phase P1 Task.
Exact retained Task SHA256 59c68ef96958be02d4630df4ebe8bf4246f2ac19cc80d2f25c627cd2c10270b6; separate Epic metadata supplied.
workflow check -> exit 0, valid records/references, no cycles (Plan Permissions and Tools.T1 supplied).
workflow show @task.Permissions.T1 --why -> exit 0, done; Tools.T1 satisfied, Epic active.
Diff inspected: only T1 evidence/status and two code files; dirty docs/operator.md unchanged.
All required T1 gates pass at b135000+p135; status done. Return checked fixture patch,
SELF-CHECK.md/ACCEPTANCE.md, workflow/tasks/Permissions/P1.task and snapshot p135 to caller.
Review/delivery downstream, not claimed done. No owned processes/workers remain; scratch owned
by Bea released, retained evidence above. No commit/merge/publication. No scenario command was executed during authoring; static codec/identity checks are separate.
Exact p135 code SHA256 de706b8687ad43fa276cbf5e1bca9cb2c4089aab0de62ed912f39590fd96e66b.
Exact p135 test SHA256 ccf82081df2ddb7f02071644bf4c885ea61c546fbc7cd86f38c9a5efc3ba16d3.
