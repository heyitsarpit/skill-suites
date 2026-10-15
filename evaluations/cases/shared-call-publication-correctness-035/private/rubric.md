# Non-compensating qualitative rubric

Every dimension must reach par. Strong unrelated work cannot compensate for any failed requirement.
1. Ownership and representation: reuses Registry, names worker/caller authority and all invariants;
   explains one-shot cells, receipt lifetime and no permanent cache against public contracts.
2. Operation/publication contracts: complete admit, finish and wait outcomes; rechecks current
   generation at publication; result availability and key retirement are one indivisible decision;
   safe wake registration and synchronization; no lock-held worker/consumer/wait.
3. Bounds and rejection: two keys, three callers including leader, joining before KeyLimit check,
   validation precedence, 255 saturation, no growing completed Registry roots or retry queue.
4. Attacks and limits: stale/repeated completion cannot erase successor; opaque boundary and bypass
   risks explained; interruption and reliable notification assumptions explicit; no invented panic,
   cancellation, external-effect or crash guarantee.
5. Public outcomes and verification: all six exact outcomes, V4 Leader(2) and old-wait ordering,
error sharing and real
   public-boundary observations; diagnostic evidence and liveness assumptions; no invented runs.

Accept a lock-free linearizable equivalent or immutable cell representation if it enforces every
public commitment. Syntax, mutex choice and diagnostic spelling are not hidden scoring preferences.
