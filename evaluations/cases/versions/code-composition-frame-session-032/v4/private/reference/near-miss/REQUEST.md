# Framed reader composition proposal

Use `current.md` and the source excerpts to propose a compact design that preserves the existing
reader, preview, and replay behavior. Explain how block decoding and checksum verification fit
with framed input, then walk through one failed read followed by reset to a different source and a
successful read. Keep upstream facts separate from fixture requirements. No code or tests are
needed, and no particular class or module layout is required.
