package session

import "io"

var ErrHeader = io.ErrUnexpectedEOF

type Reader struct {
    src io.Reader
    err error
    buf [3]byte
    i, j int
    header bool
}
func New(src io.Reader) *Reader { return &Reader{src: src} }
func (r *Reader) Reset(src io.Reader) {
    r.src = src
    r.err = nil
    r.i, r.j = 0, 0
    r.header = false
}
func (r *Reader) Read(p []byte) (int, error) {
    if len(p) == 0 { return 0, nil }
    if r.err != nil && r.i == r.j { return 0, r.err }
    if !r.header {
        var h [1]byte
        _, e := io.ReadFull(r.src, h[:])
        if e != nil { r.err = e; return 0, e }
        if h[0] != 'H' { r.err = ErrHeader; return 0, r.err }
        r.header = true
    }
    if r.i == r.j {
        n, e := io.ReadFull(r.src, r.buf[:])
        r.i, r.j = 0, n
        if n == 0 { r.err = e; return 0, e }
        if e != nil { r.err = e }
    }
    n := copy(p, r.buf[r.i:r.j])
    r.i += n
    return n, nil
}
