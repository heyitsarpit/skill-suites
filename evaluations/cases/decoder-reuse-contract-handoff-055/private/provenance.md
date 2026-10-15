# Provenance and adaptation

Source: https://github.com/golang/snappy
Pinned revision: 9ae09f520e93143c782aa6088d18a5e300c69dd0.
License: BSD-3-Clause. Full copies are at public/repository/LICENSE.txt and
source-LICENSE.txt.

Static source inspection only: decode.go documents that Decode handles block format and not stream
framing, allows nil dst, requires dst and src not to overlap, and returns a subslice of dst when
the destination is large enough; otherwise it allocates. Decode checks decoded length against
len(dst). Source and tests were not run.

All request, Plan, Task, interface and observation prose is independently authored synthetic
material. No product history, actual caller migration, user receipt or successful product check is
claimed. File and network caller boundaries, exact fixture bytes, Plan and workflow graph are
adaptations. The public Plan is the authority for the adaptation. The near miss adds one
unnecessary edge between disjoint caller paths.
