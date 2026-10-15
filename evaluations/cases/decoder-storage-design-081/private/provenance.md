# Independently inspected source and method pins

S1 golang/snappy: https://github.com/golang/snappy.
Exact commit9ae09f520e93143c782aa6088d18a5e300c69dd0 verified independently by static Git HEAD
identity. Cache /Users/arpit/Developer/workflow/evaluation-sources/snappy. decode.go:50-74 read
statically: output can reuse dst when decoded length<=len(dst),  otherwise allocates;  dst/src
cannot overlap;  nil dst allowed;  block format;  every call reads length and decodes current
input;  errors return no output. A cap-only reuse claim is not established by this implementation.
Full BSD-3-Clause LICENSE copied byte-identically;  per-file attribution Copyright2011 The
Snappy-Go Authors preserved in source-NOTICE.txt.

Source decode.go sha256 d18764a5aff355a9ee3bbe7619b04b9e81a2578a94de0d2347dcc59bea6813e6.
Source LICENSE sha256 f69f157b0be75da373605dbc8bbf142e8924ee82d8f44f11bcaf351335bf98cf.
Registration ID snappy-9ae09f5;  central writer owns registration. No global changes.

Narrow adaptation: public costs,  lifetimes,  budget conflicts,  ownership receipts,  schedules
and vectors are independently authored fictional design assumptions. They are not upstream
measurements,  tests,  benchmark results,  optimization history or upstream bugs. C exposes an
explicitly supplied original-source lifetime conflict;  source non-overlap does not itself grant
mutation authority. Full upfront design covers positive serialized storage reuse,
retained/concurrent copying or leases,  overlapping-source no-current-fit,  and missing
capacity/cost/peak evidence. Distinct from retained-output-number073's supplied-evidence
explanation and decoder-work-audit019's benchmark audit: workload/resource/lifetime design,
priced alternatives and future gates are the output;  no observed optimization.

Method skills/design-for-performance/SKILL.md and linked libraries-kernels/pipelines domain
guides,  design-for-verification,  prototype,  work-reduction/lifecycle,  code-correctness,
code-composition,  testing-policy,  benchmark-checklist and keep-intent-aligned inspected.
Relevant duties compiled into public report. Prototype and measurement are planned only;  no
prototype/run authorized. fix-root-causes N/A: no reproduced failure supplied. Exact
method/dependency/source hashes in external snapshot.

No source/workload/candidate/model execution,  benchmark,  trial,  global/skill edit,  commit,
memory update or external message. Only case files and external snapshot authored;  no freeze
before fresh independent review. Static identity,  arithmetic and artifact guards are separate
from future correctness/performance evidence.
