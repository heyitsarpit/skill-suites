# Publicly entailed vectors

V1 A: A,B,W,X then A,W,X; B: C,D. Phase-local capture, not cancellation or global capture.
V2 Invalid values/65th registration/129th new receipt: rejection, unchanged state. Existing
identical receipt at capacity accepted; changed content rejected.
V3 Pending credit commit with lost response: replay same key, one credit, CreditConfirmed.
V4 CreditConfirmed before any notice versus after notice commit/lost response: local state is
identical; replay send is required in both, one notice, Done. Discriminates the near miss.
V5 Admission lost response, retry coalescing, removal after Accepted, acknowledge and shutdown:
no second record, retained effect obligation, only Done removed, no calls after shutdown returns.
All are derived targets, not executed observations.
