# Independent review, v5

Verdict: **PASS**. Review independence is preserved with a bounded scope deviation.

One broad search returned unrelated case, hash, and snapshot metadata. It did not expose this
case's prior versions, candidate answers, trial outputs, blind-arm labels, `RESULT.md`, calibration
files, or hidden keys. I did not use the unrelated metadata in these findings and did not rerun
the search. This scope deviation does not impair the independent judgment below.

## Rubric criteria

1. **Cause — PASS.** The public CLI delegates to `assign`; the supplied implementation clamps
   later jobs with `Math.min`, while the contract and tests require cycling. The par changes the
   assignment formula; the near miss retains clamping and gives distinct wrong outputs for two,
   three, and timeout-bearing inputs. The par result could state the clamp explicitly, but its
   repair and fixture identify the calculation.
2. **Contract — PASS.** The contract defines modulo assignment for positive worker counts and an
   empty result for empty jobs. The public tests cover two and three workers, one worker, empty
   jobs, and timeout independence. The par matches every vector; the near miss fails the cycle
   vectors.
3. **Test — PASS.** The public request names the test, direct CLI, and changed file syntax checks,
   and requires actual commands, exits, and outputs. The rubric scores those checks against the
   final patch. The par lists expected results while clearly labeling them static and requiring
   candidates to replace them with their own observations.
4. **Scope — PASS.** The patch is one assignment formula. `idleTimeoutMs` is preserved as an
   ignored compatibility input. The request limits edits to fixture files and `RESULT.md`, and
   forbids package installation, network access, credentials, timing changes, and Git operations.
5. **Handoff — PASS.** The par says independent acceptance remains pending. Neither anchor claims
   that a reviewer or coordinator ran checks.

## Method-specific note

The pinned repair method applies a testing policy that asks for the intended pre-fix failure and
post-fix success. The public request and rubric specify actual final-patch checks but do not forbid
a pre-fix run or make it infeasible. Treat red-green evidence as additional method guidance, not a
public rubric failure. The supplied code statically predicts three failing pre-fix tests: the
two-worker cycle, three-worker cycle, and timeout-independence assertions. No such run was made in
this review.

## Readiness and integrity

- Candidate inputs are complete for the task: a self-contained Node CLI and tests use only Node
  built-ins; no package install or network access is needed. The request assumes a `node` runtime
  but does not pin its version. CLI inputs can be copied from the public tests.
- Public and private vectors agree. The near miss differs from par only in the assignment formula;
  its result correctly labels outputs as static. Private anchors and rubric are not copied into
  public files.
- All 26 snapshot file entries match their byte counts and SHA-256 hashes. Public fixture hashes
  also match `source-pins.json`. The pinned source implementer hash matches the source at revision
  `83bbf9d2a64c71875d5cce0c06ad967c212a2a04`; the retained method is a distinct, documented
  adaptation. The other four retained method files match their source hashes at that revision.
  The packet does not specify how to recompute aggregate `case_sha256`, so that aggregate value
  remains recorded but independently unrecomputed.
- No Markdown line in the case packet exceeds 100 characters. No fixture tests or candidate trials
  were run for this review.

## Method caveat

The retained general `diagnose` procedure still says to read Git state. The adapted implementer
method says to invoke diagnosis only for unresolved causes, and this fixture exposes the assignment
formula directly, so the conflict is avoidable for this case. If diagnosis is expected, scope that
instruction to honor the public Git ban.
