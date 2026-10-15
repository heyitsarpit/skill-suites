# Public-entailed vectors and alternatives

Held: trace [] before microtask, [a] while held, [a,b] after settlement; capacity1 never admits b
while a unresolved. Deferred/FIFO, throw sentinel, rejection async, continuation11/13 are controls.
Timed fixed vector:20000 completed,19800 fulfilled,200 rejected,digest594000000,errors0.
Digest:3*(sum0..19999 - sum(100*k,k=0..199))=594000000.
Sensitivity median87000 vs100000=-13%; max88000<min99000; passes>=10% drop.
Par P1 ranges overlap and+0.5%: inconclusive, restore; P2+20%,119000>101000: valid keep.
Near P1 is wrongly promoted despite inconclusive; P2 compares retained P1 to P1+P2,
+19.402985%,119000>101500. Its full passing checks do not repair the earlier promotion violation.
Target112000, final120000: gap0, surplus8000. Budget13<20, attempts2<=2.
Alternatives: another valid queue representation; reject both; blocked independent worker;
rechecked baseline after conditions change. Return actual evidence, never anchor numbers.
Changed conditions cannot reuse old baseline. Holding a caller promise is not proof of reservation.
