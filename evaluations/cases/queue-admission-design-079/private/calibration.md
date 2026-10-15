# Complete manual calibration and public-output bindings

Both ANSWER anchors are complete reports; REQUEST copies equal public request byte-for-byte.
Manual author calibration is not model performance or executed behavior. C1/C2/C3/C5 reach par
in both anchors. Par C4 reaches par; near-miss C4 fails only its release trigger: function return
of a pending promise instead of actual settlement. All other text, including the future correct
oracle, remains identical. Contradicting its correct held probe makes the wrong trigger observable;
the future probe has not run and cannot repair the design. Both reports preserve exact arithmetic.

Public report/calculate/compare/statistic/decision map, exact sections in BOTH anchors:
- Workload/budget report -> section1:100x40=4,000; C8/B32;1MiB;0.3ms;10/48ms. Admission view
  immediate counts, execution view FIFO/unresolved, dashboard success/failure/accepted filter.
- Cost/statistic calculations -> section2:496 vs32 moves;249.6us vs203.2us;24.96ms vs20.32ms;
  horizon49,600 array moves vs3,200 ring writes; saving4.64ms;
  3,942,656 vs796,928 bytes;251,648 slack;index256;5waves;8/40/32ms. No elapsed proof.
- Compare and provisional representation decision -> section3: eager fails memory;lazy array
  valid;lazy ring chosen provisionally;464moves and46.4us/burst removed; preparation merely shifted.
- Correctness/resource report -> section4:reserve-before-invoke,FIFO/original errors;50/40/10
  overload counts. Sole changed sentence makes pending-promise release wrong only in near-miss.
- Public verification reports/filters -> section5:empty;ordinary40;overload50/40/10;
  success+failure40;
  rejected excluded from accepted latency but visible in offers;C2/B1 held A/B,C waiting,D rejected.
- Future statistics/decision/handback -> section5:cold/warm;p50/p95/p99;five alternating runs;
  median/range;0.3ms/1MiB/10/48ms gates;no-winner when missing evidence;caller owns new contracts.

Valid alternatives: lazy bounded array passes if all costs/bounds and settlement lifetime remain.
Another O(1) FIFO representation passes with explicit startup/retained storage and charges, not
invented byte savings. A timer that frees held slots is invalid even if it improves reported tails.
Unlimited admission fails resource bound. Dedup/cache fails distinct required effects. A measured
winner without execution receipts fails evidence. Proposed later measurements remain unrun.
