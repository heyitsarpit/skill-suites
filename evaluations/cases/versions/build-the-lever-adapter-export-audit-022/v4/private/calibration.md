# V4 reference calibration

The par covers the one-branch audit task with an independently derived Alpha row, a complete
report oracle, clean and simultaneous-kind-plus-target checks, and input preservation. Its
reference audit and verifier use the existing Branch A artifacts from v3; the public complete
`audit-ready.mjs` solution has been removed. Historical Node receipts apply to the same fixture
copy and tools. They are reference executions, not candidate trials.

The near miss has one consequential defect: its `else-if` skips a target issue when kind is also
wrong. Its report omits Gamma's `target:connect`, so the full oracle comparison fails. This checks
independent issue reporting without a second candidate branch.

Valid implementations may use loops or maps if report order, sorted issue strings, independent
issues, hand evidence, selected vectors and input preservation match. Neither historical execution
nor this static revision establishes upstream compatibility or release readiness. Eight-minute
candidate completion has not been measured.
