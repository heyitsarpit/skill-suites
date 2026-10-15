# Public-obligation rubric

Every group must independently reach par. Do not average groups.
Score only obligations stated or entailed by public/request.md.
Accept any architecture that satisfies the public contract and its own ledger.

## R1. Source and evidence

The memo reads the supplied Decode excerpt accurately: destination reuse depends on
len, the current source is decoded, overlap is forbidden, errors return no output,
and this API handles blocks rather than framed streams. It distinguishes real source
facts from synthetic inputs and does not claim that static counts establish speed.

## R2. Work ledger

The memo separates calls, returned decoded bytes, copied bytes, temporary destination
or scratch allocations, and new segment-owner allocations. Its g18 full-build and
proposed-path counts follow the chosen architecture. Its g20 ledger follows the stated
authoritative inputs. Arithmetic is exact; equivalent paths receive equal credit.

## R3. Output equivalence

The memo gives all exact segment values and root order for g17, g18, and g20.
It preserves changed input semantics: B2 has B1's length but requires its own result.
It does not publish a partial segment after an error.

## R4. Ownership and memory

The memo counts distinct live backing bytes, includes current inputs and the pinned
previous generation, counts shared backing once, and applies the 42-byte budget.
It explains the relevant len/cap and scratch lifetime facts for its proposal.
An alternative plan passes if its ownership and memory ledger are correct.

## R5. Validity and publication

The memo bases reuse on exact input, decoder revision, and dependency provenance.
It treats the incomplete g18-to-g20 history as insufficient proof by itself.
It preserves a held reader's old owners and publishes atomically only while authority
matches the build generation. It names missing evidence or costs before a total-work
claim.
