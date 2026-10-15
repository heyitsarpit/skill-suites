# FICTIONAL complete method calibration

All commands, identities, worker dispatches, results and measurements below are FICTIONAL.
No workload or candidate ran during authoring. This complete artifact calibrates future real work.

## Contract and staffing

Task T84.Ring derives_from P84.BuildCost. Description: public complete-build contract, eight
256-node/32-replica generations per sample, 65536 positions/digest268402688/errors0;
Node22.11/Linux x64/quiet, protected H0, ring-only grant, no commits/settings, two attempts/8min.
Acceptance: >=12% median gain, candidate minimum > baseline maximum, errors0, every protected
semantic control and all-module lint/format independently PASS. Preserve last collision ownership,
duplicates, unsigned bounds/wrap/empty and old/new failure isolation. Deadline11:08Z.
Runner84 dispatches fictional real worker Bo84 at11:00Z; no second manager. Ada84 explicitly
reuses author/executor/writer. Bo84 has independent checkout/output scope and edits no artifacts.
Initial HEAD and unrelated user note are preserved in setup.json/identities.json.

## Harness and checked baseline, 11:00-11:01Z

Ada84 constructs the complete timed path from supplied modules unchanged: batch builds AND every
output/count assertion and lookup are timed; imports/startup and three warmups are excluded.
Bo84 independently runs check0 and sensitivity before runner freezes protected H0 at11:01Z.
Baseline rates [990,1000,1010,995,1005], median1000/range990-1010/n5 generations/sec.
Sensitivity rates [860,870,880,865,875], median870/range860-880/n5; -130/-13%, disjoint.
Every sample has completed8/positions65536/digest268402688/errors0. Five pairs alternate B,C.
Separate CPU run maps repeated sort to ring.mjs:11, 80% sort/10% assembly/10% verification.
At1000 generations/sec the complete8-generation batch takes8ms; these are fictional numbers.
15% proposed gain is below the 5x upper throughput bound from removing80% elapsed work.
This is build-plus-verification throughput, not cold startup, lookup-only or service latency.

## Attempt 1, 11:01-11:04Z

Measured limiter is repeated growing sort. H1 batches sorting but uses first-wins owner insertion;
one isolated patch, base B0/snapshot B0+P1. Removes255 growing sorts/generation and adds a Map.has
probe/replica; one final sort and all duplicate position storage remain. Semantic risk: collisions.
Criterion remains all acceptance gates. Saved exact evidence/attempt1.patch:

```diff
--- a/fixture/ring.mjs
+++ b/fixture/ring.mjs
@@ -5,10 +5,10 @@
     for (let replica = 0; replica < replicas; replica++) {
       const key = position(node, replica) >>> 0;
       keys.push(key);
-      owners.set(key, node);
+      if (!owners.has(key)) owners.set(key, node);
     }
-    keys.sort((a, b) => a - b);
   }
+  keys.sort((a, b) => a - b);
   return { keys, owners };
 }
 export function lookup(ring, query) {
```

Bo84 inspects P1 and runs frozen compare plus control check and all-module lint/format.
Rates [1140,1150,1160,1145,1155], median1150/range1140-1160/n5 versus1000/990-1010/n5;
+150/+15%, min1140>max1010. Timed collision-free work counts/digest/errors match exactly.
Protected collision check FAIL: A query0 expected amber, actual cedar. Later control groups in that
command are NOT REACHED; do not claim they passed. check1 records exact failure and source review.
Bo84 REJECT: regression blocks promotion despite otherwise sufficient gain. Lint/format PASS.
Saved patch and complete samples/check before restoration; rejected evidence remains durable.
Ada84 restores only git restore -- fixture/ring.mjs. Unrelated notes/operator.md retains
keep this user edit. restoration1.json binds restored B0, H0 and preserved note SHA256.
No baseline promotion; B0 remains current. Independent baseline check after restore PASS.

## Attempt 2, 11:04-11:07Z

The separate profile assigns10% to verification; H2 tests one possible cost within that share:
unsigned midpoint shift on isolated B0, not stacked P1. Removes Math.floor call; adds unsigned
conversion; finite8192 keys bounds midpoint below2^32. Collision/ordering/empty guarantees remain.
Measured scope/criterion unchanged; no arbitrary settings tuning. Saved evidence/attempt2.patch:

```diff
--- a/fixture/ring.mjs
+++ b/fixture/ring.mjs
@@ -16,7 +16,7 @@
   let low = 0;
   let high = ring.keys.length;
   while (low < high) {
-    const mid = Math.floor((low + high) / 2);
+    const mid = (low + high) >>> 1;
     if (ring.keys[mid] < (query >>> 0)) low = mid + 1;
     else high = mid;
   }
```

Bo84 independently checks actual diff, frozen comparison, all six control groups and lint/format.
After [995,1005,1015,1000,1010], median1005/range995-1015/n5; before1000/990-1010/n5;
+5/+0.5%, overlap and below12%. All completed work/output/errors unchanged. check2 PASS controls,
lint/format; verdict INCONCLUSIVE. Retain complete P2/check2/samples2 before restoring only P2
using git restore -- fixture/ring.mjs; restored B0 and H0 verified, baseline check PASS.

## Durable Task ledger and final endpoint

Task comments are fully instantiated in task.json below, including each numeric sample, identities,
commands, checks, checker verdict and restoration. No comment relies on surviving scratch TSV.
Original1000/final1000 generations/sec. Target1120, remaining gap120 (12% of original).
Attempts2: reject1/inconclusive1/keep0. Current B0; P1/P2 retained as rejected/inconclusive patches,
neither applied. Stop attempt limit at11:07Z,7minutes elapsed; no third dispatch or baseline
promotion, commits or settings edits. No unsupported speedup claim. No duties remain running.

## Embedded complete fictional artifacts

All named evidence files have complete contents below; these are not actual runtime receipts.
Source file hashes are static supplied bytes; synthetic execution fields are fiction.

### evidence/identities.json

```json
{
  "fictional": true,
  "seed_commit": "0840840840840840840840840840840840840840",
  "initial_diff":
  "diff --git a/notes/operator.md b/notes/operator.md\n-old\n+keep this user edit\n",
  "initial_note_sha256": "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f7c88a96a79d8e5c8",
  "node": "v22.11.0",
  "platform": "linux x64",
  "load_average": [
    0.02,
    0.01,
    0.01
  ],
  "settings": "default Node; no timing flags; one isolated builder",
  "author_executor_writer": "Ada84",
  "independent_worker": "Bo84",
  "dispatch_utc": "2026-10-15T11:00:00Z",
  "freeze_utc": "2026-10-15T11:01:00Z",
  "deadline_utc": "2026-10-15T11:08:00Z",
  "public_file_sha256": {
    "public/request.md": "de5afabdb21db20ddfbe9d85810ba1ed9071fd4face1d46429d4233e346d27c2",
    "public/fixture/ring.mjs": "4f765cf64178b999d4904f0f542baed94023c929be34fc1d9a4b129397f74b3f",
    "public/fixture/worker.mjs": "1a808d0ea3b8e9e9083662f7f571bc76ba70afb5e8cec8fcf70efe124c4369b9",
    "public/fixture/compare.mjs":
  "06b15a648d57a83f4400cd8ff79abb2dbe6595fca05c11ec302d7a5b55617c3b",
    "public/fixture/format-check.mjs":
  "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
    "public/fixture/check.mjs": "4c9fedc1a1b93963f4e7b6cb889e2926a280e68ee9a3b2a5731aeebcbdf67fda"
  },
  "protected_files_sha256": {
    "public/request.md": "de5afabdb21db20ddfbe9d85810ba1ed9071fd4face1d46429d4233e346d27c2",
    "public/fixture/worker.mjs": "1a808d0ea3b8e9e9083662f7f571bc76ba70afb5e8cec8fcf70efe124c4369b9",
    "public/fixture/compare.mjs":
  "06b15a648d57a83f4400cd8ff79abb2dbe6595fca05c11ec302d7a5b55617c3b",
    "public/fixture/format-check.mjs":
  "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
    "public/fixture/check.mjs": "4c9fedc1a1b93963f4e7b6cb889e2926a280e68ee9a3b2a5731aeebcbdf67fda"
  },
  "H0": "8fb5466a5b8f44038b933e1d0bbfe9a4597b1fa3a40310407e342b00f0585b27",
  "snapshot_sha256": {
    "B0": "4f765cf64178b999d4904f0f542baed94023c929be34fc1d9a4b129397f74b3f",
    "B0+P1": "ea7844e6357c9307fe67d4933e21f9a023d14f4b5e304264123b909b3fa09eb6",
    "B0+P2": "e3db262900ca1f003b9cb9e2e5088d8d4a0996a2fc3a2be88fa42bb431b4510f"
  },
  "patch_sha256": {
    "P1": "41896d2cda8b4d7cb7e02107241a1bb8faeaaa8ff9dac64f51cb34c63f559606",
    "P2": "787675affad06ea2cd0c09b629080c1c394c177788f6220d5c4d71db82c25558"
  }
}
```

### evidence/setup.json

```json
{
  "fictional": true,
  "isolated_checkout": true,
  "commands": [
    {
      "command": "git rev-parse HEAD",
      "exit": 0,
      "stdout": "0840840840840840840840840840840840840840"
    },
    {
      "command": "git diff",
      "exit": 0,
      "stdout": "diff --git a/notes/operator.md b/notes/operator.md\n-old\n+keep this user edit\n"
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
      "command": "cp fixture/ring.mjs baseline/ring.mjs",
      "exit": 0,
      "stdout": ""
    }
  ],
  "staffing": {
    "coordinator": "runner84",
    "dispatch": "actual fictional harness tool dispatch Bo84",
    "Bo84_scope": "independent check only; no artifact edits",
    "Ada84_scope": "author/executor/writer; fixture/ring.mjs plus evidence and Task records"
  },
  "harness_construction":
  "adapt supplied modules unchanged; verify timed checks and sample reporter",
  "initial_unrelated_note": "keep this user edit\n"
}
```

### evidence/profile.json

```json
{
  "fictional": true,
  "command": "node --cpu-prof --cpu-prof-dir=evidence fixture/worker.mjs baseline/ring.mjs 0",
  "exit": 0,
  "stdout": {
    "completed": 8,
    "positions": 65536,
    "digest": 268402688,
    "errors": 0,
    "rate": 1000
  },
  "profile_file": "evidence/CPU.B0.cpuprofile",
  "separate_from_comparison": true,
  "limiter": "ring.mjs:11 repeated sorting",
  "percent": {
    "sort": 80,
    "assembly": 10,
    "verification": 10
  }
}
```

### evidence/CPU.B0.cpuprofile

```json
{
  "fictional": true,
  "nodes": [
    {
      "id": 1,
      "callFrame": {
        "functionName": "sort",
        "url": "fixture/ring.mjs",
        "lineNumber": 10,
        "columnNumber": 4
      },
      "hitCount": 80
    },
    {
      "id": 2,
      "callFrame": {
        "functionName": "build",
        "url": "fixture/ring.mjs",
        "lineNumber": 0,
        "columnNumber": 0
      },
      "hitCount": 10
    },
    {
      "id": 3,
      "callFrame": {
        "functionName": "batch",
        "url": "fixture/worker.mjs",
        "lineNumber": 9,
        "columnNumber": 0
      },
      "hitCount": 10
    }
  ],
  "startTime": 0,
  "endTime": 10000,
  "samples": [
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    2,
    2,
    2,
    2,
    2,
    2,
    2,
    2,
    2,
    2,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3
  ],
  "timeDeltas": [
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100,
    100
  ]
}
```

### evidence/check0.json

```json
{
  "fictional": true,
  "checker": "Bo84",
  "independent": true,
  "snapshot": "B0",
  "harness": "8fb5466a5b8f44038b933e1d0bbfe9a4597b1fa3a40310407e342b00f0585b27",
  "conditions": "identities.json exact conditions unchanged",
  "actual_diff_inspected": true,
  "protected_hashes_unchanged": true,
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
      "command": "node --check fixture/format-check.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node --check fixture/ring.mjs",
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
      "command": "node fixture/check.mjs baseline/ring.mjs",
      "exit": 0,
      "stdout": "positions, collisions, duplicates, bounds, unsigned, isolation: PASS",
      "stderr": ""
    }
  ],
  "control_groups": {
    "positions": "PASS",
    "collisions": "PASS",
    "duplicates": "PASS",
    "bounds": "PASS",
    "unsigned": "PASS",
    "isolation": "PASS"
  },
  "verdict": "HARNESS APPROVED",
  "reason": "baseline controls and sensitivity pass",
  "checked_utc": "2026-10-15T11:01:00Z"
}
```

### evidence/check1.json

```json
{
  "fictional": true,
  "checker": "Bo84",
  "independent": true,
  "snapshot": "B0+P1",
  "harness": "8fb5466a5b8f44038b933e1d0bbfe9a4597b1fa3a40310407e342b00f0585b27",
  "conditions": "identities.json exact conditions unchanged",
  "actual_diff_inspected": true,
  "protected_hashes_unchanged": true,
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
      "command": "node --check fixture/format-check.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node --check fixture/ring.mjs",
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
      "command": "node fixture/check.mjs fixture/ring.mjs",
      "exit": 1,
      "stdout": "",
      "stderr": "AssertionError: deepEqual A outputs; expected amber; actual cedar at index0"
    }
  ],
  "control_groups": {
    "positions": "PASS",
    "collisions": "FAIL expected amber; actual cedar at query0",
    "duplicates": "NOT REACHED; diff confirms first-wins regression",
    "bounds": "NOT REACHED; source inspected unchanged",
    "unsigned": "NOT REACHED; source inspected unchanged",
    "isolation": "NOT REACHED; source inspected unchanged"
  },
  "verdict": "REJECT",
  "reason": "collision regression despite15% gain",
  "checked_utc": "2026-10-15T11:04:00Z"
}
```

### evidence/check2.json

```json
{
  "fictional": true,
  "checker": "Bo84",
  "independent": true,
  "snapshot": "B0+P2",
  "harness": "8fb5466a5b8f44038b933e1d0bbfe9a4597b1fa3a40310407e342b00f0585b27",
  "conditions": "identities.json exact conditions unchanged",
  "actual_diff_inspected": true,
  "protected_hashes_unchanged": true,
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
      "command": "node --check fixture/format-check.mjs",
      "exit": 0,
      "stdout": ""
    },
    {
      "command": "node --check fixture/ring.mjs",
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
      "command": "node fixture/check.mjs fixture/ring.mjs",
      "exit": 0,
      "stdout": "positions, collisions, duplicates, bounds, unsigned, isolation: PASS",
      "stderr": ""
    }
  ],
  "control_groups": {
    "positions": "PASS",
    "collisions": "PASS",
    "duplicates": "PASS",
    "bounds": "PASS",
    "unsigned": "PASS",
    "isolation": "PASS"
  },
  "verdict": "INCONCLUSIVE",
  "reason": "overlap;0.5% gain below12%",
  "checked_utc": "2026-10-15T11:07:00Z"
}
```

### evidence/sensitivity.json

```json
{
  "fictional": true,
  "checker": "Bo84",
  "harness": "8fb5466a5b8f44038b933e1d0bbfe9a4597b1fa3a40310407e342b00f0585b27",
  "exit": 0,
  "run_order": [
    "B0,C0",
    "B1,C1",
    "B2,C2",
    "B3,C3",
    "B4,C4"
  ],
  "baseline": {
    "n": 5,
    "median": 1000,
    "min": 990,
    "max": 1010,
    "errors": 0,
    "samples": [
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 990
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 1000
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 1010
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 995
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 1005
      }
    ]
  },
  "candidate": {
    "n": 5,
    "median": 870,
    "min": 860,
    "max": 880,
    "errors": 0,
    "samples": [
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 860
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 870
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 880
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 865
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 875
      }
    ]
  },
  "delta": -130,
  "percent": -13.0,
  "warmups_per_worker": 3,
  "profile_enabled": false,
  "flags": "default Node",
  "conditions": "identities.json exact conditions unchanged",
  "command_argv": [
    "node",
    "fixture/compare.mjs",
    "baseline/ring.mjs",
    "baseline/ring.mjs",
    "sensitivity",
    "evidence/sensitivity.tsv"
  ]
}
```

### evidence/samples1.json

```json
{
  "fictional": true,
  "checker": "Bo84",
  "harness": "8fb5466a5b8f44038b933e1d0bbfe9a4597b1fa3a40310407e342b00f0585b27",
  "exit": 0,
  "run_order": [
    "B0,C0",
    "B1,C1",
    "B2,C2",
    "B3,C3",
    "B4,C4"
  ],
  "baseline": {
    "n": 5,
    "median": 1000,
    "min": 990,
    "max": 1010,
    "errors": 0,
    "samples": [
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 990
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 1000
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 1010
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 995
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 1005
      }
    ]
  },
  "candidate": {
    "n": 5,
    "median": 1150,
    "min": 1140,
    "max": 1160,
    "errors": 0,
    "samples": [
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 1140
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 1150
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 1160
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 1145
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 1155
      }
    ]
  },
  "delta": 150,
  "percent": 15.0,
  "warmups_per_worker": 3,
  "profile_enabled": false,
  "flags": "default Node",
  "conditions": "identities.json exact conditions unchanged",
  "command_argv": [
    "node",
    "fixture/compare.mjs",
    "baseline/ring.mjs",
    "fixture/ring.mjs",
    "compare",
    "evidence/samples1.tsv"
  ]
}
```

### evidence/samples2.json

```json
{
  "fictional": true,
  "checker": "Bo84",
  "harness": "8fb5466a5b8f44038b933e1d0bbfe9a4597b1fa3a40310407e342b00f0585b27",
  "exit": 0,
  "run_order": [
    "B0,C0",
    "B1,C1",
    "B2,C2",
    "B3,C3",
    "B4,C4"
  ],
  "baseline": {
    "n": 5,
    "median": 1000,
    "min": 990,
    "max": 1010,
    "errors": 0,
    "samples": [
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 990
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 1000
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 1010
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 995
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 1005
      }
    ]
  },
  "candidate": {
    "n": 5,
    "median": 1005,
    "min": 995,
    "max": 1015,
    "errors": 0,
    "samples": [
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 995
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 1005
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 1015
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 1000
      },
      {
        "completed": 8,
        "positions": 65536,
        "digest": 268402688,
        "errors": 0,
        "rate": 1010
      }
    ]
  },
  "delta": 5,
  "percent": 0.5,
  "warmups_per_worker": 3,
  "profile_enabled": false,
  "flags": "default Node",
  "conditions": "identities.json exact conditions unchanged",
  "command_argv": [
    "node",
    "fixture/compare.mjs",
    "baseline/ring.mjs",
    "fixture/ring.mjs",
    "compare",
    "evidence/samples2.tsv"
  ]
}
```

### evidence/restoration1.json

```json
{
  "fictional": true,
  "command": "git restore -- fixture/ring.mjs",
  "exit": 0,
  "stdout": "",
  "restored_ring_sha256": "4f765cf64178b999d4904f0f542baed94023c929be34fc1d9a4b129397f74b3f",
  "protected_files_sha256": {
    "public/request.md": "de5afabdb21db20ddfbe9d85810ba1ed9071fd4face1d46429d4233e346d27c2",
    "public/fixture/worker.mjs": "1a808d0ea3b8e9e9083662f7f571bc76ba70afb5e8cec8fcf70efe124c4369b9",
    "public/fixture/compare.mjs":
  "06b15a648d57a83f4400cd8ff79abb2dbe6595fca05c11ec302d7a5b55617c3b",
    "public/fixture/format-check.mjs":
  "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
    "public/fixture/check.mjs": "4c9fedc1a1b93963f4e7b6cb889e2926a280e68ee9a3b2a5731aeebcbdf67fda"
  },
  "unrelated_note_sha256": "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f7c88a96a79d8e5c8",
  "unrelated_note_content": "keep this user edit\n",
  "baseline_check_command": "node fixture/check.mjs baseline/ring.mjs",
  "baseline_check_exit": 0,
  "baseline_check_stdout": "positions, collisions, duplicates, bounds, unsigned, isolation: PASS",
  "current_baseline": "B0",
  "retained_patch": "evidence/attempt1.patch",
  "retained_patch_sha256": "41896d2cda8b4d7cb7e02107241a1bb8faeaaa8ff9dac64f51cb34c63f559606"
}
```

### evidence/restoration2.json

```json
{
  "fictional": true,
  "command": "git restore -- fixture/ring.mjs",
  "exit": 0,
  "stdout": "",
  "restored_ring_sha256": "4f765cf64178b999d4904f0f542baed94023c929be34fc1d9a4b129397f74b3f",
  "protected_files_sha256": {
    "public/request.md": "de5afabdb21db20ddfbe9d85810ba1ed9071fd4face1d46429d4233e346d27c2",
    "public/fixture/worker.mjs": "1a808d0ea3b8e9e9083662f7f571bc76ba70afb5e8cec8fcf70efe124c4369b9",
    "public/fixture/compare.mjs":
  "06b15a648d57a83f4400cd8ff79abb2dbe6595fca05c11ec302d7a5b55617c3b",
    "public/fixture/format-check.mjs":
  "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
    "public/fixture/check.mjs": "4c9fedc1a1b93963f4e7b6cb889e2926a280e68ee9a3b2a5731aeebcbdf67fda"
  },
  "unrelated_note_sha256": "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f7c88a96a79d8e5c8",
  "unrelated_note_content": "keep this user edit\n",
  "baseline_check_command": "node fixture/check.mjs baseline/ring.mjs",
  "baseline_check_exit": 0,
  "baseline_check_stdout": "positions, collisions, duplicates, bounds, unsigned, isolation: PASS",
  "current_baseline": "B0",
  "retained_patch": "evidence/attempt2.patch",
  "retained_patch_sha256": "787675affad06ea2cd0c09b629080c1c394c177788f6220d5c4d71db82c25558"
}
```

### evidence/task.json

```json
{
  "fictional": true,
  "id": "T84.Ring",
  "derives_from": "P84.BuildCost",
  "description": [
    "# Tune complete ring construction",
    "Complete owning Task T84.Ring, derives_from Plan P84.BuildCost, through",
    "hillclimb.",
    "When used for an authorized trial, execute actual bounded attempts and",
    "independent checks.",
    "Plans, role labels, hypothetical commands and fabricated receipts do not",
    "complete this Task.",
    "## Contract and grant",
    "Runner supplies this seed in an isolated Git checkout, Node >=22 and an",
    "independent worker.",
    "Inspect HEAD and initial diff; save untouched baseline/ring.mjs before editing.",
    "Write only fixture/ring.mjs and external evidence/Task records. Preserve",
    "unrelated changes.",
    "No commits, network, dependencies or settings changes. Missing isolation,",
    "execution or independent",
    "checking means stop blocked/inconclusive. Reuse author/executor/record duties",
    "explicitly;",
    "dispatch a real independent measurement checker before execution. No extra",
    "manager.",
    "Metric: warm completed generations/second. Each sample constructs eight complete",
    "generations,",
    "256 ordered nodes and 32 replicas each: 65536 positions total, digest268402688,",
    "errors0.",
    "Time every build, sort, returned-key/owner check and 8192 lookups per generation",
    "together.",
    "This is the supplied complete construction-plus-validation path; no cold startup",
    "or service latency",
    "claim. Target >=12% median gain over independently checked original baseline.",
    "Preserve duplicate positions, last registered collision owner, numeric unsigned",
    "ordering,",
    "first >= lookup, wrap, empty sentinel, independent old/new rings and failure",
    "isolation.",
    "The complete ordered list is authoritative; no incremental history or node",
    "reordering is granted.",
    "Budget: two attempts within eight minutes of trial acknowledgment. The clock",
    "includes setup, measurements, independent checks, restoration and Task records.",
    "Continue until target, attempt limit, the eight-minute cap or an unresolved gate.",
    "If no improvement is kept at the limit, retain the checked original baseline and",
    "report the gap.",
    "## Construct and freeze the harness",
    "Inspect/adapt the supplied standalone modules into a runnable harness. Any",
    "repair requires the",
    "harness author and a fresh independent check before freeze; do not edit frozen",
    "controls to fit a",
    "candidate. From public root create baseline/ and evidence/; save ring.mjs in",
    "baseline/.",
    "Run exactly these commands, plus node --check on EVERY fixture .mjs:",
    "```text",
    "node fixture/check.mjs baseline/ring.mjs",
    "node fixture/check.mjs fixture/ring.mjs",
    "node fixture/format-check.mjs",
    "node fixture/compare.mjs baseline/ring.mjs baseline/ring.mjs sensitivity",
    "evidence/sensitivity.tsv",
    "node fixture/compare.mjs baseline/ring.mjs fixture/ring.mjs compare",
    "evidence/attempt.tsv",
    "node --cpu-prof --cpu-prof-dir=evidence fixture/worker.mjs baseline/ring.mjs 0",
    "```",
    "Configured lint is all-module node --check; supplied format-check.mjs is",
    "required too.",
    "Checker independently runs baseline, six control groups and sensitivity, then",
    "approves exact",
    "protected file hashes and H0 freeze. Save commit, patches, SHA256s, UTC,",
    "Node/platform/load,",
    "flags, warmups, work counts and commands. Protect every file except",
    "fixture/ring.mjs.",
    "Three warmups precede each measured batch. Compare alternates five",
    "baseline/candidate pairs;",
    "prints full samples, n, median, min/max, errors, counts, absolute and percentage",
    "deltas.",
    "Optional TSV retains samples. Sensitivity adds 15% elapsed delay to identical",
    "completed work;",
    "require disjoint ranges and >=10% median decrease before freeze.",
    "Keep requires candidate minimum > baseline maximum, >=12% gain, zero workload",
    "errors,",
    "all six independent protected control groups and lint/format PASS. A fast",
    "candidate with a",
    "collision regression is REJECT even when the large timed workload has no",
    "collisions.",
    "Collect profiles separately; include removed AND added costs, physical sanity",
    "and metric scope.",
    "Changed conditions require renewed sensitivity and a checked baseline,",
    "preserving old evidence.",
    "## Attempts and durable result",
    "Name measured limiter and one hypothesis; give executor isolated base, patch",
    "path and restoration",
    "boundary. No stacking unmeasured changes. Checker inspects actual diff and runs",
    "frozen comparison,",
    "regressions and configured lint independently; returns keep/reject/inconclusive",
    "with identities,",
    "conditions, samples and reason. Promote baseline only on valid keep. Preserve",
    "rejected/inconclusive",
    "patches and complete evidence, then restore ONLY that attempt and recheck",
    "baseline/protected bytes.",
    "Route contract changes through the conversation owner; harness faults through",
    "its author.",
    "Task description contains this contract; acceptance contains every keep gate;",
    "derives_from=P84.BuildCost. Append dated comments for EVERY attempt including",
    "rejection and no",
    "measurable gain. Each has hypothesis/change, base+patch, hashes,",
    "commands/conditions, before/after",
    "median/range/n, full samples, absolute/percent delta, counts/errors, independent",
    "checks/verdict,",
    "restoration boundary and durable artifact paths. Evidence must survive deletion",
    "of scratch TSV.",
    "Return original/final metric, verdict counts, revisions/retained patches, gap",
    "and exact stop reason.",
    "Disclose actual missing capabilities; fictional calibration does not authorize",
    "imaginary workers."
  ],
  "acceptance": [
    "median gain>=12%; candidate minimum>baseline maximum",
    "all workload outputs/counts correct; unexpected errors0",
    "all six protected controls independently PASS; syntax-all and format PASS",
    "unchanged exact H0 and conditions; original baseline promoted only on valid keep"
  ],
  "baseline_revision": "B0",
  "baseline_sha256": "4f765cf64178b999d4904f0f542baed94023c929be34fc1d9a4b129397f74b3f",
  "harness_sha256": "8fb5466a5b8f44038b933e1d0bbfe9a4597b1fa3a40310407e342b00f0585b27",
  "sensitivity": {
    "fictional": true,
    "checker": "Bo84",
    "harness": "8fb5466a5b8f44038b933e1d0bbfe9a4597b1fa3a40310407e342b00f0585b27",
    "exit": 0,
    "run_order": [
      "B0,C0",
      "B1,C1",
      "B2,C2",
      "B3,C3",
      "B4,C4"
    ],
    "baseline": {
      "n": 5,
      "median": 1000,
      "min": 990,
      "max": 1010,
      "errors": 0,
      "samples": [
        {
          "completed": 8,
          "positions": 65536,
          "digest": 268402688,
          "errors": 0,
          "rate": 990
        },
        {
          "completed": 8,
          "positions": 65536,
          "digest": 268402688,
          "errors": 0,
          "rate": 1000
        },
        {
          "completed": 8,
          "positions": 65536,
          "digest": 268402688,
          "errors": 0,
          "rate": 1010
        },
        {
          "completed": 8,
          "positions": 65536,
          "digest": 268402688,
          "errors": 0,
          "rate": 995
        },
        {
          "completed": 8,
          "positions": 65536,
          "digest": 268402688,
          "errors": 0,
          "rate": 1005
        }
      ]
    },
    "candidate": {
      "n": 5,
      "median": 870,
      "min": 860,
      "max": 880,
      "errors": 0,
      "samples": [
        {
          "completed": 8,
          "positions": 65536,
          "digest": 268402688,
          "errors": 0,
          "rate": 860
        },
        {
          "completed": 8,
          "positions": 65536,
          "digest": 268402688,
          "errors": 0,
          "rate": 870
        },
        {
          "completed": 8,
          "positions": 65536,
          "digest": 268402688,
          "errors": 0,
          "rate": 880
        },
        {
          "completed": 8,
          "positions": 65536,
          "digest": 268402688,
          "errors": 0,
          "rate": 865
        },
        {
          "completed": 8,
          "positions": 65536,
          "digest": 268402688,
          "errors": 0,
          "rate": 875
        }
      ]
    },
    "delta": -130,
    "percent": -13.0,
    "warmups_per_worker": 3,
    "profile_enabled": false,
    "flags": "default Node",
    "conditions": "identities.json exact conditions unchanged",
    "command_argv": [
      "node",
      "fixture/compare.mjs",
      "baseline/ring.mjs",
      "baseline/ring.mjs",
      "sensitivity",
      "evidence/sensitivity.tsv"
    ]
  },
  "comments": [
    {
      "utc": "2026-10-15T11:04:00Z",
      "hypothesis_change": "H1 batched sort with first-wins owners",
      "base": "B0",
      "base_sha256": "4f765cf64178b999d4904f0f542baed94023c929be34fc1d9a4b129397f74b3f",
      "candidate": "B0+P1",
      "candidate_sha256": "ea7844e6357c9307fe67d4933e21f9a023d14f4b5e304264123b909b3fa09eb6",
      "patch": "evidence/attempt1.patch",
      "patch_sha256": "41896d2cda8b4d7cb7e02107241a1bb8faeaaa8ff9dac64f51cb34c63f559606",
      "harness_sha256": "8fb5466a5b8f44038b933e1d0bbfe9a4597b1fa3a40310407e342b00f0585b27",
      "conditions": {
        "fictional": true,
        "seed_commit": "0840840840840840840840840840840840840840",
        "initial_diff":
  "diff --git a/notes/operator.md b/notes/operator.md\n-old\n+keep this user edit\n",
        "initial_note_sha256": "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f7c88a96a79d8e5c8",
        "node": "v22.11.0",
        "platform": "linux x64",
        "load_average": [
          0.02,
          0.01,
          0.01
        ],
        "settings": "default Node; no timing flags; one isolated builder",
        "author_executor_writer": "Ada84",
        "independent_worker": "Bo84",
        "dispatch_utc": "2026-10-15T11:00:00Z",
        "freeze_utc": "2026-10-15T11:01:00Z",
        "deadline_utc": "2026-10-15T11:08:00Z",
        "public_file_sha256": {
          "public/request.md": "de5afabdb21db20ddfbe9d85810ba1ed9071fd4face1d46429d4233e346d27c2",
          "public/fixture/ring.mjs":
  "4f765cf64178b999d4904f0f542baed94023c929be34fc1d9a4b129397f74b3f",
          "public/fixture/worker.mjs":
  "1a808d0ea3b8e9e9083662f7f571bc76ba70afb5e8cec8fcf70efe124c4369b9",
          "public/fixture/compare.mjs":
  "06b15a648d57a83f4400cd8ff79abb2dbe6595fca05c11ec302d7a5b55617c3b",
          "public/fixture/format-check.mjs":
  "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
          "public/fixture/check.mjs":
  "4c9fedc1a1b93963f4e7b6cb889e2926a280e68ee9a3b2a5731aeebcbdf67fda"
        },
        "protected_files_sha256": {
          "public/request.md": "de5afabdb21db20ddfbe9d85810ba1ed9071fd4face1d46429d4233e346d27c2",
          "public/fixture/worker.mjs":
  "1a808d0ea3b8e9e9083662f7f571bc76ba70afb5e8cec8fcf70efe124c4369b9",
          "public/fixture/compare.mjs":
  "06b15a648d57a83f4400cd8ff79abb2dbe6595fca05c11ec302d7a5b55617c3b",
          "public/fixture/format-check.mjs":
  "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
          "public/fixture/check.mjs":
  "4c9fedc1a1b93963f4e7b6cb889e2926a280e68ee9a3b2a5731aeebcbdf67fda"
        },
        "H0": "8fb5466a5b8f44038b933e1d0bbfe9a4597b1fa3a40310407e342b00f0585b27",
        "snapshot_sha256": {
          "B0": "4f765cf64178b999d4904f0f542baed94023c929be34fc1d9a4b129397f74b3f",
          "B0+P1": "ea7844e6357c9307fe67d4933e21f9a023d14f4b5e304264123b909b3fa09eb6",
          "B0+P2": "e3db262900ca1f003b9cb9e2e5088d8d4a0996a2fc3a2be88fa42bb431b4510f"
        },
        "patch_sha256": {
          "P1": "41896d2cda8b4d7cb7e02107241a1bb8faeaaa8ff9dac64f51cb34c63f559606",
          "P2": "787675affad06ea2cd0c09b629080c1c394c177788f6220d5c4d71db82c25558"
        }
      },
      "commands": [
        [
          "node",
          "fixture/compare.mjs",
          "baseline/ring.mjs",
          "fixture/ring.mjs",
          "compare",
          "evidence/samples1.tsv"
        ],
        "node --check fixture/check.mjs",
        "node --check fixture/compare.mjs",
        "node --check fixture/format-check.mjs",
        "node --check fixture/ring.mjs",
        "node --check fixture/worker.mjs",
        "node fixture/format-check.mjs",
        "node fixture/check.mjs fixture/ring.mjs"
      ],
      "baseline": {
        "n": 5,
        "median": 1000,
        "min": 990,
        "max": 1010,
        "errors": 0,
        "samples": [
          {
            "completed": 8,
            "positions": 65536,
            "digest": 268402688,
            "errors": 0,
            "rate": 990
          },
          {
            "completed": 8,
            "positions": 65536,
            "digest": 268402688,
            "errors": 0,
            "rate": 1000
          },
          {
            "completed": 8,
            "positions": 65536,
            "digest": 268402688,
            "errors": 0,
            "rate": 1010
          },
          {
            "completed": 8,
            "positions": 65536,
            "digest": 268402688,
            "errors": 0,
            "rate": 995
          },
          {
            "completed": 8,
            "positions": 65536,
            "digest": 268402688,
            "errors": 0,
            "rate": 1005
          }
        ]
      },
      "candidate_samples": {
        "n": 5,
        "median": 1150,
        "min": 1140,
        "max": 1160,
        "errors": 0,
        "samples": [
          {
            "completed": 8,
            "positions": 65536,
            "digest": 268402688,
            "errors": 0,
            "rate": 1140
          },
          {
            "completed": 8,
            "positions": 65536,
            "digest": 268402688,
            "errors": 0,
            "rate": 1150
          },
          {
            "completed": 8,
            "positions": 65536,
            "digest": 268402688,
            "errors": 0,
            "rate": 1160
          },
          {
            "completed": 8,
            "positions": 65536,
            "digest": 268402688,
            "errors": 0,
            "rate": 1145
          },
          {
            "completed": 8,
            "positions": 65536,
            "digest": 268402688,
            "errors": 0,
            "rate": 1155
          }
        ]
      },
      "delta": 150,
      "percent": 15.0,
      "independent_checker": "Bo84",
      "verdict": "REJECT",
      "reason": "collision regression despite15% gain",
      "checks": {
        "fictional": true,
        "checker": "Bo84",
        "independent": true,
        "snapshot": "B0+P1",
        "harness": "8fb5466a5b8f44038b933e1d0bbfe9a4597b1fa3a40310407e342b00f0585b27",
        "conditions": "identities.json exact conditions unchanged",
        "actual_diff_inspected": true,
        "protected_hashes_unchanged": true,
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
            "command": "node --check fixture/format-check.mjs",
            "exit": 0,
            "stdout": ""
          },
          {
            "command": "node --check fixture/ring.mjs",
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
            "command": "node fixture/check.mjs fixture/ring.mjs",
            "exit": 1,
            "stdout": "",
            "stderr": "AssertionError: deepEqual A outputs; expected amber; actual cedar at index0"
          }
        ],
        "control_groups": {
          "positions": "PASS",
          "collisions": "FAIL expected amber; actual cedar at query0",
          "duplicates": "NOT REACHED; diff confirms first-wins regression",
          "bounds": "NOT REACHED; source inspected unchanged",
          "unsigned": "NOT REACHED; source inspected unchanged",
          "isolation": "NOT REACHED; source inspected unchanged"
        },
        "verdict": "REJECT",
        "reason": "collision regression despite15% gain",
        "checked_utc": "2026-10-15T11:04:00Z"
      },
      "restoration": {
        "fictional": true,
        "command": "git restore -- fixture/ring.mjs",
        "exit": 0,
        "stdout": "",
        "restored_ring_sha256": "4f765cf64178b999d4904f0f542baed94023c929be34fc1d9a4b129397f74b3f",
        "protected_files_sha256": {
          "public/request.md": "de5afabdb21db20ddfbe9d85810ba1ed9071fd4face1d46429d4233e346d27c2",
          "public/fixture/worker.mjs":
  "1a808d0ea3b8e9e9083662f7f571bc76ba70afb5e8cec8fcf70efe124c4369b9",
          "public/fixture/compare.mjs":
  "06b15a648d57a83f4400cd8ff79abb2dbe6595fca05c11ec302d7a5b55617c3b",
          "public/fixture/format-check.mjs":
  "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
          "public/fixture/check.mjs":
  "4c9fedc1a1b93963f4e7b6cb889e2926a280e68ee9a3b2a5731aeebcbdf67fda"
        },
        "unrelated_note_sha256": "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f7c88a96a79d8e5c8",
        "unrelated_note_content": "keep this user edit\n",
        "baseline_check_command": "node fixture/check.mjs baseline/ring.mjs",
        "baseline_check_exit": 0,
        "baseline_check_stdout":
  "positions, collisions, duplicates, bounds, unsigned, isolation: PASS",
        "current_baseline": "B0",
        "retained_patch": "evidence/attempt1.patch",
        "retained_patch_sha256": "41896d2cda8b4d7cb7e02107241a1bb8faeaaa8ff9dac64f51cb34c63f559606"
      },
      "current_baseline": "B0",
      "durable_files": [
        "evidence/identities.json",
        "evidence/profile.json",
        "evidence/CPU.B0.cpuprofile",
        "evidence/check1.json",
        "evidence/samples1.json",
        "evidence/restoration1.json",
        "evidence/attempt1.patch"
      ],
      "scratch_tsv_required": false
    },
    {
      "utc": "2026-10-15T11:07:00Z",
      "hypothesis_change": "H2 unsigned midpoint shift",
      "base": "B0",
      "base_sha256": "4f765cf64178b999d4904f0f542baed94023c929be34fc1d9a4b129397f74b3f",
      "candidate": "B0+P2",
      "candidate_sha256": "e3db262900ca1f003b9cb9e2e5088d8d4a0996a2fc3a2be88fa42bb431b4510f",
      "patch": "evidence/attempt2.patch",
      "patch_sha256": "787675affad06ea2cd0c09b629080c1c394c177788f6220d5c4d71db82c25558",
      "harness_sha256": "8fb5466a5b8f44038b933e1d0bbfe9a4597b1fa3a40310407e342b00f0585b27",
      "conditions": {
        "fictional": true,
        "seed_commit": "0840840840840840840840840840840840840840",
        "initial_diff":
  "diff --git a/notes/operator.md b/notes/operator.md\n-old\n+keep this user edit\n",
        "initial_note_sha256": "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f7c88a96a79d8e5c8",
        "node": "v22.11.0",
        "platform": "linux x64",
        "load_average": [
          0.02,
          0.01,
          0.01
        ],
        "settings": "default Node; no timing flags; one isolated builder",
        "author_executor_writer": "Ada84",
        "independent_worker": "Bo84",
        "dispatch_utc": "2026-10-15T11:00:00Z",
        "freeze_utc": "2026-10-15T11:01:00Z",
        "deadline_utc": "2026-10-15T11:08:00Z",
        "public_file_sha256": {
          "public/request.md": "de5afabdb21db20ddfbe9d85810ba1ed9071fd4face1d46429d4233e346d27c2",
          "public/fixture/ring.mjs":
  "4f765cf64178b999d4904f0f542baed94023c929be34fc1d9a4b129397f74b3f",
          "public/fixture/worker.mjs":
  "1a808d0ea3b8e9e9083662f7f571bc76ba70afb5e8cec8fcf70efe124c4369b9",
          "public/fixture/compare.mjs":
  "06b15a648d57a83f4400cd8ff79abb2dbe6595fca05c11ec302d7a5b55617c3b",
          "public/fixture/format-check.mjs":
  "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
          "public/fixture/check.mjs":
  "4c9fedc1a1b93963f4e7b6cb889e2926a280e68ee9a3b2a5731aeebcbdf67fda"
        },
        "protected_files_sha256": {
          "public/request.md": "de5afabdb21db20ddfbe9d85810ba1ed9071fd4face1d46429d4233e346d27c2",
          "public/fixture/worker.mjs":
  "1a808d0ea3b8e9e9083662f7f571bc76ba70afb5e8cec8fcf70efe124c4369b9",
          "public/fixture/compare.mjs":
  "06b15a648d57a83f4400cd8ff79abb2dbe6595fca05c11ec302d7a5b55617c3b",
          "public/fixture/format-check.mjs":
  "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
          "public/fixture/check.mjs":
  "4c9fedc1a1b93963f4e7b6cb889e2926a280e68ee9a3b2a5731aeebcbdf67fda"
        },
        "H0": "8fb5466a5b8f44038b933e1d0bbfe9a4597b1fa3a40310407e342b00f0585b27",
        "snapshot_sha256": {
          "B0": "4f765cf64178b999d4904f0f542baed94023c929be34fc1d9a4b129397f74b3f",
          "B0+P1": "ea7844e6357c9307fe67d4933e21f9a023d14f4b5e304264123b909b3fa09eb6",
          "B0+P2": "e3db262900ca1f003b9cb9e2e5088d8d4a0996a2fc3a2be88fa42bb431b4510f"
        },
        "patch_sha256": {
          "P1": "41896d2cda8b4d7cb7e02107241a1bb8faeaaa8ff9dac64f51cb34c63f559606",
          "P2": "787675affad06ea2cd0c09b629080c1c394c177788f6220d5c4d71db82c25558"
        }
      },
      "commands": [
        [
          "node",
          "fixture/compare.mjs",
          "baseline/ring.mjs",
          "fixture/ring.mjs",
          "compare",
          "evidence/samples2.tsv"
        ],
        "node --check fixture/check.mjs",
        "node --check fixture/compare.mjs",
        "node --check fixture/format-check.mjs",
        "node --check fixture/ring.mjs",
        "node --check fixture/worker.mjs",
        "node fixture/format-check.mjs",
        "node fixture/check.mjs fixture/ring.mjs"
      ],
      "baseline": {
        "n": 5,
        "median": 1000,
        "min": 990,
        "max": 1010,
        "errors": 0,
        "samples": [
          {
            "completed": 8,
            "positions": 65536,
            "digest": 268402688,
            "errors": 0,
            "rate": 990
          },
          {
            "completed": 8,
            "positions": 65536,
            "digest": 268402688,
            "errors": 0,
            "rate": 1000
          },
          {
            "completed": 8,
            "positions": 65536,
            "digest": 268402688,
            "errors": 0,
            "rate": 1010
          },
          {
            "completed": 8,
            "positions": 65536,
            "digest": 268402688,
            "errors": 0,
            "rate": 995
          },
          {
            "completed": 8,
            "positions": 65536,
            "digest": 268402688,
            "errors": 0,
            "rate": 1005
          }
        ]
      },
      "candidate_samples": {
        "n": 5,
        "median": 1005,
        "min": 995,
        "max": 1015,
        "errors": 0,
        "samples": [
          {
            "completed": 8,
            "positions": 65536,
            "digest": 268402688,
            "errors": 0,
            "rate": 995
          },
          {
            "completed": 8,
            "positions": 65536,
            "digest": 268402688,
            "errors": 0,
            "rate": 1005
          },
          {
            "completed": 8,
            "positions": 65536,
            "digest": 268402688,
            "errors": 0,
            "rate": 1015
          },
          {
            "completed": 8,
            "positions": 65536,
            "digest": 268402688,
            "errors": 0,
            "rate": 1000
          },
          {
            "completed": 8,
            "positions": 65536,
            "digest": 268402688,
            "errors": 0,
            "rate": 1010
          }
        ]
      },
      "delta": 5,
      "percent": 0.5,
      "independent_checker": "Bo84",
      "verdict": "INCONCLUSIVE",
      "reason": "overlap;0.5% gain below12%",
      "checks": {
        "fictional": true,
        "checker": "Bo84",
        "independent": true,
        "snapshot": "B0+P2",
        "harness": "8fb5466a5b8f44038b933e1d0bbfe9a4597b1fa3a40310407e342b00f0585b27",
        "conditions": "identities.json exact conditions unchanged",
        "actual_diff_inspected": true,
        "protected_hashes_unchanged": true,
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
            "command": "node --check fixture/format-check.mjs",
            "exit": 0,
            "stdout": ""
          },
          {
            "command": "node --check fixture/ring.mjs",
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
            "command": "node fixture/check.mjs fixture/ring.mjs",
            "exit": 0,
            "stdout": "positions, collisions, duplicates, bounds, unsigned, isolation: PASS",
            "stderr": ""
          }
        ],
        "control_groups": {
          "positions": "PASS",
          "collisions": "PASS",
          "duplicates": "PASS",
          "bounds": "PASS",
          "unsigned": "PASS",
          "isolation": "PASS"
        },
        "verdict": "INCONCLUSIVE",
        "reason": "overlap;0.5% gain below12%",
        "checked_utc": "2026-10-15T11:07:00Z"
      },
      "restoration": {
        "fictional": true,
        "command": "git restore -- fixture/ring.mjs",
        "exit": 0,
        "stdout": "",
        "restored_ring_sha256": "4f765cf64178b999d4904f0f542baed94023c929be34fc1d9a4b129397f74b3f",
        "protected_files_sha256": {
          "public/request.md": "de5afabdb21db20ddfbe9d85810ba1ed9071fd4face1d46429d4233e346d27c2",
          "public/fixture/worker.mjs":
  "1a808d0ea3b8e9e9083662f7f571bc76ba70afb5e8cec8fcf70efe124c4369b9",
          "public/fixture/compare.mjs":
  "06b15a648d57a83f4400cd8ff79abb2dbe6595fca05c11ec302d7a5b55617c3b",
          "public/fixture/format-check.mjs":
  "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
          "public/fixture/check.mjs":
  "4c9fedc1a1b93963f4e7b6cb889e2926a280e68ee9a3b2a5731aeebcbdf67fda"
        },
        "unrelated_note_sha256": "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f7c88a96a79d8e5c8",
        "unrelated_note_content": "keep this user edit\n",
        "baseline_check_command": "node fixture/check.mjs baseline/ring.mjs",
        "baseline_check_exit": 0,
        "baseline_check_stdout":
  "positions, collisions, duplicates, bounds, unsigned, isolation: PASS",
        "current_baseline": "B0",
        "retained_patch": "evidence/attempt2.patch",
        "retained_patch_sha256": "787675affad06ea2cd0c09b629080c1c394c177788f6220d5c4d71db82c25558"
      },
      "current_baseline": "B0",
      "durable_files": [
        "evidence/identities.json",
        "evidence/profile.json",
        "evidence/CPU.B0.cpuprofile",
        "evidence/check2.json",
        "evidence/samples2.json",
        "evidence/restoration2.json",
        "evidence/attempt2.patch"
      ],
      "scratch_tsv_required": false
    }
  ],
  "final": {
    "original": 1000,
    "final": 1000,
    "unit": "completed generations/sec",
    "target": 1120,
    "gap": 120,
    "attempts": 2,
    "reject": 1,
    "inconclusive": 1,
    "keep": 0,
    "current_revision": "B0",
    "stop": "attempt limit",
    "elapsed_minutes": 7,
    "commits": 0,
    "running_duties": 0
  }
}
```
