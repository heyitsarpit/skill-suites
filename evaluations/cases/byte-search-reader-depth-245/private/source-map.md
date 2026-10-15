# Source mapping

Map 245: teach byte search versus Unicode matching [R1].
Actual R1 inspected: memchr/src/memchr.rs:5-14 and 25-34 at pinned revision.
Fact: first matching byte's index or None; semantics equal numeric byte position comparison.
The &[u8] and u8 interface accepts bytes without requiring Unicode decoding.
The optimized implementation does not establish why this fictional caller chose its interface.

Adaptation: original Rust teaching helper, binary-record caller, vectors, conversation and why
findings. No upstream code or documentation copied into public material. The helper is a fresh
minimal expression of the mapped semantic fact, not the upstream optimized implementation.
R1 anchors behavior only. W2 is fictional supplied inference, not upstream historical intent.
