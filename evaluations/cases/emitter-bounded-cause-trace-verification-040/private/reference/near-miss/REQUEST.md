# Design delivery verification before implementation
Use the supplied current contract to produce a verification design memo for the notification
consumer. Delivery must remain explainable when callbacks change listeners and emit recursively.
Define observable targets, representative observations, success/regression/failure/inconclusive
gates, and the bounded diagnostic work needed before substantial implementation.
Give exact predicted callback orders for every supplied scenario. Predictions are not observations.
Show how evidence would distinguish a stale type snapshot, an early wildcard snapshot, a deferred
nested emission and a duplicated callback. A final listener count alone cannot certify delivery.
Inventory available capabilities and missing instruments. Scope a concrete trace-building task,
its acceptance check, owner boundary and cleanup. Do not implement the emitter or trace utility.
Specify revision/conditions binding, replay limits and invalidation. Keep any remaining ambiguity
visible. No speed claim, Spec artifact, executable command or numerical human-quality score is
required. Do not claim that the proposed observer has already been built or executed.
