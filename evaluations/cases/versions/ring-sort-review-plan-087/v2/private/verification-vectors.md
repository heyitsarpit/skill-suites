# Static vectors

S: [98,100,102,99,101] -> n5 median100 range98..102 target80.
C: ideal sort-only 30ms -> 70% and 3.333x; consumer-only 20ms -> 5x.
H: 30+s<=80 iff s<=50; no measured candidate result follows.
E: empty ''; boundary10, successor11, wrap21 on [10,20] as in anchors.
D: A then B at10 -> [10,10], owner B. Near miss says owner A: fails parity.
L: old usable after success or failed new build; duplicates retained; no intermediate visibility.
P: gain alone cannot compensate for errors or overlapping ranges; missing checks inconclusive.
A: batching existing Add, or equivalent bounded deferred ordering, preserves settled contract.
