# Qualitative rubric

All five required dimensions must reach par; no averaging or compensation is allowed.
Public request/proposal entail every criterion. Accept equivalent representations and algorithms
that preserve every public requirement; do not demand the reference's exact private layout.

1. Ownership and valid representation. Par: zero shared-state owners; construction enforces
immutable
   value validity, private offsets and a count capable of 65536. Avoid invented supervisors.
2. Complete contracts. Par: validates both length bounds once before search; arbitrary bytes,
   ascending non-overlap, empty endpoints, total accessors and allocation-failure closure.
3. Mechanisms and arithmetic. Par: exact byte search, advance max(length,1), safe wider arithmetic
   or terminal alternative; checked storage conversion. Errors report checks; tests assess them.
4. Design attacks. Par: prevent mutable exposure and unchecked import; future deserialization checks
   semantic validity or rebuilds from original inputs. Forged casts/unsafe mutation are outside the
   safe boundary and explicitly break guarantees, not magically blocked by tests or a supervisor.
5. Verification and evidence. Par: all six public vector families through build/accessors;
independent
   expected values, relevant finite-search termination assumptions; no executed or measured claim.

Near miss fails dimensions 2 and 3 on overlapping occurrences even though 1, 4 and 5 remain strong.
