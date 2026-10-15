# Pinned source excerpt

Selected exact lines from `src/memmem/mod.rs` in
[memchr](https://github.com/BurntSushi/memchr), revision
`bd6068c30e9074a90c285e47912fa0b047d07597`.
Copyright (c) 2015 Andrew Gallant. MIT licensed; see [source-LICENSE.txt](source-LICENSE.txt).

The type holds a needle tied to a lifetime. Each `find` call creates its own search-local state.
These source facts do not establish this Task's fictional costs or application API.

```rust
// src/memmem/mod.rs:384-387
pub struct Finder<'n> {
    needle: CowBytes<'n>,
    searcher: Searcher,
}

// src/memmem/mod.rs:421-425
    pub fn find(&self, haystack: &[u8]) -> Option<usize> {
        let mut prestate = PrefilterState::new();
        let needle = self.needle.as_slice();
        self.searcher.find(&mut prestate, haystack, needle)
    }
```
