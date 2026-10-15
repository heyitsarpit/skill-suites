// Synthetic interface note. The product implementation is absent from this fixture.
package decoder

// Decode handles one Snappy block, not stream framing.
// dst and src must not overlap; nil dst is valid.
func Decode(dst, src []byte) ([]byte, error)
