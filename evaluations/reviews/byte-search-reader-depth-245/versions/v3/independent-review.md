# PASS: byte-search-reader-depth-245 v3

Independent full static review by `/root/core_independent_review`; freeze is separate.

Case SHA-256: `3083c68fedb124d3b705dddcc00867b1f5ef0e864bcf0004a74d15dbefa585e5`.
Snapshot SHA-256: `ecbd26c49b78f4888c8a425a86a8951afb203b119ebaae1ff13076de94f67301`.

The exact packet guard passes all 19 files. V3 differs from v2 only in the case-version field; the
complete snapshot now includes the two public files omitted from the old v2 manifest. The pinned
memchr checkout, exact API excerpt, and MIT license copies match. The examples are self-contained:
the results are Some(2), Some(0), and None, and the answer correctly distinguishes a byte inside
UTF-8 encoding from a Unicode-character search. The par treats binary-record use as a supplied
fact and marker-search utility as an inference, not historical intent. The near miss changes only
that confidence claim; rubric and scope are fair and concise.

No product execution, source tests, candidate work, or benchmark was performed during review.
