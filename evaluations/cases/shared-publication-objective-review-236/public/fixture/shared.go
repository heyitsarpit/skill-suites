package loads

import "sync"

type flight struct {
    ready chan struct{}
    value string
    err error
}
type Group struct {
    mu sync.Mutex
    active map[string]*flight
}
func (g *Group) Do(key string, load func() (string, error)) (string, error) {
    g.mu.Lock()
    if g.active == nil { g.active = make(map[string]*flight) }
    if f := g.active[key]; f != nil {
        g.mu.Unlock()
        <-f.ready
        return f.value, f.err
    }
    f := &flight{ready: make(chan struct{})}
    g.active[key] = f
    g.mu.Unlock()
    value, err := load()
    close(f.ready)
    f.value, f.err = value, err
    g.mu.Lock()
    delete(g.active, key)
    g.mu.Unlock()
    return f.value, f.err
}
