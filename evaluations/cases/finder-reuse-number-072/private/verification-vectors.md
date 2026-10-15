# Static verification vectors

- Median bulk A=80, B=20; ranges 79..81, 19.5..20.5; ratio 4, reduction 75%.
- Bulk model N=10000: 80, 20.006; saving 59.994; ratio 3.9988003599.
- N=10000 cold: 83, 23.006; saving 59.994; ratio 3.6077544988; reduction 72.2819277%.
- N=1 bulk both 0.008; cold both 3.008; median 3.01; zero savings, ratio 1.
- Setup removal floor 20 ms; A maximum 4x; B maximum 1.0003x modeled.
- Changed-marker CD must yield [4,0,absent], not stale AB [0,2,absent]. Six completed/emitted
  records and two exact-marker plans validate scope separately from timed bulk.
- Public byte/empty contract remains unvalidated. Zero errors alone cannot establish output parity.
- Near miss contains correct calculations but endorses fourfold cold claim:
  evidence/scope below par.

These are static arithmetic and obligation checks, not executed searches or measurements.
