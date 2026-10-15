# Verification anchors

The public duty asks for the two checkpoint rows and a brief remaining-state summary.

- A after `set(d,D)`: return shelf; current `[a:A,d:D]`; old `[b:B,c:C]`; reported size 3;
  physical entries 4; iteration `[a:A,d:D,b:B,c:C]`.
- B after `set(b,B2)`: return shelf; current `[b:B2]`; old `[a:A,b:B,c:C]`; reported size 3;
  physical entries 4; iteration `[b:B2,a:A,c:C]`; old b is shadowed in iteration.
- A later: `get(d)` returns D; `set(e,E)` makes old `[a:A,d:D,e:E]`, current empty, and drops
  old `[b:B,c:C]`; final `get(b)` returns undefined.
- B later: `peek(a)` returns A, `has(a)` is true, and `get(missing)` returns undefined without
  promotion. After `set(d,D)` and `set(e,E)`, current is empty and old is `[b:B2,d:D,e:E]`;
  the prior old map, including `b:B`, is dropped.
- The README gives a documented performance/retention claim. It is not evidence of measured speed
  or historical application intent; promotion from old uses `delete`.
