# Manual full-method calibration

The par and near-miss are complete fictional Task-file outputs with identical public inputs.
They are static calibration anchors, not candidate activity.

Par reuses T1, preserves T0/T99, links each Task to its Plan obligations, and separates the
legacy caller from the queue option while making batch adoption wait for that option. Its T1
coverage checks shared rejection, waiting-job non-invocation, default drop behavior, and the
active job's reservation and original result.

Near-miss differs only on O1's active-work proof: T1 still states that active work keeps its result,
but its planned queue tests do not verify that result or reservation. This is a consequential
coverage gap because clearQueue must leave active work running until its promise settles.

A useful holdout is a T2 dependency on T1: it would delay existing-API caller work without a
technical prerequisite. Static anchor comparison does not establish model performance or product
execution; author-side artifact CLI observations are recorded separately.
