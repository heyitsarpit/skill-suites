# Authoring handoff — queue-rejection-held-slot-048 v3

Version 3 narrows private scoring to the public two-job request: held rejected A, waiting held B,
and the early-release and missing-rejection-release regressions. The rubric, calibration, vectors,
and private examples no longer require job C or failure-path fixture cleanup.

The public request, package manifest, and production source are byte-identical to v2. V1 and v2
were left unchanged. Case and rubric versions are 3; fixture version remains 1.

Authorized audit calibration: B passes. A's only deduction is reproduction because its dependency
install command resolves yocto-queue from the wrong directory. The scoring text treats additional
jobs, count probes, timeouts, B-value checks, and failure-path cleanup as optional.

The packet snapshot and authoring-ready record are adjacent. Packet identity and Markdown-width
guards are recorded in the authoring-ready metadata. No candidate outputs were read, and no trial,
evaluation, source, or test was run. Independent review remains pending; no v3 freeze was created.
