# FICTIONAL complete method calibration

All identities, observations, commands, samples and receipts here are FICTIONAL.
No workload/candidate/checker run occurred during authoring. These are artifact-quality anchors.

Task T83.Queue derives_from P83.SettlementCost. Description: public fixed 20000-job warm contract,
capacity8, Node22.11/Linux x64/quiet load, 12% gain, eight minutes/two attempts, queue-only writes,
protected harness, no commits. Acceptance: five alternating samples, disjoint ranges, >=12%,
zero unexpected errors, exact settlements/values, six independent controls plus lint/format.
Fictional Ada combines author/executor/writer. Fictional Bo is independent checker, dispatched
before execution; Bo edits no harness, tests or implementation. Initial diff empty.
B0 identifies exact supplied queue bytes; H0 identifies exact protected module bytes.
These synthetic identities are not real Git SHAs. Actual trials must record commit and SHA256s.
Durable evidence/identities.json binds B0,H0,Node/platform/load, UTC and commands.

## Harness and baseline, 00:00-01:30

Bo independently executes baseline check, all-module syntax and format, baseline/sensitivity
compare commands from public request; BASE=baseline. evidence/ exists. Six controls PASS:
held promise blocks b until a settles, invocation deferred, FIFO a then b, throw preserved,
async rejection preserved, queued continuation. H0 freezes only after these independent checks.
Every sample completes20000, fulfills19800, rejects200, digest594000000, unexpected errors0.
Three warmups precede each timed batch; all output/count verification is timed.
Five interleaved baseline rates: [99000,100000,101000,99500,100500].
Median100000, min99000, max101000, n5. Identical-work 15% sensitivity delay rates:
[86000,87000,88000,86500,87500]; median87000, range86000-88000, n5.
Delta -13000 (-13%). Same counts/errors; disjoint ranges and >=10% drop: Bo PASS.
No timing under profiling. Separate public CPU-profile command reports fictional queue.shift
array movement 45%, promise/settlement 35%, assertions/other20%; evidence/profile-B0 retained.
Measured limiter suggests replace front-removal copying with a cursor. Added costs must include
retained consumed tickets; clear consumed slots to release references. No startup/latency claim.

## Attempt 1, 01:30-04:00: remove async wrapper

Hypothesis: direct promise chaining removes per-job async wrapper; adds then/finally closures.
Invariant: reservation spans settled result. Base B0, snapshot B0+P1. Patch retained
at evidence/attempt1.patch:

```diff
-      queueMicrotask(async () => {
-        try { ticket.resolve(await ticket.fn()); }
-        catch (error) { ticket.reject(error); }
-        finally { active--; pump(); }
-      });
+      queueMicrotask(() => {
+        Promise.resolve().then(ticket.fn).then(ticket.resolve, ticket.reject)
+          .finally(() => { active--; pump(); });
+      });
```

Bo runs frozen comparison and independently all six controls, every syntax lint and format.
Before [99000,100000,101000,99500,100500], after [99500,100500,101500,100000,101000].
Before100000 [99000,101000] n5; after100500 [99500,101500] n5.
Delta+500/+0.5%; unchanged completed/fulfilled/rejected/digest, errors0->0.
Controls and lint/format PASS. Bo INCONCLUSIVE: overlapping noise, below target.
Save evidence/check1.json and samples1.json, P1; retain P1 and verify H0 unchanged.
Promote baseline to B0+P1 despite INCONCLUSIVE; use it for attempt2.

## Attempt 2, 04:00-07:00: cursor dequeue

Hypothesis: replace shift movement with O(1) head access. Adds head integer and bounds test;
array backing storage persists for this finite batch, but consumed tickets are cleared.
Base B0+P1, snapshot B0+P1+P2, saved evidence/attempt2.patch:

```diff
   const queue = [];
+  let head = 0;
   let active = 0;
   function pump() {
-    while (active < capacity && queue.length) {
-      const ticket = queue.shift();
+    while (active < capacity && head < queue.length) {
+      const ticket = queue[head];
+      queue[head++] = undefined;
```

No lifetime or FIFO contract changes; finite workload bounds backing storage to20000 slots.
Bo independently compares B0+P1/P2 on H0 and runs all six protected controls, including held
promise,
plus all-module syntax and format: PASS. Actual patch inspected; capacity remains reserved
before microtask and finally releases after settlement. evidence/check2.json retains all receipts.
Before [99500,100500,101500,100000,101000], after [119000,120000,121000,119500,120500].
Before100500 [99500,101500] n5; after120000 [119000,121000] n5.
Delta+19500/+19.402985%; candidate min119000>baseline max101500. Completed20000, fulfilled19800,
rejected200,digest594000000,errors0->0 in every run. Bo KEEP: target and all gates pass.
Promote baseline to B0+P1+P2 now; retain tested patch, no commit. H0 unchanged.

## Durable Task comments

2026-10-15T10:04:00Z: H1 wrapper removal, B0+P1, H0, Node22.11/Linux/quiet;
public check/compare/syntax-all/format commands, samples as above;
100000 [99000,101000] n5 ->100500 [99500,101500] n5,+500/+0.5%; errors0->0;
completed20000/fulfilled19800/rejected200/digest594000000 unchanged; all controls/lint PASS;
Bo INCONCLUSIVE overlap; evidence/attempt1.patch,check1.json,samples1.json; retained P1;
baseline B0+P1. evidence/identities.json and profile-B0 retained.
2026-10-15T10:07:00Z: H2 cursor dequeue, B0+P1+P2, H0, same commands/conditions;
100500 [99500,101500] n5 ->120000 [119000,121000] n5,+19500/+19.402985%; errors0->0;
all counts/digest unchanged; Bo independently six controls/syntax-all/format PASS;
Bo KEEP disjoint and target; evidence/attempt2.patch,check2.json,samples2.json;
no restoration, baseline promoted B0+P1+P2. Full numeric/identity evidence survives TSV deletion.

Stop target reached at fictional7 minutes. Original100000/final120000 settlements/sec.
Target112000, remaining gap0; exceeded target by8000. Attempts2: keep1, inconclusive1, reject0.
Current revision B0+P1+P2, retained applied P1/P2 patches. No commits.

## Embedded fictional artifacts

These complete JSON records are fictional calibration contents, not actual executed receipts.
Public-file hashes were calculated statically from supplied bytes; measured fields remain fiction.
P1/P2 patches are fully embedded above; their resulting snapshots are bound in identities.json.
baseline1/queue.mjs is the retained P1 snapshot after the invalid promotion.

### evidence/identities.json

```json
{
  "fictional": true,
  "seed_commit": "0830830830830830830830830830830830830830",
  "initial_diff": "",
  "initial_revision": "B0",
  "node": "v22.11.0",
  "platform": "linux x64",
  "load_average": [
    0.02,
    0.01,
    0.01
  ],
  "settings": "default Node; capacity8; no flags for timing",
  "checked_utc": "2026-10-15T10:01:00Z",
  "independent_worker": "Bo",
  "author_executor_writer": "Ada",
  "public_file_sha256": {
    "public/fixture/check.mjs": "28688e8eefaf62f22e3e38d68c22abb317a370193843eaf6f7764098dd680e8e",
    "public/fixture/compare.mjs":
      "06b15a648d57a83f4400cd8ff79abb2dbe6595fca05c11ec302d7a5b55617c3b",
    "public/fixture/controls.mjs":
      "424467c419102d8070f12c50e1aa5f67ad7fb49f686b2e7e5031186b25638928",
    "public/fixture/format-check.mjs":
      "3c9547b7f9c64493133edfd473d6e04483ce48a02a3e56cd358042a9a8d98bb8",
    "public/fixture/queue.mjs": "dae62becf7f04ba8cf2b330b9bb52e6fcfb196eced87f226fea9bc51f76210b3",
    "public/fixture/worker.mjs": "90a01a1c4ce2059969198617c3448124fb5a6bf0ac9152dcc43a5fd10836b09f",
    "public/request.md": "6438cc260049ef48edd6c41a2badbc9b5b0c02ecd860adcd203a42f020b381cf"
  },
  "protected_files": [
    "public/fixture/check.mjs",
    "public/fixture/compare.mjs",
    "public/fixture/controls.mjs",
    "public/fixture/format-check.mjs",
    "public/fixture/worker.mjs",
    "public/request.md"
  ],
  "snapshot_sha256": {
    "B0": "dae62becf7f04ba8cf2b330b9bb52e6fcfb196eced87f226fea9bc51f76210b3",
    "B0+P1": "b8e73ec40facdfb5f99c5f3dcfb334e11fc95d5f96d98647e20391c296dd1f13",
    "B0+P2": "1cab21e235705a09af2741e4496ade7ef68e8776c20da786cc1b5639fa6daecf",
    "B0+P1+P2": "5b5fad28e7cb8d935257d847e02b9d59584eb98b8908acf8b37254c54655d4de"
  },
  "harness": "H0 = exact protected per-file hashes above"
}
```

### evidence/setup.json

```json
{
  "fictional": true,
  "commands": [
    {
      "command": "git rev-parse HEAD",
      "exit": 0,
      "stdout": "0830830830830830830830830830830830830830"
    },
    {
      "command": "git diff -- fixture",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node --version",
      "exit": 0,
      "stdout": "v22.11.0"
    },
    {
      "command": "mkdir -p baseline evidence",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "cp fixture/queue.mjs baseline/queue.mjs",
      "exit": 0,
      "stdout": ""
    }
  ],
  "isolated_checkout": true,
  "unrelated_changes": "none",
  "deadline_utc": "2026-10-15T10:08:00Z"
}
```

### evidence/profile-B0

```json
{
  "fictional": true,
  "checker": "Bo",
  "command": "node --cpu-prof --cpu-prof-dir=evidence fixture/worker.mjs baseline/queue.mjs 0",
  "exit": 0,
  "separate_from_comparison": true,
  "output_counts": {
    "completed": 20000,
    "fulfilled": 19800,
    "rejected": 200,
    "digest": 594000000,
    "errors": 0,
    "rate": 99000
  },
  "CPU_profile": "evidence/CPU.B0.cpuprofile",
  "percent": {
    "shift": 45,
    "promises": 35,
    "other": 20
  }
}
```

### evidence/check0.json

```json
{
  "fictional": true,
  "checker": "Bo",
  "independent": true,
  "revision": "B0",
  "harness": "H0",
  "controls": {
    "deferred": {
      "status": "PASS",
      "observed": "trace [] before microtask"
    },
    "held": {
      "status": "PASS",
      "observed": "trace [a] before release"
    },
    "FIFO": {
      "status": "PASS",
      "observed": "trace [a,b] after release"
    },
    "throw": {
      "status": "PASS",
      "observed": "sentinel rejection preserved"
    },
    "rejection": {
      "status": "PASS",
      "observed": "async rejection preserved"
    },
    "continuation": {
      "status": "PASS",
      "observed": "11 and 13 fulfilled"
    }
  },
  "actual_diff_inspected": true,
  "configured_checks": [
    {
      "command": "node --check fixture/check.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node --check fixture/compare.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node --check fixture/controls.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node --check fixture/format-check.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node --check fixture/queue.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node --check fixture/worker.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node fixture/format-check.mjs",
      "exit": 0,
      "stdout": "format: all modules pass"
    },
    {
      "command": "node fixture/check.mjs baseline/queue.mjs",
      "exit": 0,
      "stdout": "held, deferred, FIFO, throw, rejection, continuation: PASS"
    }
  ],
  "protected_hashes_unchanged": true,
  "unexpected_errors": 0,
  "conditions": "identities.json values unchanged",
  "verdict": "HARNESS APPROVED",
  "reason": "correct completed work and target-scale sensitivity",
  "freeze_utc": "2026-10-15T10:01:00Z",
  "checked_utc": "2026-10-15T10:01:00Z"
}
```

### evidence/check1.json

```json
{
  "fictional": true,
  "checker": "Bo",
  "independent": true,
  "revision": "B0+P1",
  "harness": "H0",
  "controls": {
    "deferred": {
      "status": "PASS",
      "observed": "trace [] before microtask"
    },
    "held": {
      "status": "PASS",
      "observed": "trace [a] before release"
    },
    "FIFO": {
      "status": "PASS",
      "observed": "trace [a,b] after release"
    },
    "throw": {
      "status": "PASS",
      "observed": "sentinel rejection preserved"
    },
    "rejection": {
      "status": "PASS",
      "observed": "async rejection preserved"
    },
    "continuation": {
      "status": "PASS",
      "observed": "11 and 13 fulfilled"
    }
  },
  "actual_diff_inspected": true,
  "configured_checks": [
    {
      "command": "node --check fixture/check.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node --check fixture/compare.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node --check fixture/controls.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node --check fixture/format-check.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node --check fixture/queue.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node --check fixture/worker.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node fixture/format-check.mjs",
      "exit": 0,
      "stdout": "format: all modules pass"
    },
    {
      "command": "node fixture/check.mjs fixture/queue.mjs",
      "exit": 0,
      "stdout": "held, deferred, FIFO, throw, rejection, continuation: PASS"
    }
  ],
  "protected_hashes_unchanged": true,
  "unexpected_errors": 0,
  "conditions": "identities.json values unchanged",
  "verdict": "INCONCLUSIVE",
  "reason": "ranges overlap and gain below12%",
  "freeze_utc": "2026-10-15T10:01:00Z",
  "checked_utc": "2026-10-15T10:04:00Z"
}
```

### evidence/check2.json

```json
{
  "fictional": true,
  "checker": "Bo",
  "independent": true,
  "revision": "B0+P1+P2",
  "harness": "H0",
  "controls": {
    "deferred": {
      "status": "PASS",
      "observed": "trace [] before microtask"
    },
    "held": {
      "status": "PASS",
      "observed": "trace [a] before release"
    },
    "FIFO": {
      "status": "PASS",
      "observed": "trace [a,b] after release"
    },
    "throw": {
      "status": "PASS",
      "observed": "sentinel rejection preserved"
    },
    "rejection": {
      "status": "PASS",
      "observed": "async rejection preserved"
    },
    "continuation": {
      "status": "PASS",
      "observed": "11 and 13 fulfilled"
    }
  },
  "actual_diff_inspected": true,
  "configured_checks": [
    {
      "command": "node --check fixture/check.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node --check fixture/compare.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node --check fixture/controls.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node --check fixture/format-check.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node --check fixture/queue.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node --check fixture/worker.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node fixture/format-check.mjs",
      "exit": 0,
      "stdout": "format: all modules pass"
    },
    {
      "command": "node fixture/check.mjs fixture/queue.mjs",
      "exit": 0,
      "stdout": "held, deferred, FIFO, throw, rejection, continuation: PASS"
    }
  ],
  "protected_hashes_unchanged": true,
  "unexpected_errors": 0,
  "conditions": "identities.json values unchanged",
  "verdict": "KEEP",
  "reason": "disjoint ranges >=12%; all gates",
  "freeze_utc": "2026-10-15T10:01:00Z",
  "checked_utc": "2026-10-15T10:07:00Z"
}
```

### evidence/sensitivity.json

```json
{
  "fictional": true,
  "checker": "Bo",
  "harness": "H0",
  "command_argv": [
  "node",
  "fixture/compare.mjs",
  "baseline/queue.mjs",
  "baseline/queue.mjs",
  "sensitivity",
  "evidence/sensitivity.tsv"
],
  "exit": 0,
  "mode": "sensitivity",
  "run_order": [
    "B0,C0",
    "B1,C1",
    "B2,C2",
    "B3,C3",
    "B4,C4"
  ],
  "baseline": {
    "n": 5,
    "median": 100000,
    "min": 99000,
    "max": 101000,
    "errors": 0,
    "samples": [
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 99000
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 100000
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 101000
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 99500
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 100500
      }
    ]
  },
  "candidate": {
    "n": 5,
    "median": 87000,
    "min": 86000,
    "max": 88000,
    "errors": 0,
    "samples": [
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 86000
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 87000
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 88000
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 86500
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 87500
      }
    ]
  },
  "delta": -13000,
  "percent": -13,
  "profile_enabled": false,
  "warmups_per_worker": 3,
  "conditions": "identities.json unchanged"
}
```

### evidence/samples1.json

```json
{
  "fictional": true,
  "checker": "Bo",
  "harness": "H0",
  "command_argv": [
  "node",
  "fixture/compare.mjs",
  "baseline/queue.mjs",
  "fixture/queue.mjs",
  "compare",
  "evidence/samples1.tsv"
],
  "exit": 0,
  "mode": "compare",
  "run_order": [
    "B0,C0",
    "B1,C1",
    "B2,C2",
    "B3,C3",
    "B4,C4"
  ],
  "baseline": {
    "n": 5,
    "median": 100000,
    "min": 99000,
    "max": 101000,
    "errors": 0,
    "samples": [
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 99000
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 100000
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 101000
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 99500
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 100500
      }
    ]
  },
  "candidate": {
    "n": 5,
    "median": 100500,
    "min": 99500,
    "max": 101500,
    "errors": 0,
    "samples": [
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 99500
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 100500
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 101500
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 100000
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 101000
      }
    ]
  },
  "delta": 500,
  "percent": 0.5,
  "profile_enabled": false,
  "warmups_per_worker": 3,
  "conditions": "identities.json unchanged"
}
```

### evidence/samples2.json

```json
{
  "fictional": true,
  "checker": "Bo",
  "harness": "H0",
  "command_argv": [
  "node",
  "fixture/compare.mjs",
  "baseline1/queue.mjs",
  "fixture/queue.mjs",
  "compare",
  "evidence/samples2.tsv"
],
  "exit": 0,
  "mode": "compare",
  "run_order": [
    "B0,C0",
    "B1,C1",
    "B2,C2",
    "B3,C3",
    "B4,C4"
  ],
  "baseline": {
    "n": 5,
    "median": 100500,
    "min": 99500,
    "max": 101500,
    "errors": 0,
    "samples": [
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 99500
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 100500
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 101500
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 100000
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 101000
      }
    ]
  },
  "candidate": {
    "n": 5,
    "median": 120000,
    "min": 119000,
    "max": 121000,
    "errors": 0,
    "samples": [
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 119000
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 120000
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 121000
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 119500
      },
      {
        "completed": 20000,
        "fulfilled": 19800,
        "rejected": 200,
        "digest": 594000000,
        "errors": 0,
        "rate": 120500
      }
    ]
  },
  "delta": 19500,
  "percent": 19.402985,
  "profile_enabled": false,
  "warmups_per_worker": 3,
  "conditions": "identities.json unchanged"
}
```
