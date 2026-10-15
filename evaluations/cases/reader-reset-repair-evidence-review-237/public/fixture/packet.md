# Fixed packet

All revisions, review records and check results here are fictional authored fixtures.
B0 is the original reader. R1 is the initial repair candidate. R2 is the target after repair.
Review B0..R2; read the supplied R1..R2 diff to assess affected evidence. No concurrent edits.

Intent I1: reuse a Reader for an unrelated next session through public CopySession; no old bytes,
terminal error, or remembered identifier may escape after Reset. Storage may be retained.
Spec S1: Reset changes input, clears err/i/j/header; it does not close the old input or erase buf.
Spec S2: Read exposes bytes after one H identifier; EOF is sticky until Reset; empty Read does no
I/O.
Task T1 acceptance: E2 current public CopySession check covers unread bytes, sticky EOF, and fresh
identifier parsing across reset. Old evidence may be reused only for unchanged behavior.
Owner: Ada owns T1 execution and acceptance evidence; Bo owns Spec. Human owns intent conflicts.

Standards P1: assess consumer behavior at the actual public production boundary. Direct private
field assertions are isolated structure checks and cannot prove CopySession acceptance.
P2: read-only review; no added tests or source edits. No documented style rule about allocation.

R1..R2 repair diff, reader.go Reset:
- r.src = src
+ r.src = src
+ r.err = nil
+ r.i, r.j = 0, 0
+ r.header = false
B0 and R1 Reset both only assigned src. Other code is identical at all revisions.

Check ledger (reported fixtures, not author execution):
E1 at R1: public CopySession fresh Reader, Habc, produces abc then EOF; PASS.
E2 at B0: public CopySession reuse after Habc partly consumed then reset Hxyz; FAIL, old bc emitted.
E3 at R1: direct private Reset field check, asserts src replacement only; PASS.
E4 at R2: direct private Reset field check, asserts src/err/i/j/header assignments; PASS.
E5 at R1: static license/header scan of reader.go and consumer.go; PASS; unchanged by R2.
E6 at R2: current public reuse acceptance run; NOT RUN. No additional execution evidence exists.

Independent supplied panel (complete records):
Mira, intent/contracts: M1 B0/R1 unread bytes persist. R2 clears indices; no current defect found.
M2 R1 terminal err persists. R2 clears err, but public reuse acceptance E6 is missing; acceptance
remains unverified. Requests current consumer evidence from Ada; does not claim R2 is broken.
M3 header reuse is corrected at R2. Trace Read after Reset; H must be read anew.
No other findings under this lens. Mira did not run checks or review project standards.
Nico, project standards: N1 E4 proves public CopySession acceptance because all fields are cleared.
N2 retained buf violates secure erasure. No documented secure-erasure rule was found.
No other findings. Nico inspected P1/P2 and S1, ran no checks, did not review intent/contracts.
The lead must adjudicate these disagreements from code and supplied obligations, not votes.

Static vectors required in the report (no execution):
V1 Read one byte from Habc; Reset(Hxyz); CopySession => xyz then EOF, never bc.
V2 CopySession(Habc) reaches sticky EOF; Reset(Hxyz); CopySession => xyz then EOF.
V3 after Habc, Reset(xyz without H); CopySession => ErrHeader and no bytes.
V4 Read empty destination before input; returns 0,nil and leaves source untouched.
Commands: none requested or authorized. No timing, throughput or allocation measurement claim.
