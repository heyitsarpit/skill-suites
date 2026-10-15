# Pinned semantic source excerpt

The helper in the request is an original minimal teaching adaptation. This signature and body are
verbatim from BurntSushi/memchr, src/memchr.rs lines 26–34, revision
bd6068c30e9074a90c285e47912fa0b047d07597. The upstream implementation is optimized; the helper
does not copy it.

~~~rust
#[inline]
pub fn memchr(needle: u8, haystack: &[u8]) -> Option<usize> {
    // SAFETY: memchr_raw, when a match is found, always returns a valid
    // pointer between start and end.
    unsafe {
        generic::search_slice_with_raw(haystack, |start, end| {
            memchr_raw(needle, start, end)
        })
    }
}
~~~

This excerpt establishes API shape, not why the fictional caller chose this interface.
No performance claim about the teaching helper is supported.
