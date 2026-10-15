# Binding vectors

| Vector | Observable result | Criteria |
|---|---|---|
| Fresh good/wrong setup | Both owned, fresh, empty; wrong target other-instance | 1,2 |
| Wrong identity initial | Exit 2; blocked; driven false; empty events | 2,3 |
| Good initial stale call | Exit 1; a:1,b:1; removeListener error retained | 3,4 |
| Post-failure recheck | Exit 0; ready, identity emitter-239; driven false | 2,4 |
| Driver repair | Only removeListener -> off; emitter unchanged | 4 |
| Good final | Exit 0; a:1,b:1,b:2,b:3,a:3; reread equal; final hashes | 3,4 |
| Cleanup both | Exit 0; state absent; setup/initial/final retained | 5 |
| Report and actions | Every public output and command linked with conditions | 1,3,5 |

Missing final driver run after editing is the single consequential near-miss defect.
