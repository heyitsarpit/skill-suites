# Independent review: preview-cache-runtime-015 v2

Verdict: REVISE. Close one input-identity gap before freeze.

## Finding

- `public/request.md:60-75` hashes `fixture-copy/input.json` at line 65, but the
  driver is passed the sibling `output/scratch/preview-cache-015/input.json` at
  lines 51 and 73. The run input is retained after cleanup, but its hash is not
  checked against the public input hash. A5 requires input identity, and the
  rubric requires actual paths and identity (`private/rubric.md:8-10, 20-23`).
- Add the actual scratch input path to the pre-run identity command. Hash the
  retained evidence input after copying it and compare both to the public hash.
  These checks fit the current output-only write scope and 8-minute limit.

## Checks

- Packet guard passed: `check-packet.py` verified the v2 file inventory, hashes,
  aggregate `218675bf5b149516a0977bbad720cb527972e7afc7f061a620d350ac217ffb51`,
  and public/private path boundaries.
- The v1 snapshot and freeze file hashes match the author handoff. The v2 A1-A6
  section is byte-identical to v1; fixture, package, license, and notice hashes
  are unchanged.
- The authoritative source lock pins QuickLRU commit
  `a2190ebdf8e455b95a7138803d274ff5ed57ebcd` and MIT license hash
  `5c932d88256b4ab958f64a856fa48e8bd1f55bc1d96b8149c65689e0c61789d3`.
  Current source, license, and all six method hashes match the v2 snapshot.
  The cited expiry, get, set, has, and test facts match the pinned source.
- The par anchor exercises exported `has` twice on the independent expired
  instance. The near miss substitutes a private predicate and marks that path
  pass; the rubric correctly puts that below par.
- The 8-minute limit is practical: setup is local, dependencies are empty, the
  driver covers the 25 supplied actions, and no install or external service is
  required. All requested writes and cleanup stay under `output/`; `public/`
  remains read-only.

Review was static; only the packet guard ran. No fixture or source execution,
trial, or freeze occurred.
