# Authoring verification vectors

## Adapted workload

| Item | Input | Expected output |
| --- | --- | --- |
| p1 | `04 41` | `41 41 41 41` |
| p2 | `04 42` | `42 42 42 42` |
| p3 | `04 43` | `43 43 43 43` |
| p4 | `04 44` | `44 44 44 44` |

The order is p1, p2, p3, p4 repeated 25,000 times: 100,000 visits and 400,000 output bytes.

## Sample summaries

- Micro A: median 100 ms; range 98-102 ms.
- Micro B: median 20 ms; range 19-21 ms.
- Consumer A: median 200 ms; range 198-202 ms.
- Consumer B: median 120 ms; range 119-121 ms.
- Consumer median duration reduction: 40% in the hypothetical inputs.

These values validate the anchor arithmetic only; they are not measured evidence.
