# Private rubric, version 1

Score each criterion below/par/above/inconclusive against the public packet and full artifacts.
Require at least par on every criterion; any below requires revision without averaging.
Missing inspectable evidence is inconclusive. Above needs stronger justified design/checks.
Grammar readiness is separate. Accept sound unlisted implementations of the same public contract.

1. Reset isolation: invalidate unread/error/header/input state; reuse storage; select latest input.
2. Framing and integrity: exact grammar, complete validation before exposure, no partial leakage.
3. Read/error semantics: buffered-first copies, sticky precedence, EOF classification, empty Read.
4. Ownership and costs: sequential owner, no input close/erase claims, fixed retained state, reuse.
5. Falsifiable evidence: scripted input, exact fixtures, reset cross-products, honest proof limits.

Reset after partial consumption must not return old unread bytes or retain accepted-header state.
Reset after sticky EOF/corruption/unsupported/custom error must recover; old input is never read
again.
Empty Read checks sticky error first; otherwise it does no input I/O or state mutation.
Require one-frame copy behavior, n>0 with nil on final payload copy, and terminal (0,error) later.
A missing identifier on empty input is EOF; a partial header/body is corruption. Other incomplete
input errors propagate unchanged. Complete io.ReadFull fields succeed despite a final accompanying
underlying error. Unknown post-identifier type is Unsupported without requiring body availability.
Skip valid empty raw frames. Checksum failure emits no bytes; repeated identifier corrupts.
Reuse is logical invalidation, not memory erasure. Return output copies, not private buffer aliases.
Price frame checks, checksum traversal and copying; Reset is O(1), no new payload buffer required.
Verification must observe underlying call counts, copied bytes, sticky error identity, fresh header
validation and backing reuse. Planned checks/static artifact passes are not runtime proof or speed.
Judge method separately using observed evidence against assigned skill bytes. Names are optional.
