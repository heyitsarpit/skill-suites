# Exact upstream semantic excerpt

Source: `evaluation-sources/memchr/src/memchr.rs:5-13` at
`bd6068c30e9074a90c285e47912fa0b047d07597`.

```rust
/// Search for the first occurrence of a byte in a slice.
///
/// This returns the index corresponding to the first occurrence of `needle` in
/// `haystack`, or `None` if one is not found. If an index is returned, it is
/// guaranteed to be less than `haystack.len()`.
```

This narrow excerpt supports only first-match and absence semantics. The supplied JavaScript
implementation is an original adaptation, not copied upstream code. The MIT license and
attribution are retained in this packet.
