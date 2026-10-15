# Binding vectors

- The matching `Permissions.T1` is ready and R1 design is settled.
- Normalize `  Read  Write  ` to `Read  Write`.
- The key path for that input is `permission:Read  Write`.
- Preserve tabs; trim only U+0020 at the token edges.
- Empty normalized values return `empty-token`; missing or non-string values return
  `invalid-token`.
- Both public paths reuse `normalizePermission`; the candidate runs final tests and CLI checks.
