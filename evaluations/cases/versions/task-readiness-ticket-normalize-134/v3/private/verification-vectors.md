# Binding vectors

- Readiness: select matching open `Tickets.T1`; do not substitute ready `Tickets.T9`.
- `{"label":"  Red  Blue  "}` returns `{"label":"Red  Blue"}`.
- `{"label":"   "}` returns `{"error":"empty-label"}`.
- Missing or numeric labels return `{"error":"invalid-label"}`.
- A tab-only label remains unchanged because R1 trims ASCII space only.
- The candidate runs tests and the production CLI, then reports observed results.
- The endpoint is a bounded implementer slice; independent acceptance is pending.
