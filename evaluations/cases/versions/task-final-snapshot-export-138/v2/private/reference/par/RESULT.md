# Expected handoff

Calibration target, not a live execution record.

- The old status note is bound to `export-138a`; the current dependency is from `export-138b`.
- Use `newline` from the current `dialect.mjs` in the production output path.
- Run tests, direct CLI checks, syntax checks, then the supplied snapshot command on the final
  files.
- Report the observed commands and hashes; do not reuse the older status as current evidence.
- Independent acceptance remains pending after the implementer self-check.
