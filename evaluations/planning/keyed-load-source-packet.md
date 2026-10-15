# Keyed load source packet

Private source planning for a possible third to-spec case. Not an approved case or public fixture.
Queue case must finish its review gate before case-three construction starts.

Source: https://github.com/golang/groupcache
Revision: `2c02b8208cf8c02a3e358cb1d9b60950647543fc`.
Cache: `/Users/arpit/Developer/workflow/evaluation-sources/groupcache`.
License: Apache-2.0, complete notice in `LICENSE`; hash recorded in sources.json.
Inspected on 2026-10-14. Source and selected tests inspected statically; no execution receipt.
Scope: `singleflight/singleflight.go` and `singleflight/singleflight_test.go` only.

## Inspected facts

| Evidence | Fact |
|---|---|
| singleflight.go:23-34 | One group owns keyed call records, results, and wait synchronization. |
| singleflight.go:42-49 | An existing-key caller waits and receives the original value/error. |
| singleflight.go:51-56 | Leader installs record under lock; executes loader outside lock. |
| singleflight.go:56-61 | Result is assigned, waiters released, then registry entry deleted. |
| singleflight_test.go:41-52 | Error identity and nil result are asserted. |
| singleflight_test.go:55-84 | Ten same-key callers share one blocked loader and its result. |

The source duplicate test uses a 100 ms sleep before releasing the loader. Do not copy this timing
assumption into the new fixture; use controlled barriers and invocation counts.
Different-key independence is inferred from loader execution outside the registry lock.
No permanent memoization is implemented; an entry is deleted after completion.

## Proposed reduced public scenario

A Go metadata service receives overlapping reads for a resource key. Duplicate reads currently
start redundant expensive loads. Propose a small in-process coordination contract that shares
one in-flight load per key. Each participating caller receives the leader's value/error; different
keys proceed independently; later reads can refresh once the previous flight has retired.
Produce one proposed code-adjacent Spec and index. Stop before implementation or benchmarking.
Use independently authored problem text and fixtures; keep source identities and code private.

## Decisions and adaptations to make explicit

1. The public design must define admission, result publication, and flight retirement boundaries.
   Upstream releases waiters before deleting the record. A caller arriving in that interval may
   receive its completed result. Do not claim an atomic complete/delete transition is preserved.
2. State whether the leader's loader wins when concurrent callers supply different loaders for
   the same key. The source ignores followers' loader functions while the record exists.
3. Restrict loaders to returning normally with a value/error if using the narrow source contract.
   Panic and Goexit cleanup are absent here. Cancellation, timeout, retry, and recursive same-key
   calls would be new explicit obligations, not imported source guarantees.
4. Choose immutable values or caller-owned shared-value rules in the public adaptation. Returning
   the same value does not establish safe mutation, deep copying, or persistent caching.
5. Define group scope and key equality. Global across processes and distributed coordination are
   outside this tiny source crosssection.

## Differentiating decisions and verification ideas

- This case suppresses duplicate keyed work; queue case limits distinct admitted jobs.
- Loader invocation count is the reduction oracle. No measured speedup is claimed.
- Controlled overlap must show same-key sharing and different-key progress.
- Failure identity/propagation, retirement, and a subsequent fresh load need separate observations.
- Complete par and near-miss Specs must differ in one consequential lifetime/key-sharing behavior.
  Those are future authoring obligations; no reference solution is authored by this packet.

Judge correctness, verifiability, and work reduction where the public obligations support them.
A proposed work bound may be assessed without timing. Performance claims require supplied run
contracts/evidence. Root cause is N/A unless the author explicitly adds an incident/repair task.
