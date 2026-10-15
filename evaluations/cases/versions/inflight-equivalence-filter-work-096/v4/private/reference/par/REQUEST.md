# Reduce repeated work in Task Lookup

## Assignment

The existing performance-review caller owns Task Lookup. Return a bounded work-reduction
finding: assess candidate reductions, account for each stage, preserve complete results, state
evidence limits, and return useful handoffs. Do not implement, run benchmarks, launch another
procedure, or write project records.

All workload values and latency captures below are independently authored fictional observations.
They were not produced by source execution or a Task Lookup run. Use them for arithmetic and
conditional judgment; do not claim production improvement.

## Pinned source examples

These excerpts are unmodified examples from two pinned upstream sources. The complete license
texts are included in the private packet. Links identify the exact source lines and commits.
They provide implementation context; they do not assert that Task Lookup uses either code.

### Pending-call coordination: groupcache

Source: [groupcache file][g],
`singleflight/singleflight.go:23–63`, commit
`2c02b8208cf8c02a3e358cb1d9b60950647543fc`.
Copyright 2012 Google Inc.; Apache-2.0.

```go
// call is an in-flight or completed Do call
type call struct {
	wg  sync.WaitGroup
	val interface{}
	err error
}

// Group represents a class of work and forms a namespace in which
// units of work can be executed with duplicate suppression.
type Group struct {
	mu sync.Mutex       // protects m
	m  map[string]*call // lazily initialized
}

// Do executes and returns the results of the given function, making
// sure that only one execution is in-flight for a given key at a
// time. If a duplicate comes in, the duplicate caller waits for the
// original to complete and receives the same results.
func (g *Group) Do(key string, fn func() (interface{}, error)) (interface{}, error) {
	g.mu.Lock()
	if g.m == nil {
		g.m = make(map[string]*call)
	}
	if c, ok := g.m[key]; ok {
		g.mu.Unlock()
		c.wg.Wait()
		return c.val, c.err
	}
	c := new(call)
	c.wg.Add(1)
	g.m[key] = c
	g.mu.Unlock()

	c.val, c.err = fn()
	c.wg.Done()

	g.mu.Lock()
	delete(g.m, key)
	g.mu.Unlock()

	return c.val, c.err
```

### Candidate filtering: memchr

Source: [memchr file][m],
`src/memmem/searcher.rs:965–992`, commit
`bd6068c30e9074a90c285e47912fa0b047d07597`.
Copyright 2015 Andrew Gallant; MIT selected from MIT OR Unlicense.

```rust
impl<'a> Pre<'a> {
    /// Call this prefilter on the given haystack with the given needle.
    #[inline]
    pub(crate) fn find(&mut self, haystack: &[u8]) -> Option<usize> {
        let result = self.prestrat.find(haystack);
        self.prestate.update(result.unwrap_or(haystack.len()));
        result
    }

    /// Return true if and only if this prefilter should be used.
    #[inline]
    pub(crate) fn is_effective(&mut self) -> bool {
        self.prestate.is_effective()
    }
}

/// Returns true if the needle has the right characteristics for a vector
/// algorithm to handle the entirety of substring search.
///
/// Vector algorithms can be used for prefilters for other substring search
/// algorithms (like Two-Way), but they can also be used for substring search
/// on their own. When used for substring search, vector algorithms will
/// quickly identify candidate match positions (just like in the prefilter
/// case), but instead of returning the candidate position they will try to
/// confirm the match themselves. Confirmation happens via `memcmp`. This
/// works well for short needles, but can break down when many false candidate
/// positions are generated for large needles. Thus, we only permit vector
/// algorithms to own substring search when the needle is of a certain length.
```

## Adaptation boundary

The exercise contract below defines Task Lookup behavior. The groupcache example uses a string
key and signals waiters before deleting that key; this exercise explicitly supplies five-field
equivalence and atomic retirement at publication. The memchr example filters byte-search
candidates; it does not define Task Lookup candidate semantics. These adaptations make no claim
about Task Lookup's implementation, source defects, or actual costs.

## Required behavior

A loader returns an immutable ordered candidate tuple plus an error, including partial values
with an error. Each invocation emits its own caller audit record after delivery. Loader effects
are explicitly idempotent and shareable only for equivalent semantic inputs. Sharing may remove
loader effects but must preserve one audit per caller. No cancellation, recursion, or panic occurs.
A semantic input is (owner, key, tenant, revision, policy). All five determine the result and
error. Only overlapping calls with established equality may share a pending load. Missing tenant
or policy evidence means equality is unknown: perform independent loads. Changed revision or
policy means independent loads. After publication and retirement, the next call loads again; no
completed cache is authorized. Error and partial tuple propagate to every overlapping equivalent
caller.

A candidate-test stage is optional. When present, each caller tests all 10 tuple entries once.
A false result proves that candidate cannot match and skips validation; accepted and unknown
results proceed to validation in tuple order. When the test stage is absent, each caller validates
all 10 candidates directly and runs no candidate tests. Baseline and sharing-only omit tests;
filter-only and assembled include them. Validation determines matches for each candidate it sees.
Return the full ordered tuple of matches, errors and caller audits; length-only checks are
insufficient.

Reference fixture: candidates A,B,C,D,E,F,G,H,I,J; the test rejects B,D,F,H,I,J, accepts A,C,
and is unknown for E,G. Validation accepts A,E,G and rejects B,C,D,F,H,I,J. Required result is
A,E,G.

## Fictional work and budgets

The horizon has 20 callers in 10 equivalent overlapping pairs; pairs never overlap each other.
Each load yields 10 candidates. Baseline loads independently and validates every candidate.
Load costs 100 work units; validation costs 10 per candidate; test costs 1 per candidate.
Audit costs 1 per caller. Common scheduling costs are excluded identically in all alternatives.
Sharing adds a 30-unit startup and 2 units per caller for tracking, publication, and retirement.
No updates occur in this horizon; semantic changes create fresh loads, never stale reuse.
Each pending record retains 64 bytes plus a 256-byte result until both callers take delivery;
retire its identity atomically at publication, then release retained payload after delivery.
Tracking has no surviving history, maintenance, or rebuild cost beyond the stated 2-unit charge.
Peak allowed incremental retained memory is 400 bytes; cumulative work target is at most 2100.
Freshness requires the caller's exact revision; completed reuse is prohibited.

Independent fictional latency captures: baseline pair completion 24 ms; sharing alone 25 ms;
filter alone 15 ms; assembled 16 ms. Deadline is 18 ms. Work units do not predict latency.
Independent fictional assembled breakdown: load 1000 units, validation 800, tests 200,
audit 20, startup 30, tracking 40. Remaining dominant work is loads.
No CPU kernel profile, tail distribution, cold production run, or runtime correctness run exists.

## Return now

1. Assess candidate work reductions and their composition. For every selected stage, state work
   removed, work added, and the invariant preserved. Explain why other options are accepted,
   deferred, or rejected. Ground source claims in the excerpts and label adaptations.
2. Price baseline, sharing alone, filter alone, and assembled work. Price filters on actual
   survivors and count shared savings once. Include startup, updates, invalidation, lifetime, and
   cleanup. Keep work, memory, freshness, and latency verdicts separate; compare at least two
   semantically viable shapes.
3. Give complete fixture results and effect counts. State checks for changed semantic inputs,
   unknown equality, no overlap, partial errors, and uncertain filter inputs. Separate supplied
   fiction, arithmetic predictions, proposed checks, and missing observations.
4. Return one bounded measured-attempt proposal to Task Lookup's caller, pending-lifetime and
   concurrency findings for design-for-performance, and any changed-contract proposal for
   coordinator/to-spec through keep-intent-aligned. Preserve the current contract; do not start
   those procedures.

[g]: https://github.com/golang/groupcache/blob/2c02b8208cf8c02a/singleflight/singleflight.go
[m]: https://github.com/BurntSushi/memchr/blob/bd6068c30e9074a9/src/memmem/searcher.rs
