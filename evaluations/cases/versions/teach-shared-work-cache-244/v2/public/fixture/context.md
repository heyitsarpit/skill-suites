# Asset preview shared loads

The service records and `share.logic` are original fictional teaching inputs, not executed
captures. The schedule fixes synchronization order; the upstream excerpt below is actual source.

## Conversation

Developer: "A preview load runs again after the first request. Is the cache broken?"
Maintainer: "We have a shared-load table, no durable cache. The current code and approved Spec
 disagree at completion. Explain that disagreement; do not select a redesign."
Developer: "I need the consumer journey now, including the completion window."

## Current code: `share.logic`

This bounded pseudocode is the entire relevant normal-return path. It is not upstream code.

```text
load(key, work):
  lock table
  if table contains key:
    record = table[key]
    unlock table
    wait until record.ready
    return record.value, record.error
  record = {ready: false}
  table[key] = record
  unlock table
  record.value, record.error = work()
  record.ready = true; wake waiters
  lock table
  delete table[key]
  unlock table
  return record.value, record.error
```

## Debugger schedule

Start with an empty table. All callers use key `asset:7`.
A's work is held, then returns `("preview-v1", nil)`.
B's work would return `("preview-v2", nil)` if invoked.
C's work would return `("preview-v3", nil)` if invoked.
D's work returns `(nil, "origin offline")` if invoked.
E's work would return `("preview-v5", nil)` if invoked.

1. Stop S1: A entered and installed R1; A's work is held.
2. Stop S2: B entered while A is held; B reached its wait.
3. Stop S3: A stored its result and woke B; pause A before the deletion lock.
   Let B return, then let C enter and return before resuming A.
4. Stop S4: resume A through deletion and return; table is now empty.
5. Stop S5: D enters after S4 and runs through completion and deletion.
   A new E enters after D returns; explain whether E's work runs, but stop before E completes.

## Approved Spec: PreviewSharing S8

Status: approved intended contract; still unresolved against current code.
For an overlapping load, use one owner's value and error for all callers.
Retire the keyed record before waking waiters. A caller admitted after publication must begin a
new load, even if an earlier caller has not returned. Retain neither successes nor failures as a
persistent cache. No superseding decision is supplied.

## Supplied source and history notes

The service API note says: "Sharing concurrent requests avoids duplicate origin work for one key."
The supplied introducing-change summary says only: "add shared loads". The supplied Plan index has
no completion-order decision; the supplied local note index has no matching entry. These are the
history fragments available in this packet; no decision text about wake/delete order is included.

## Pinned upstream excerpt

This exact excerpt is from `groupcache/singleflight/singleflight.go`, revision
`2c02b8208cf8c02a3e358cb1d9b60950647543fc`, under Apache-2.0. It is a source cross-section for
comparison, not the fictional service code.

```go
// call is an in-flight or completed Do call
type call struct {
	wg  sync.WaitGroup
	val interface{}
	err error
}

// Group represents a class of work and forms a namespace in which
// units of work can be executed with duplicate suppression.
type Group struct {
	mu sync.Mutex       // protects m
	m  map[string]*call // lazily initialized
}

// Do executes and returns the results of the given function, making
// sure that only one execution is in-flight for a given key at a
// time. If a duplicate comes in, the duplicate caller waits for the
// original to complete and receives the same results.
func (g *Group) Do(key string, fn func() (interface{}, error)) (interface{}, error) {
	g.mu.Lock()
	if g.m == nil {
		g.m = make(map[string]*call)
	}
	if c, ok := g.m[key]; ok {
		g.mu.Unlock()
		c.wg.Wait()
		return c.val, c.err
	}
	c := new(call)
	c.wg.Add(1)
	g.m[key] = c
	g.mu.Unlock()

	c.val, c.err = fn()
	c.wg.Done()

	g.mu.Lock()
	delete(g.m, key)
	g.mu.Unlock()

	return c.val, c.err
}
```
