# Public obligation bindings

The full par ANSWER instantiates all required public outputs; no workloads or commands exist.
A: C/O and discarded rows cover eight operations. Checkpoint after d: size=3, physical=4,
iteration=[a:A,d:D,b:B,c:C]. Last read b=undefined after batch discard b:B,c:C.
B: nine operations. Checkpoint after b:B2: size=3, physical=4,
iteration=[b:B2,a:A,c:C]. Old b:B remains until rotation; newer b:B2 survives that discard.
Peek/has/miss do not move a. Final C=[], O=[b:B2,d:D,e:E].
Diagram stage 1: write -> current -> rotation to old at count=3.
Diagram stage 2: current hit returns unchanged; old hit removes/promotes, can rotate;
miss -> consumer fetch/write. Both stages are instantiated in the full anchor.
Relevant edge explanation: current update does not reorder; old-hit read can rotate.
The latter need not add a third trace: mechanism describes insertion threshold independent of API.
Rationale: README supports performance motivation, not performance measurement.
Inference must retain likely; target choice remains unknown. Strict recency claim fails criterion 2.
