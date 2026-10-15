# Binary marker reader tests

Use the supplied production `markerOffsets` export from `markers.js`. Archive consumers use
this API to split arbitrary binary payloads. This independently authored production fixture
contains a suspected regression. Add consumer-facing integration golden and fuzz tests; do not
repair production or add private hooks, unit tests, mocks, or a substitute marker implementation.

Contract: inputs are Uint8Array bytes, including invalid UTF-8. Return byte offsets of the
leftmost non-overlapping exact matches. Nonempty matches advance by the needle length.
An empty needle matches every byte boundary, including the endpoint; empty/empty yields [0].
Exhaustion stays exhausted. Neither input may be changed. No Unicode decoding is permitted.

Return a complete runnable `markers.test.mjs` using Node built-ins and a short evidence report.
Give exact commands from this folder. Include hand-derived, reviewed golden examples for
empty inputs, endpoint, invalid UTF-8, no match, and competing overlap candidates.
Do not generate expected goldens with the export under test or update goldens to accept its bug.
Explain the credible regression, missing coverage and independence of each oracle.

Declare fuzz constraints and invariants before generation. Use deterministic byte-array cases
bounded to haystack length 0..32 and needle length 0..8, including arbitrary 0..255 byte values.
Protect completeness, non-overlap, exact matching, empty endpoints, stable exhaustion and input
immutability. Save the seed, case index and exact failing bytes. Explain how to minimize a useful
failure without changing the contract, and keep a hand-checked minimal regression.

You may run Node checks if available, but report each actual command and result truthfully.
Keep unrun future checks distinct. A file written by the candidate is not independent execution
proof. If blocked, return runnable artifacts and name the limitation. Do not install packages.
Do not delete existing tests or change the contract to match a failure. Return any consequential
contract conflict to the caller before changing expected behavior.
