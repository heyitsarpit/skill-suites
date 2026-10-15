# Public checkpoint bindings

All points are source-derived predictions. The fixture API calls are sequential.

1. A is leader for x; B waits on the same call; C is leader for y. Keys [x,y], starts
   [x,y], deliveries [].
2. Completing A publishes OK to Ada, then Bo, before retiring x. Keys [y], starts [x,y],
   deliveries [{Ada, OK}, {Bo, OK}].
3. D is a fresh leader for x; D.call differs from A.call. Keys [y,x], starts [x,y,x],
   deliveries remain [{Ada, OK}, {Bo, OK}].

The result is opaque; OK and ERR use the same code path. No fixture execution is asserted.
