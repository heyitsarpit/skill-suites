# Public binding vectors

| Public binding | Complete par point | Required criterion |
|---|---|---|
| E1/E2 and interface question | Opening, block stage and extraction stage | 1, 2 |
| Diagram A → B | First diagram and block length explanation | 2 |
| Add C | Second diagram and checksum extraction | 2 |
| Return edge | Third diagram, decoded window and consumer refill | 2 |
| T1 | AB/CD/E, 2/2/1, nil errors, next read refills | 2 |
| T2 | XYZ, checksum verified, Decode bypassed | 2 |
| T3 | Clean next-header boundary yields EOF | 3 |
| T4 | Partial header and incomplete body yield corruption | 3 |
| T5 | Wrong checksum and missing first identifier yield corruption | 3 |
| E3/D1/T6 | Both reset paths yield UV; error/window/header cleared; buffers kept | 3 |
| W1/W2 | Direct reuse and raw-buffer rationale | 4 |
| W3/W4/D1 | Structural inference, shallow-history gap, illustrative change | 4 |
| One-shot learner request | Full explanation now, no imposed turn or implementation | 5 |

Values follow supplied valid abstract payloads; no invented encoded bytes or executed claims.
