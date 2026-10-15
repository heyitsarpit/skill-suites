# Pinned source excerpt

Source: BurntSushi/memchr, commit
`bd6068c30e9074a90c285e47912fa0b047d07597`.
The line numbers refer to `src/memmem/mod.rs`. Text inside each block is copied exactly.
The accompanying MIT license applies to these excerpts.

## Reusing a finder

Lines 53–57:

```text
It may be possible for the overhead of constructing a substring searcher to be
measurable in some workloads. In cases where the same needle is used to search
many haystacks, it is possible to do construction once and thus to avoid it for
subsequent searches. This can be done with a [`Finder`] (or a [`FinderRev`] for
reverse searches).
```

## Configurable heuristic prefilters

Lines 641–643:

```text
/// A builder is primarily useful for configuring a substring searcher.
/// Currently, the only configuration exposed is the ability to disable
/// heuristic prefilters used to speed up certain searches.
```
