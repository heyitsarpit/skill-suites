# Manual fictional calibration

Complete par and near-miss answers are authored calibration artifacts, not model responses.
Par: all five required qualitative dimensions reach par by static reading against public clauses.
Near miss: dimensions 1, 2, 3 and 5 retain par content; dimension 4 is below par because the
single changed transition retains old lease authority across an admitted failed decode. V3
returns ErrCorrupt without a prefix write, yet the near miss still accepts read(L1), violating
required invalidation. A separate zero-offset Copy1 target exposes possible stale reads after
a partial write. Aggregate cannot compensate for dimension 4.
The consequential behavior difference is one transition: invalidate before every admitted
attempt versus retain the old lease until success.
No runtime or model performance is inferred. These are full fictional method-output calibrations.
