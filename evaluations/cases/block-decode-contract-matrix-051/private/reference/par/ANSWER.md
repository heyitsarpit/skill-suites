Save as `decode_test.go` at the public root.

```go
package blockconsumer_test

import (
    "bytes"
    "testing"

    "github.com/golang/snappy"
)

func TestConsumerBlocks(t *testing.T) {
    rows := []struct {
        name string
        src, want []byte
        corrupt bool
    }{
        {"empty", []byte{0}, []byte{}, false},
        {"literal", []byte{3, 8, 97, 98, 99}, []byte{97, 98, 99}, false},
        {"repeat", []byte{5, 0, 97, 14, 1, 0}, []byte{97, 97, 97, 97, 97}, false},
        {"header", []byte{128}, nil, true},
        {"truncated", []byte{3, 8, 97, 98}, nil, true},
        {"overlong", []byte{2, 8, 97, 98, 99}, nil, true},
        {"zero-offset", []byte{1, 2, 0, 0}, nil, true},
    }
    for _, row := range rows {
        t.Run(row.name, func(t *testing.T) {
            for _, mode := range []string{"nil", "long", "short", "capacity"} {
                t.Run(mode, func(t *testing.T) {
                    var dst []byte
                    switch mode {
                    case "long": dst = make([]byte, 8)
                    case "short": dst = make([]byte, 1)
                    case "capacity": dst = make([]byte, 0, 8)
                    }
                    src := append([]byte(nil), row.src...)
                    before := append([]byte(nil), src...)
                    got, err := snappy.Decode(dst, src)
                    if !bytes.Equal(src, before) { t.Fatal("source mutated") }
                    if row.corrupt {
                        if err != snappy.ErrCorrupt || got != nil {
                            t.Fatalf("got %x, %v; want nil, ErrCorrupt", got, err)
                        }
                        return
                    }
                    if err != nil { t.Fatal(err) }
                    if !bytes.Equal(got, row.want) { t.Fatalf("got %x; want %x", got, row.want) }
                    if len(got) == 0 { return }
                    if len(dst) >= len(row.want) {
                        if &got[0] != &dst[0] { t.Fatal("sufficient length did not reuse") }
                    } else if cap(dst) > 0 {
                        storage := dst[:cap(dst)]
                        if &got[0] == &storage[0] { t.Fatal("insufficient length reused") }
                    }
                })
            }
        })
    }
}
```

Run `go test -tags=noasm -count=1 -run '^TestConsumerBlocks$' .` at that root.
The local replacement resolves the actual pinned Snappy module without downloading it.
The noasm tag selects its real portable production decoder; this does not cover assembly paths.
The external archive fetcher is substituted by literal blocks. This is consumer/module integration
through real Decode, header parsing, allocation and portable payload decoding. It does not prove
archive transport, framing, storage, an external producer adapter, or full E2E integration.

The expected matrix applies each row to nil, long length 8, short length 1 and capacity-only
length 0/capacity 8 destinations: 28 subcases. Success bytes are empty, 616263 and 6161616161.
The four rejection rows return nil and ErrCorrupt in all four modes. Source bytes never change.
Nonempty output reuses long storage. Short length 1 does not fit either nonempty success row;
capacity-only also allocates separate storage. Empty output has length zero; nilness unspecified.
No source/destination overlap is constructed; no error-path destination preservation is asserted.

Worked oracle: 00 declares zero bytes with no payload. 03 declares three, tag 08 is literal
length (8>>2)+1=3, followed by 61 62 63. 05 declares five: 00 is a one-byte literal 61;
0e is copy-two-byte-offset, length (14>>2)+1=4, offset 01 00=1. Expanding forward
produces four more 61 bytes. This is legal internal repetition; it is distinct from prohibited
input/output slice overlap. Header 80 is unfinished varint. The truncated literal lacks its third
byte. The overlong literal emits three against declared two. Copy 02 00 00 has zero offset,
which is invalid. These expectations are hand derived from the pinned block contract.

Credible regression: replacing forward repeat expansion with one overlap-safe bulk copy can leave
stale destination bytes. A length-only literal check misses it. The repeat row demands exact five
61 bytes in every destination mode, including reuse; never regenerate this golden from Decode.

Actual evidence: no Go test executed. Runnable artifacts and the following full calibration are
static fictional examples. Future execution must capture actual tool output, exit status, revision
and command; a writable receipt alone does not establish execution.

Fictional pre-fix calibration: the one-copy regression yields 6161000000 on the repeat row with
zero-initialized storage, expected 6161616161. TestConsumerBlocks fails repeat/nil, repeat/long,
repeat/short and repeat/capacity; the remaining 24 subcases pass. Failure is byte content,
not length or expected error. Fictional post-repair calibration: restoring forward repeated
expansion yields exact five 61 bytes; all 28 subcases pass. This describes a hypothetical mutation
and repair, not a performed production change or observed pre/post run.

The deliverable adds integration coverage only. No fuzz is requested; no speed claim is made.
A new consequential contract conflict must go back to the caller with exact input and evidence
before changing expectations. Unrun checks remain unrun, not passing evidence.
