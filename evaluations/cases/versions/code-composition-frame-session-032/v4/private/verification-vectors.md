# Public contract entailment

- V1: `read(2)` over verified ABC returns AB then C without another pull; the next read observes
  header EOF. Both snapshots survive later reset.
- V2: reset with BC buffered and F1 accepted discards BC and marker acceptance; a markerless new
  source is rejected before its bytes are published.
- V3: block failure cause C becomes `FrameInvalid` with identity retained; repeat is the same
  terminal with no pull. Reset to F1/plain Z permits Z to be read.
- V4: a complete target wins over EOF or custom terminal, consuming it. Incomplete custom error
  wins with identity; otherwise only zero-byte next-header EOF is clean, while partial header or
  incomplete body is truncated.
- V5: invalid size preserves buffered data. Checksum and marker failures publish no bytes;
  unknown kind is unsupported. Terminal outcomes stay sticky until reset.
- V6: preview makes no pulls. Repeated runs use fresh supplied sources and sessions, return
  immutable indexed results, and continue after read failures. Missing sources and invalid or
  overlong sequences fail before pulls.

Every item is fixture behavior in `public/current.md`, not an upstream Snappy guarantee.
