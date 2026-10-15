# Complete manual calibration

Both ANSWER anchors are complete five-section fictional reports. Each reference REQUEST is
byte-identical to `public/request.md`. No candidate trial, Decode execution, or benchmark
occurred. The independent cost ledger is the canonical arithmetic cross-check.

## Par and near-miss scores

The par answer reaches par on C1-C5. The near miss reaches par on C1-C3 and C5, and is
insufficient only on C4. The sole meaningful answer difference is the B publication rule:
par gives consumers independent owning bytes before scratch reuse; the near miss publishes a
borrowed scratch view and reuses its bytes while consumers retain them. This contradicts the
public B lifetime and held-first-output vector. All arithmetic, other branches and future vectors
remain the same.

## Public obligation map

- C1: section 1 covers A/B/C/D counts, schedules, horizon bytes, backing-byte budgets,
  startup scopes, immutable sources, consumer lifetimes and fictional-input status.
- C2: section 2 and the A copy comparison in section 3 match `cost-ledger.md`.
  A uses 7,400/7,500 us direct and 6,212/6,312 us reuse; both peaks are 80 KiB.
  B uses 296 us / 320 KiB direct or pooled, and 380 us / 384 KiB for owning copies.
  C uses 740/673 us for direct/ingress if the source slab is preexisting, or 752/685 us
  if its initial 12 us setup is inside the import. Both readings preserve 128/80 KiB peaks.
  D remains symbolic, including len/cap, retained-old and release-first bounds.
- C3: A selects serialized reuse only within its stated horizon. B selects direct allocations
  or permits four leases, and rejects owning copies against both limits. C reports no
  current-contract choice that meets both limits; either ingress estimate is conditional on
  an explicit source-lifetime change. D selects no winner.
- C4: section 4 gives exact bytes/order and calls for ABCD then WXYZ; retained-first and
  release-before-reuse lifetimes; overlap handling; valid empty output; explicit error with
  no publication; zero Decode calls for admission rejections; cancellation cleanup; and four
  leases blocking a fifth admission.
- C5: section 5 gives the unperformed 30-minute plan, at most five alternating complete
  passes per side/workload, pinned conditions, A cold/warm and B/C/D warm scopes, exact
  successful counts/bytes, separate invalid, size-limit, allocation-failure and cancellation
  groups, medians/ranges, latency and resource observations, profiles separate from timings,
  stopping gates and caller handback.

## Fidelity and scope

The public packet contains all API facts needed for the design. Source attribution is private
and claim-to-line mapped in `provenance.md`; no public source excerpt is needed. Costs,
workloads, limits, ownership policies and expected vectors are explicit fictional task inputs,
not Snappy measurements or guarantees. Neither anchor claims performance results or authorizes
execution. The C no-fit result follows from the public immutability, non-overlap, output-size and
96 KiB constraints, not from assuming the synthetic costs are upstream data.
