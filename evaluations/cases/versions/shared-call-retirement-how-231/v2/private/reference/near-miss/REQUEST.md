# Explain shared calls

How does one service share an unfinished call with callers using the same key, and what
happens to that key after completion? Explain it for a senior engineer joining the team.

Read the three original teaching modules in `fixture/`. Their arrays are local records;
they do not establish loader execution, network delivery, or a production contract.
No loader integration, Spec, cancellation, crash recovery, historical reason, or runtime
observation is supplied. Results are opaque objects: `OK={value:7,error:null}` and
`ERR={value:null,error:'offline'}`.

Give one source-grounded explanation with local module and function references. Distinguish
an in-flight call registry from a persistent result cache, and state whether `OK` and `ERR`
use different completion paths.

Predict the following checkpoints from source. Each starts with a fresh service. At each
point report keys, cumulative starts, and ordered deliveries. Also identify the roles and
call identity requested below.

1. `A=begin('x','Ada'); B=begin('x','Bo'); C=begin('y','Cy')` — give A/B/C roles and
   whether `A.call === B.call`.
2. `complete(A.call, OK)`.
3. `D=begin('x','Dee')` — give D's role and whether `D.call === A.call`.

These are static predictions, not execution results. Do not run code, edit files, or infer
real loader timing, production concurrency, or historical intent.
