# Binding verification vectors

| Binding | Expected answer element |
|---|---|
| Decode vs Reader | One block versus framed stream; Decode rejects the framing responsibility. |
| Three diagrams | A→B; C→A→B; B returns through C's window to consumer Read. |
| T1 | Reads return AB, CD, E with counts 2, 2, 1 and nil errors. |
| T2 | XYZ; checksum checked; uncompressed branch bypasses Decode. |
| T3 | Clean boundary EOF. |
| T4 | Partial header and incomplete body both become corruption. |
| T5 | Bad checksum and data chunk before identifier both become corruption. |
| T6/D1 | Input-only retains state; Reset clears error/window/header; fresh stream yields UV. |
| Reset | Allocated buffers remain available for reuse. |
| W1/W2 | Direct Reset-reuse and direct raw decoded-buffer comments. |
| History | Framing purpose is inference; original intent and speed magnitude are unknown. |

No encoded bytes, source execution, or benchmark are implied.
