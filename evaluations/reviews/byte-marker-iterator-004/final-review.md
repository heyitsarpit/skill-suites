# Independent static review

PASS: case aggregate `c82acb868eb9d80105b9656c0f073da1b2ba1298edfa6cd03da7229182c8c647`.
Snapshot file SHA-256: `b61eaf36819fd5fc2b8031aac245173f627b8f7a8a590b65039d621297b21af3`.
No required repairs. Promotion and final freeze remain separate gates.

Read the public packet, source/provenance/license, private rubric and vectors, and both complete
anchors. Pinned memchr iterator/source tests were inspected statically. MIT notice matches upstream.
Permanent exhaustion and conservative work bounds are disclosed adaptations. First-match tests
are not claimed as full iteration proof. Public input contains no source or private grading leakage.

The framing is forward substring matching at byte offsets, including invalid UTF-8; no reverse or
DoubleEndedIterator contract is imported. All private costs and verification obligations are public.
Constant-space linear search is optional; no hidden linear bound or preferred algorithm is graded.

| Criterion | Par | Near miss |
|---|---|---|
| Byte fidelity | par | below |
| Progress and exhaustion | par | par |
| Borrowing and closure | par | par |
| Resource reasoning | par | par |
| Falsifiable evidence | par | par |

The complete par design handles all ten public sequences and twelve planned vector categories.
It encodes both slice lifetimes, exclusive next and private state. Guarded subtraction/addition
and exhausting at N without N+1 handle symbolic index limits. Eligible candidate starts advance
monotonically; naive comparisons satisfy the stated conservative bound. Construction, extra space,
laziness and repeated None meet public requirements. Planned borrow/allocation checks remain open.
Every criterion independently requires par; quality cannot compensate for a below rating.

Exactly one instruction differs: s+1 replaces s+M after a nonempty match. Five repeated bytes with
a two-byte marker yield overlapping offsets [0,1,2,3], violating [0,2]. The unchanged correct prose
cannot repair this mechanism. Other criteria retain their substantive design evidence.

Packet inventory/file hashes/aggregate, snapshot identity, selected method pins and reference input
equality verified. Exact materializations pass check and format --check for both anchors (four
exits 0), with resolving indexes. No search execution, source tests, implementation, model trial
or benchmark ran. These receipts establish structure and static design judgment only.
