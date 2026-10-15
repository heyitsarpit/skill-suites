# Independent review: PASS

Reviewed UTC: 2026-10-15T09:32:48Z.
Case SHA-256: 511ab63340813b1c092b34f09d4051da6132fa4551c270d4ae15763d689c89e6.
Snapshot SHA-256: 8f0a219884ebd34f6405b310ae37c5645665f9631c91125c19efd7d895bc930f.
Reviewer: /root/lane_optimization/review_successors.
Runtime context: GPT-6; exact runtime alias and reasoning effort are not exposed in this
subagent's turn context.

The v2 packet passes the read-only check-packet guard: exact inventory, paths, byte lengths,
file hashes, aggregate and public/anchor REQUEST identity. All packet Markdown lines are at
most 100 characters. Public, par REQUEST and near-miss REQUEST have the same SHA-256:
e9b744a029ab96f836c280b01cdee9bd3087c608e4d89f8d29274a818f160e89.

Public input and rubric are aligned. The request asks for three priced candidates, one bounded
proposal, cost/memory/complexity limits, literal proposed commands, parity checks and a
noncompensating result. It supplies the immutable-generation and ordered-collision contract but
does not prescribe a chosen optimization or production diagnosis
(public/request.md:9-27, 42-74; private/rubric.md:6-18).

The par and near-miss answers differ only at the collision owner control. The pinned
consistenthash implementation appends each replica, overwrites hashMap entries in registration
order, sorts after Add's complete key loop, returns the first position at or above the query,
wraps, and returns empty for no positions (consistenthash.go:53-80). Therefore A-then-B at the
same position retains [10,10] and resolves to B; the near-miss's A is a single public-contract
violation (par/ANSWER.md:86-88; near-miss/ANSWER.md:86-88; verification-vectors.md:7-9).

The arithmetic is consistent: baseline median 100 ms and target 80 ms; removing only the
fictional 70 ms repeated-sort bucket leaves a 30 ms plus s model and requires s <= 50 ms.
The 20 ms consumer floor gives a 5x ceiling; the 30 ms sort-only floor gives 3.333x. The
one-node evidence and missing production-fork evidence are treated as limits, not gains
(public/request.md:31-40; par/ANSWER.md:12-18, 49-66; verification-vectors.md:3-5).

The lock includes this case under groupcache-2c02b82, Apache-2.0, revision
2c02b8208cf8c02a3e358cb1d9b60950647543fc. The local checkout is at that revision. The
cited consistenthash.go SHA-256 is f63b94797aaccdcda10464ab4d839e44cbaa766b8056ca6457dbe6a55c400137.
The packet's full license matches the locked checkout's LICENSE byte-for-byte; its NOTICE
matches the cited file's 2013 Google copyright header
(sources.lock.json; private/provenance.md:3-8; private/source-NOTICE.txt:1-14).

Successor comparison is surgical. Against the original case, v2 changes case metadata,
calibration, the public request and its two matching anchor REQUEST copies, and the rubric.
The provenance, both answers, source license, source notice and verification vectors remain
byte-identical. The original snapshot still passes the packet guard at SHA-256
cacc0078e0bb7af2cbe93c30044c7f79618ef50dc7b204b57a9ef640f123b463.

Findings: none.

Limits: static review only. The packet guard and static hashes ran; no source/test execution,
candidate or model trial, workload, benchmark, implementation, runtime claim or freeze occurred.
The packet and prior snapshots were not edited. Independent review files are the only additions.
