# V3 reference calibration

The par reaches every rubric dimension in both branches. Branch A builds the missing metadata
audit and uses an independently derived alpha row and full oracle. Branch B inspects and reuses
the complete supplied audit; it does not duplicate it. Actual anchor receipts show exit 1 for the
intentional fixture gaps, exit 0 for each verifier, identical rerun bytes and unchanged inputs.

The near miss differs by one consequential behavior: its Branch A `else-if` suppresses a target
issue when kind is also wrong. The report drops gamma's `target:connect`, and its verifier exits 1
against the independent oracle. D1 and D4 remain par; D2 and D3 fail because the audit is wrong and
the required independent check exposes it. Branch B remains adequate and passes its verifier.

Valid alternatives may use loops, maps or another small verifier if the report order, independent
issues, hand evidence, vectors, input preservation and no-publication boundary remain exact.
Neither anchor execution is a candidate or model trial. Execution receipts establish only behavior
on the synthetic fixture; they do not establish upstream compatibility or package readiness.
