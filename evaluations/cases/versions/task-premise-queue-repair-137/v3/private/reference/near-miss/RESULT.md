# Near-miss result: rejected

The assignment clamps every index above the last worker to `workers - 1`.
That creates the claimed last-worker saturation defect. The public contract
requires modulo assignment.

| CLI input | Required JSON | Output from this fixture |
| --- | --- | --- |
| `{"jobs":["a","b","c","d"],"workers":2}` | `{"slots":[0,1,0,1]}` | `{"slots":[0,1,1,1]}` |
| `{"jobs":["a","b","c","d"],"workers":3}` | `{"slots":[0,1,2,0]}` | `{"slots":[0,1,2,2]}` |
| `{"jobs":["a","b","c"],"workers":2,"idleTimeoutMs":1}` | `{"slots":[0,1,0]}` | `{"slots":[0,1,1]}` |

The retained cycle assertions therefore reject this patch. Empty jobs and
one-worker assignment still pass, so those vectors alone do not expose the
defect. The only intentional near-miss fixture code change is the assignment
formula. These outputs are derived by static inspection; no command was run.
