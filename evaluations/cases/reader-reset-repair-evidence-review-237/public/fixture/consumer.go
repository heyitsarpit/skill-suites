package session

import "io"

// Production consumer; CopySession drains the supplied public Reader.
func CopySession(r *Reader) (string, error) {
    b, e := io.ReadAll(r)
    return string(b), e
}
