# Private source provenance

G1: https://github.com/golang/groupcache at 2c02b8208cf8c02a3e358cb1d9b60950647543fc.
Statically inspected singleflight/singleflight.go Do: map protected by Group mutex; concurrent
callers
wait on the same call; fn assigns val/err before wg.Done; key later deleted. This source does not
handle panic or promise cancellation. Source SHA256:
52545d8d1acb1288a8225eecc630156ae0e150d79b92178a45c44b11f977e803.
Apache-2.0 LICENSE copied intact; SHA256:
73ba74dfaa520b49a401b5d21459a8523a146f3b7518a833eea5efa85130bf68.
Source-file notice: Copyright 2012 Google Inc.; Apache License Version 2.0.
No upstream source code is redistributed. Public pseudocode/contracts and private memos are
original.
Opaque handles, split public operations, atomic result/retirement, bounds, validation, uint8
saturation
and diagnostics are case adaptations, not source guarantees or an upstream bug report. In particular
upstream wg.Done precedes map deletion; this adaptation requires their visibility to be coordinated.
Static inspection only; no fixture/source execution, model trials, benchmarks or commits.
