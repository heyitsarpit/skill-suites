# Reduce rebuild work without changing decoded output

Prepare a compact decision memo for the fictional block-index builder below.
This is a static design task. Do not implement, execute, test, benchmark, or change
the API or data format. Keep the memo under 500 words.

All IDs, bytes, transitions, counters, and budgets below are synthetic design inputs.
They are not Snappy encodings, execution traces, measurements, or performance claims.
Original task prose and synthetic fixtures are CC0-1.0.
The embedded Snappy excerpt is BSD-3-Clause; its exact license is in
public/source-LICENSE.txt and private/source-LICENSE.txt.

## Pinned source excerpt

Source: golang/snappy, commit
9ae09f520e93143c782aa6088d18a5e300c69dd0, decode.go lines 50-74.
The copyright header is retained from lines 1-3. The full BSD-3-Clause license and
source notice accompany this packet.

```
// Copyright 2011 The Snappy-Go Authors. All rights reserved.
// Use of this source code is governed by a BSD-style
// license that can be found in the LICENSE file.

// Decode returns the decoded form of src. The returned slice may be a sub-
// slice of dst if dst was large enough to hold the entire decoded block.
// Otherwise, a newly allocated slice will be returned.
//
// The dst and src must not overlap. It is valid to pass a nil dst.
//
// Decode handles the Snappy block format, not the Snappy stream format.
func Decode(dst, src []byte) ([]byte, error) {
	dLen, s, err := decodedLen(src)
	if err != nil {
		return nil, err
	}
	if dLen <= len(dst) {
		dst = dst[:dLen]
	} else {
		dst = make([]byte, dLen)
	}
	switch decode(dst, src[s:]) {
	case 0:
		return dst, nil
	case decodeErrCodeUnsupportedLiteralLength:
		return nil, errUnsupportedLiteralLength
	}
	return nil, ErrCorrupt
}
```

## Synthetic builder contract

The builder decodes blocks, not framed streams. Each input version names one exact,
immutable byte sequence. The decoder revision is fixed across generations.
Reuse a prior decoded result only when its exact input version, decoder revision,
and full dependency provenance are proven unchanged. Equal output lengths alone
do not prove equivalent inputs or results.

Every encoded input occupies a distinct two-byte backing allocation. Encodings are
opaque and are not supplied. The table gives the exact output oracle and length.
Supplied destinations are disjoint from encoded inputs. One worker owns an
eight-byte scratch buffer with len=0 and cap=8. The worker may release it before a
build that does not use it; count its backing while retained. A returned view into
reusable storage is borrowed until that storage is written again.

| Input | Decoded bytes | Length |
|---|---:|---:|
| A1 | AAAA | 4 |
| B1 | BBBB | 4 |
| B2 | WXYZ | 4 |
| C1 | CC | 2 |
| C2 | ZZ | 2 |
| D1 | DD | 2 |
| E1 | E | 1 |
| F1 | F | 1 |
| G1 | GG | 2 |

Generation g17 contains A1, B1, C1, D1, E1, and F1.
The complete ordered g17-to-g18 journal replaces B1 with B2, deletes E1,
adds G1, and keeps A1, C1, D1, and F1 unchanged.
The authoritative g20 manifest contains A1, B2, C2, D1, F1, and G1.
The journal after g18 has a gap. The stored g18 result has no complete per-input
revision ledger.

The fixed dependency graph is Left=A followed by B; Middle=C followed by D;
Right=E followed by F, or F followed by G after E is deleted.
Root references Left, Middle, and Right in that order. Root stores references to
immutable segment owners and does not copy their bytes.

| Generation | Left | Middle | Right |
|---|---|---|---|
| g17 | AAAABBBB | CCDD | EF |
| g18 | AAAAWXYZ | CCDD | FGG |
| g20 | AAAAWXYZ | ZZDD | FGG |

Readers may pin one previous complete generation through publication.
Old segment owners remain immutable until the reader releases them. Encoded inputs
are released after each build and are not retained by published snapshots.
On a decode error, discard the tentative segment and keep the last complete snapshot.
Publish only if the authoritative generation still matches the build generation.
If authority advances first, discard or rebase the candidate.

## Work and memory bounds

The live-backing budget is 42 bytes. Count the six current encoded inputs (12 bytes),
distinct old and new decoded segment backing, and live temporary output or scratch.
Count shared backing once. Exclude root metadata and runtime overhead.
For a g18 build, g17's 14 output bytes may remain pinned. For g20, g18's 15 output
bytes remain pinned. At most one old generation is pinned during a build.
For this static ledger, one worker processes records serially.

Keep decoder calls and returned decoded bytes separate from copied bytes.
Report temporary destination or scratch backing allocations and new segment-owner
allocations separately. Count one allocation per temporary output or scratch backing.
If one backing serves multiple roles, count it only once.

## Memo

Recommend a work-reduction path for g17 to g18 and explain how the g20 evidence
changes what can safely be reused. Compare a full g18 build with your g18 path.
For g20, give the path you recommend from the supplied manifest.
Show decoder calls, returned decoded bytes, copied bytes, allocation counts and sizes,
and peak live backing for each comparison. Use exact arithmetic and the 42-byte budget.

Give the exact segment values and root order for all three generations.
Briefly address scratch lifetime, destination length and capacity, errors, held readers,
source/destination overlap, and the atomic publication gate.
Separate source facts, synthetic inputs, derived counts, and unmeasured claims.
Name costs or evidence still needed before claiming lower total work.
Do not infer latency, throughput, or speedup from these counts.
