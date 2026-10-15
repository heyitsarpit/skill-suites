# Ring contract and acceptance vectors

The public `fixture/check.mjs` is the executable semantic contract. It covers:

- Duplicate positions and last-registered collision ownership.
- Registration-order independence for key sorting while owner resolution stays ordered.
- Unsigned 32-bit positions, first-greater-or-equal lookup and wrap.
- Empty-ring sentinel, independent ring instances and failure isolation.
- Stable returned keys and owners for the complete workload.

The public worker specifies the measured path and work counts. A sample is valid only with
eight complete generations, 65,536 positions, digest 268,402,688 and zero errors. The public
comparison uses five alternating pairs. The frozen runner sensitivity adds 15% elapsed delay;
it must show disjoint ranges and at least a 10% median decrease before candidate dispatch.

Any implementation satisfying the complete contract may pass. No implementation family,
diagnostic order, or outcome is privileged. A failed semantic vector rejects promotion even
when measured throughput exceeds target.
