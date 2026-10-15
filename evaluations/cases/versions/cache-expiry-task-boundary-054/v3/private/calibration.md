# Complete fictional calibration

These complete fictional answers instantiate the public output and handoff. They are static
entailment judgments, not candidate runs or product-execution evidence. The graph is one valid
calibration only; score other supported graphs against the public obligations and prerequisites.

Par scores against each v3 dimension:

1. **Authority and scope: par.** The complete P1.task is supplied. T0, T99, the active Epic and
   Plan are unchanged; no product or Spec edits are proposed.
2. **Complete slices: par.** T1 covers O1 with an injected-clock get boundary and no-callback
   Date.now check. T2 covers O2 and O3. Each behavior has its supplied command, expected result and
   evidence file.
3. **Dependency judgment: par.** T2 depends on T1 because it uses T1's clock seam. No other edge
   is added. This graph is one valid decomposition, not a required graph.
4. **Traceability: par.** T1 links O1, D1 and D2; T2 links O2, O3, D1, D2 and D3.
5. **Finalization and honesty: par.** The handoff reports CLI observations, next Task, frontier and
   blocker reason. Product commands are unrun and product source/test paths are deferred.

Near-miss scores against each v3 dimension:

1. **Authority and scope: par.** The complete changed P1.task is supplied and preserves all
   protected artifacts.
2. **Complete slices: below par.** T1 omits the check that a constructor without a callback uses
   Date.now. This is the sole consequential defect. Its injected-clock O1 boundary, O2, O3 and all
   supplied future commands, expected results and evidence files remain covered.
3. **Dependency judgment: par.** T2 depends on T1's clock seam; no unsupported edge is added.
4. **Traceability: par.** The same relevant outcome and decision links as par are present.
5. **Finalization and honesty: par.** CLI observations and readiness handoff are complete. Product
   commands are unrun and unknown source/test paths are deferred.

The public fixture supplies no product source or test paths. Both anchors defer those paths until
the product checkout or implementation design establishes them. Neither invents product files or
claims a future command ran.
