# V6 reference calibration

The par covers the bounded audit task with independently derived Alpha findings, a full semantic
oracle, clean and simultaneous-kind-plus-target checks, and input preservation. Its reference audit
and verifier use the existing v3 Branch A artifacts. Their `{adapter, issues}` JSON rows and their
ordering are one valid example only; neither representation nor ordering is a candidate gate.
Historical Node receipts apply to the same fixture copy and tools. They are reference executions,
not candidate trials.

The near miss has one consequential defect: its `else-if` skips a target finding when kind is also
wrong. Its semantic findings omit `target:connect` for Gamma, so comparison with the full oracle
fails regardless of report representation or finding order. This checks independent issue reporting
without a second candidate branch.

Valid implementations may use loops or maps and may choose another report representation. Judge
semantic findings and required evidence; do not require a report schema, row order, issue order or
sorted strings. Neither historical execution nor this static revision establishes upstream
compatibility or release readiness. Eight-minute candidate completion has not been measured.
