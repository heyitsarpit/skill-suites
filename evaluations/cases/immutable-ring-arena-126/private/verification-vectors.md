# Binding vector mapping and expected fictional results

V1 -> Q1: all invalid inputs TypeError, zero calls before validation, thrown error identity,
escaped undefined. V2 -> Q1: calls 0:a,1:a,0:b,1:b,0:a,1:a; snapshot
[{coordinate:10,node:a},{coordinate:20,node:b},{coordinate:30,node:a}].
V3 -> Q1: hit=b, between=a, wrap=b. Exact hit 20 belongs to b, not successor a at 30.
V4 -> Q2: distinct snapshot arrays/rows; ring/array/rows frozen; mutation TypeError; original
array replacement by c leaves placement unchanged, wrap=b; API exactly get,snapshot.
V5 -> Q1: empty get('')=null, [] snapshot, null key TypeError, zero hash calls.
V6 -> Q1/Q2: get('')=a; bad TypeError; exact query error; non-string TypeError without hash;
calls [0:a,'',bad,throw], unchanged [{coordinate:4294967295,node:a}].
V7 -> Q1/Q2: hit=b three times; independent c query=c, original wrap=b; original calls
[0:a,1:a,0:b,1:b,hit,hit,hit,wrap], snapshot lengths 3/2.
Static work review -> Q2: A Map and B table build fully then sort once; get sorts zero times.

Verifier is fail-fast: near-miss emits PASS V1, PASS V2, FAIL V3 with Expected values to be
strictly equal: actual a versus expected b; V4–V7 are unexecuted. Fictional near-miss receipts
claim PASS and are intentionally invalidated by static analysis, never authoring execution.
All fixture commands and complete expected output rows appear in reference COMMANDS.md.
