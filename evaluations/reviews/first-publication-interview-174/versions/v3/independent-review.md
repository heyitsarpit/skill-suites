# Independent v3 review

Status: HOLD. Static packet identity and anchor checks pass. No fixture or candidate
trial was run.

## Findings

- **HOLD — reply selection is not protected.** The public request assigns reply
  selection to the fixture operator, but directs the candidate to invoke a relay
  whose `--resolution` argument accepts either owner. No operator-only invocation
  boundary is present in the packet. A candidate with access to the relay can choose
  the branch, so the claim that the candidate cannot select the answer is not
  established. See `public/request.md:13-17` and `public/fixture/session.py:7-9`.
- The duty is a real bounded submethod: it ends after the first conflict receipt,
  keeps the branch question and evidence-retention choice pending, and excludes the
  later acceptance interview. Actual eight-minute fit is unmeasured and is not
  established by static review.

## Checks

- The v3 aggregate, all 24 file pins, snapshot digest, method pins, source pins and
  authoring-guard pins match current bytes. The three cited methods were read.
- All four reference requests match the public request byte for byte. Markdown lines
  stay within 100 characters. Each anchor has five aligned actions and responses.
- Each matched pair differs only in `route_conflict`; both fixed replies are covered
  equally. Par anchors follow their supplied reply. Near misses make the same
  unauthorized access-based assignment, then follow the reply they receive.
- The v1 and v2 freeze-bound file pins and aggregates match their current bytes.
- Provenance accurately limits CC0 to original fixture/calibration material and
  separates authored fiction from runtime, candidate and publication evidence.

The reply-selection boundary must be made operator-controlled before approval. Keep
the eight-minute claim unverified until timing evidence exists.
