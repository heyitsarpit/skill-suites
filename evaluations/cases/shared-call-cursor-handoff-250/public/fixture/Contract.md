# Current call contract — maintainer Nila, 2026-07-09
Overlapping calls with one token join the outstanding owner and receive its published result.
A call after the owner has returned starts fresh work, even if its token was used before.
This contract records today's guarantee, not an account of the original author's motivation.
Saved values belong to a separate optional cache; forgetSaved invalidates that cache.
There is no cancellation or panic recovery guarantee in this snapshot.
