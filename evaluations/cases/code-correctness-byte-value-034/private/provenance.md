# Private source provenance

R4: https://github.com/BurntSushi/memchr at bd6068c30e9074a90c285e47912fa0b047d07597.
Inspected src/memmem/mod.rs FindIter::next, lines 273-286: suffix search returns byte offset;
next cursor is absolute position plus max(needle length,1), excluding nonempty overlap.
Source SHA256: d869159f0d0c1915d7acc42a6a4aa3c97c049ddc043e6566afeb78ad290995d1.
MIT license copied intact to source-LICENSE.txt; SHA256
0f96a83840e146e43c0ec96a22ec1f392e0680e6c1226e6f3ba87e0740af850f.
The source's source-level copyright notice is not copied because no upstream code is redistributed.
Public prose/pseudocode and all reference memos are independently authored adaptations.
Immutable materialization, 65535 length cap, u16 storage/u32 count and explicit import rules are
case
requirements, not claims about upstream memchr. No upstream bug or upstream overflow is asserted.
Static source pin and contract inspection only; no execution, model trials, benchmarks or commits.
