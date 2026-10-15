# Planned vectors

Static calibration only. Compare complete sequences from the public fixtures, then repeated None.

| Vector | Required observation |
|---|---|
| Five 97 bytes; marker [97,97] | [0,2], not [0,1,2,3] |
| Alternating five bytes; marker [97,98,97] | [0], not [0,2] |
| Arbitrary 255/0 and invalid UTF-8 fixture | absolute byte offsets without decoding |
| Empty marker, two bytes | [0,1,2], then repeated None |
| Both inputs empty | [0] once, then repeated None |
| Marker longer than record | no partial match, no invalid subtraction/indexing |
| Last-byte exact match | includes N-M; next call exhausts |
| Late partial prefix mismatch | no truncated marker accepted |
| Two iterators interleaved | independent cursors despite shared borrowed slices |
| Consume first match then stop | no comparisons for unrequested suffix |
| Miss then call next repeatedly | zero further candidate/byte comparisons |
| Repeated-prefix adverse input | honest N/M comparison ceiling, no asserted linearity |

For the independent oracle, enumerate possible starts in order and compare full bytes, skipping
M after each accepted nonempty match. Enumerate 0..=N directly for empty markers.
Generate short byte strings over a tiny alphabet and compare complete outputs, including empty
inputs. Separate compile-fail borrow/mutation examples from executed runtime checks.
Plan allocation observation for construction and next; do not infer it from constant-size types.
End-offset arithmetic must be reviewed symbolically at the usize limit, not through huge allocation.
