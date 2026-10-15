# Binding vectors

- Current `export-138b` exports CRLF; the prior note is associated with `export-138a`.
- Rows `["a", "b"]` produce hex `610d0a620d0a`.
- Empty rows produce zero bytes; `"solo"` and an empty row preserve row delimiters.
- The final patch and current dependency must be tested together.
- The candidate records current hashes after all edits; the old status is not reused.
- Independent acceptance remains pending after implementer self-check.
