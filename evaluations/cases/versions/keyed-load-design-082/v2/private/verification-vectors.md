# Static and future vectors

No runtime checks performed. Both anchors specify expected observable Load behavior.

- Six held equivalent callers: one start; all receive complete V or E; partial output is forbidden.

- Tenant, version, mode, and ambiguous delimiter tuples: distinct exact keys and outputs.

- Error then post-removal retry: the error returns no value; one later call starts a new load.

- Before deletion, a caller may join the completed outcome; afterward, it starts a new flight.

- Retained V1 stays unchanged while V2 loads and until its borrower releases V1.

- Four leaders and 32 admitted requests: reject overflow without another leader start; joins count.

- Dependency timeout: retain the leader reservation until ordinary return, then settle and release.

Schedule-derived counts are not branch prescriptions: direct A loads 24 times; a single shared A
path loads four times. Existing B1 sharing also has four starts; a nested layer leaves those
underlying starts unchanged. Direct B2/B3 and per-request flight coordination each start 24 loads
because calls do not overlap. For C, record exact-key intervals, existing suppression, and
downstream starts before classifying the flight count.

Static arithmetic anchors: A sharing 1,100/1,120/348; B1 retained path 1,100/1,100/348; B1 nested
option 1,160/1,180/352; B2 registry option 5,160/5,180/82; B3 registry option 384/404/82; C shared
projection 203K+288/308 work and 65K+88 KiB conservative peak; break-even integer 2. These are
calculations, not mandatory choices. The sole near-miss defect is waking before value/error
publication.
