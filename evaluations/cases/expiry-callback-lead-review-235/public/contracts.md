# Fixed intent and acceptance

Plan P2: reduce repeated expiry helper dispatch on the get hot
path without changing observable freshness or retirement behavior. No performance threshold is
promised or measured. Task T8 acceptance is C1 through C3; the owning caller is execute-task/T8.

C1: entries expire when clock() >= deadline; get returns undefined and has returns false. C2:
the first get or has which discovers an expired present entry removes it and invokes retired
exactly once with that key and value before returning. Later accesses do not invoke it again.
C3: a missing key emits nothing; unexpired zero-valued entries remain readable and present.

Scope: finite integer clocks and positive integer lifetimes; synchronous nonthrowing clock and
retired callbacks; no reentrant calls or concurrency. One set per key in each review vector. No
capacity eviction, timer, explicit delete, reset, overwrite, or durability contract exists.
Untouched expired entries may remain allocated until accessed. Plan P2 accepts lazy cleanup to
avoid background scheduling. Caller reservations releases held entries only through retired. The
consumer and these commitments are unchanged in the base and target; only cache get changes.

Review vectors, each from a fresh createReservations with let now = 100 and clock = () => now:
V1: reserve('seat', 7, 10); now = 110; read('seat'); exists('seat'); read('seat').
V2: reserve('seat', 7, 10); now = 110; exists('seat'); read('seat'); exists('seat').
V3: reserve('zero', 0, 10); now = 109; read('zero'); exists('zero').
V4: read('absent'); exists('absent'). For every vector report returned values, held() and
releases() in order after the final call. Work through them statically; no execution is
requested.
