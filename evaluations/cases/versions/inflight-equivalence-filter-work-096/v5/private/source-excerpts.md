# Archived source excerpts

Copied byte-for-byte from the v4 candidate packet. The two code excerpts below retain their original line ranges, pinned revisions, source links, attributions, and license statements. They are private provenance material and are not part of the candidate-facing request.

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

