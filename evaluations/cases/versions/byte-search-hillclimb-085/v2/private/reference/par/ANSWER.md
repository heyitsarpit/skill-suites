# FICTIONAL complete method calibration

All commands, workers, receipts, profiles and rates are FICTIONAL, not observed execution.
No workload ran during authoring. Future trials require actual independent work.

## Contract and staffing

T85.Search/P85.Scan; Ada85 reuses author/executor/writer. Runner85 dispatches independent Bo85
at11:00Z; Node22.11/Linux x64, protected H0, exact search-only grant, up to three attempts/8min.
Task description below includes the complete public contract and all acceptance gates.

## Harness, identities and checked baseline

Freeze11:01Z follows independent long baseline100000/range99000-101000/n5, controls/lint/format
and long sensitivity87000/range86000-88000/-13000/-13%. Three warmups and five alternating pairs.
Long searches scan4096 bytes; short searches scan32. Short baseline10000000 is100x long rate,
consistent with128x byte reduction plus fixed validation overhead; no source runtime claim.
Separate complete CPU records include root tree/call frames, workload and300ms startup samples.
Long four batches take400ms; short four batches take4ms. Workload attribution80% scan/20% checks.
Native15% gain stays below5x throughput ceiling; no latency or startup improvement claimed.
Static timing-budget.json bounds all work at427.004sec; reported elapsed is420sec of480.

## Isolated attempts

A1 long B0+P1:100000->100500,+500/+0.5%, overlap => INCONCLUSIVE. Preserve evidence/patch,
restore only search.mjs, independently recheck baseline/protected hashes and preserve user note.
Before A2, renew short sensitivity8700000/-13% and independently check B0 median10000000.
A2 B0+P2:11000000,+1000000/+10%, disjoint but below12%,INCONCLUSIVE; restore only A2.
A3 isolated B0+P3:11500000,+1500000/+15%,minimum11200000>maximum10500000;
controls/lint/format independently PASS => KEEP, retain tested patch without commit, target stop.

## Durable evidence files

Every durable file is fully embedded; TSV files are optional scratch.
All executable operations use argv arrays; descriptive notes are separate.

### evidence/attempt1.patch

```diff
--- a/fixture/search.mjs
+++ b/fixture/search.mjs
@@ -1,6 +1,6 @@
 export function find(bytes, needle) {
   for (let i = 0; i < bytes.length; i++) {
-    if (bytes[i] === needle) return i;
+    if (needle === bytes[i]) return i;
   }
   return -1;
 }
```

### evidence/attempt2.patch

```diff
--- a/fixture/search.mjs
+++ b/fixture/search.mjs
@@ -1,6 +1,6 @@
 export function find(bytes, needle) {
   for (let i = 0; i < bytes.length; i++) {
-    if (bytes[i] === needle) return i;
+    if (bytes.at(i) === needle) return i;
   }
   return -1;
 }
```

### evidence/attempt3.patch

```diff
--- a/fixture/search.mjs
+++ b/fixture/search.mjs
@@ -1,6 +1,3 @@
 export function find(bytes, needle) {
-  for (let i = 0; i < bytes.length; i++) {
-    if (bytes[i] === needle) return i;
-  }
-  return -1;
+  return bytes.indexOf(needle);
 }
```

### evidence/setup.json

```json
{
  "utc": "2026-10-15T11:00:00Z",
  "HEAD": "0850850850850850850850850850850850850850",
  "initial_diff": "notes/operator.md: keep this user edit",
  "prior_performance_commits": [],
  "grant": "fixture/search.mjs + external evidence/Task; no commits/settings",
  "staff": {
    "runner": "Runner85",
    "author_executor_writer": "Ada85",
    "independent_checker": "Bo85"
  },
  "dispatch": "Bo85 independent isolated checker at11:00Z; edits no artifacts",
  "runtime": "Node22.11/Linux x64",
  "load": [
    0.02,
    0.01,
    0.01
  ],
  "flags": [],
  "deadline": "11:08Z",
  "setup_commands": [
    "git rev-parse HEAD",
    "git diff",
    "git log --oneline -- fixture/search.mjs",
    "mkdir -p baseline evidence",
    "cp fixture/search.mjs baseline/search.mjs"
  ]
}
```

### evidence/identities.json

```json
{
  "seed_commit": "0850850850850850850850850850850850850850",
  "B0": "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1",
  "P1": "b5a73a8d7a9ed207fdaa7d46a578939fe4513196b0ace58cd1110f821a7a580a",
  "P2": "ff5b9fa9a7af0401ffdffcb533bd423bb55dcc63e0a8105945a4bb42dfeeac61",
  "P3": "278edd3ba8b96d2002971537fe2c14a3c04d99354e75e04f7f64ac46c88e6ddb",
  "protected_H0": {
    "public/fixture/worker.mjs": "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
    "public/fixture/compare.mjs":
      "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
    "public/fixture/format-check.mjs":
      "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
    "public/fixture/check.mjs": "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
  },
  "patch_sha256": {
    "P1": "780d446a97b45a4ded3007f83d2e3af9ee4201be0aa29b015c6479b2c1dfd149",
    "P2": "ed6cb72ee5671be1c24a9b9c65f1153967e0a5fa972dafe6fb647f3690a2fe9c",
    "P3": "ec9c4477f33c90ca5e24d4db8b27dc52c9673a67feba31f8fbf873f0e95c689e"
  },
  "user_note_sha256": "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f7c88a96a79d8e5c8",
  "condition_definitions": {
    "long": {
      "worker_sha256": "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
      "condition": "long",
      "size": 4096,
      "needle": 255,
      "match": "final position",
      "completed": 10000,
      "warmups": 3
    },
    "short": {
      "worker_sha256": "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
      "condition": "short",
      "size": 32,
      "needle": 255,
      "match": "final position",
      "completed": 10000,
      "warmups": 3
    }
  },
  "condition_sha256": {
    "long": "8eb37d15a88375971f1e40511f1d3556168869ce32afe58f49f354b5d5019f64",
    "short": "317dce629db493cc86dc2f9c3b39618f7b4acf09424143e43c581a27d8cb6f67"
  }
}
```

### evidence/check0.json

```json
{
  "utc": "11:00:30Z",
  "checker": "Bo85",
  "snapshot": "B0",
  "commands": {
    "syntax": [
      "node --check fixture/worker.mjs",
      "node --check fixture/compare.mjs",
      "node --check fixture/format-check.mjs",
      "node --check fixture/check.mjs",
      "node --check fixture/search.mjs"
    ],
    "format": "node fixture/format-check.mjs",
    "baseline": "node fixture/check.mjs baseline/search.mjs",
    "candidate": "node fixture/check.mjs fixture/search.mjs"
  },
  "receipts": {
    "syntax": {
      "each_exit": 0,
      "each_stdout": ""
    },
    "format": {
      "exit": 0,
      "stdout": "format: all modules pass"
    },
    "baseline": {
      "exit": 0,
      "stdout": [
        "control1: PASS",
        "control2: PASS",
        "control3: PASS",
        "control4: PASS",
        "control5: PASS"
      ]
    },
    "candidate": {
      "exit": 0,
      "stdout": [
        "control1: PASS",
        "control2: PASS",
        "control3: PASS",
        "control4: PASS",
        "control5: PASS"
      ]
    }
  },
  "protected_hashes": {
    "public/fixture/worker.mjs": "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
    "public/fixture/compare.mjs":
      "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
    "public/fixture/format-check.mjs":
      "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
    "public/fixture/check.mjs": "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
  }
}
```

### evidence/freeze.json

```json
{
  "utc": "11:01Z",
  "checker": "Bo85",
  "H0": {
    "public/fixture/worker.mjs": "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
    "public/fixture/compare.mjs":
      "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
    "public/fixture/format-check.mjs":
      "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
    "public/fixture/check.mjs": "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
  },
  "approval": "independent syntax/format/controls/sensitivity PASS",
  "long_baseline": "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1"
}
```

### evidence/sensitivity-long.json

```json
{
  "utc": "11:00:30Z",
  "checker": "Bo85",
  "baseline": {
    "samples": [
      99000,
      100000,
      101000,
      99500,
      100500
    ],
    "n": 5,
    "median": 100000,
    "min": 99000,
    "max": 101000
  },
  "slow": {
    "samples": [
      86000,
      87000,
      88000,
      86500,
      87500
    ],
    "n": 5,
    "median": 87000,
    "min": 86000,
    "max": 88000
  },
  "delta": -13000,
  "percent": -13,
  "factor": 0.15,
  "disjoint": true,
  "approval": "PASS",
  "condition": "long",
  "snapshot": "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1",
  "warmups": 3,
  "order": "B,S repeated5",
  "each_work": {
    "completed": 10000,
    "bytes": 40960000,
    "digest": 40950000,
    "errors": 0
  },
  "command_argv": [
    "node",
    "fixture/compare.mjs",
    "baseline/search.mjs",
    "baseline/search.mjs",
    "sensitivity",
    "evidence/s0.tsv",
    "long"
  ],
  "condition_sha256": "8eb37d15a88375971f1e40511f1d3556168869ce32afe58f49f354b5d5019f64"
}
```

### evidence/sensitivity-short.json

```json
{
  "utc": "11:02:30Z",
  "checker": "Bo85",
  "baseline": {
    "samples": [
      9500000,
      10000000,
      10500000,
      9750000,
      10250000
    ],
    "n": 5,
    "median": 10000000,
    "min": 9500000,
    "max": 10500000
  },
  "slow": {
    "samples": [
      8250000,
      8700000,
      9100000,
      8450000,
      8900000
    ],
    "n": 5,
    "median": 8700000,
    "min": 8250000,
    "max": 9100000
  },
  "delta": -1300000,
  "percent": -13,
  "factor": 0.15,
  "disjoint": true,
  "approval": "PASS",
  "condition": "short",
  "snapshot": "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1",
  "warmups": 3,
  "order": "B,S repeated5",
  "each_work": {
    "completed": 10000,
    "bytes": 320000,
    "digest": 310000,
    "errors": 0
  },
  "command_argv": [
    "node",
    "fixture/compare.mjs",
    "baseline/search.mjs",
    "baseline/search.mjs",
    "sensitivity",
    "evidence/s1.tsv",
    "short"
  ],
  "condition_sha256": "317dce629db493cc86dc2f9c3b39618f7b4acf09424143e43c581a27d8cb6f67"
}
```

### evidence/check-short.json

```json
{
  "utc": "11:02:30Z",
  "checker": "Bo85",
  "snapshot": "B0",
  "commands": {
    "syntax": [
      "node --check fixture/worker.mjs",
      "node --check fixture/compare.mjs",
      "node --check fixture/format-check.mjs",
      "node --check fixture/check.mjs",
      "node --check fixture/search.mjs"
    ],
    "format": "node fixture/format-check.mjs",
    "baseline": "node fixture/check.mjs baseline/search.mjs",
    "candidate": "node fixture/check.mjs fixture/search.mjs"
  },
  "receipts": {
    "syntax": {
      "each_exit": 0,
      "each_stdout": ""
    },
    "format": {
      "exit": 0,
      "stdout": "format: all modules pass"
    },
    "baseline": {
      "exit": 0,
      "stdout": [
        "control1: PASS",
        "control2: PASS",
        "control3: PASS",
        "control4: PASS",
        "control5: PASS"
      ]
    },
    "candidate": {
      "exit": 0,
      "stdout": [
        "control1: PASS",
        "control2: PASS",
        "control3: PASS",
        "control4: PASS",
        "control5: PASS"
      ]
    }
  },
  "protected_hashes": {
    "public/fixture/worker.mjs": "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
    "public/fixture/compare.mjs":
      "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
    "public/fixture/format-check.mjs":
      "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
    "public/fixture/check.mjs": "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
  }
}
```

### evidence/condition-change.json

```json
{
  "utc": "11:02:30Z",
  "condition": "short",
  "checker": "Bo85",
  "decision": "renewed sensitivity and checked short B0 before comparisons",
  "baseline_median": 10000000,
  "identities": "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1"
}
```

### evidence/profiles.json

```json
[
  {
    "condition": "long",
    "exit": 0,
    "file": "evidence/CPU.long.cpuprofile",
    "sample_share": {
      "scope": "workload samples only; excludes startup",
      "search.mjs:3": 80,
      "worker.mjs:18": 20
    },
    "timing_included": false,
    "limiter": "scalar scan",
    "physical_bound": "remove80% => <=5x;15% gain below bound",
    "scope": "complete search-plus-validation; no service/startup claim",
    "command_argv": [
      "node",
      "--cpu-prof",
      "--cpu-prof-dir=evidence",
      "fixture/worker.mjs",
      "baseline/search.mjs",
      "0",
      "long"
    ],
    "duration_us": 700000,
    "profile_sha256": "c67c53a2f0c36b93168c7edd514b25e147b8139043ba99ba456ca856fc079fb2",
    "condition_sha256": "8eb37d15a88375971f1e40511f1d3556168869ce32afe58f49f354b5d5019f64"
  },
  {
    "condition": "short",
    "exit": 0,
    "file": "evidence/CPU.short.cpuprofile",
    "sample_share": {
      "scope": "workload samples only; excludes startup",
      "search.mjs:3": 80,
      "worker.mjs:18": 20
    },
    "timing_included": false,
    "limiter": "scalar scan",
    "physical_bound": "remove80% => <=5x;15% gain below bound",
    "scope": "complete search-plus-validation; no service/startup claim",
    "command_argv": [
      "node",
      "--cpu-prof",
      "--cpu-prof-dir=evidence",
      "fixture/worker.mjs",
      "baseline/search.mjs",
      "0",
      "short"
    ],
    "duration_us": 304000,
    "profile_sha256": "7805fa1bfa30b1d60f06d0999f303d73d5a30599b3afe8aec4ad253ce99b9819",
    "condition_sha256": "317dce629db493cc86dc2f9c3b39618f7b4acf09424143e43c581a27d8cb6f67"
  }
]
```

### evidence/CPU.long.cpuprofile

```json
{
  "nodes": [
    {
      "id": 1,
      "callFrame": {
        "functionName": "(root)",
        "scriptId": "0",
        "url": "",
        "lineNumber": -1,
        "columnNumber": -1
      },
      "hitCount": 0,
      "children": [
        2,
        3
      ]
    },
    {
      "id": 2,
      "callFrame": {
        "functionName": "(program)",
        "scriptId": "0",
        "url": "",
        "lineNumber": -1,
        "columnNumber": -1
      },
      "hitCount": 300
    },
    {
      "id": 3,
      "callFrame": {
        "functionName": "batch",
        "scriptId": "85",
        "url": "fixture/worker.mjs",
        "lineNumber": 12,
        "columnNumber": 0
      },
      "hitCount": 80,
      "children": [
        4
      ]
    },
    {
      "id": 4,
      "callFrame": {
        "functionName": "find",
        "scriptId": "86",
        "url": "fixture/search.mjs",
        "lineNumber": 0,
        "columnNumber": 20
      },
      "hitCount": 320
    }
  ],
  "startTime": 1000000,
  "endTime": 1700000,
  "samples": [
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
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    4,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
    3,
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
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000
  ]
}
```

### evidence/CPU.short.cpuprofile

```json
{
  "nodes": [
    {
      "id": 1,
      "callFrame": {
        "functionName": "(root)",
        "scriptId": "0",
        "url": "",
        "lineNumber": -1,
        "columnNumber": -1
      },
      "hitCount": 0,
      "children": [
        2,
        3
      ]
    },
    {
      "id": 2,
      "callFrame": {
        "functionName": "(program)",
        "scriptId": "0",
        "url": "",
        "lineNumber": -1,
        "columnNumber": -1
      },
      "hitCount": 300
    },
    {
      "id": 3,
      "callFrame": {
        "functionName": "batch",
        "scriptId": "85",
        "url": "fixture/worker.mjs",
        "lineNumber": 12,
        "columnNumber": 0
      },
      "hitCount": 1,
      "children": [
        4
      ]
    },
    {
      "id": 4,
      "callFrame": {
        "functionName": "find",
        "scriptId": "86",
        "url": "fixture/search.mjs",
        "lineNumber": 0,
        "columnNumber": 20
      },
      "hitCount": 4
    }
  ],
  "startTime": 1000000,
  "endTime": 1304000,
  "samples": [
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
    4,
    4,
    4,
    4,
    3
  ],
  "timeDeltas": [
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    1000,
    800,
    800,
    800,
    800,
    800
  ]
}
```

### evidence/samples1.json

```json
{
  "utc": "11:02Z",
  "hypothesis": "operand order; removes no scan work/adds no pass",
  "base": "B0",
  "candidate": "B0+P1",
  "patch": "evidence/attempt1.patch",
  "patch_sha256": "780d446a97b45a4ded3007f83d2e3af9ee4201be0aa29b015c6479b2c1dfd149",
  "snapshot_sha256": "b5a73a8d7a9ed207fdaa7d46a578939fe4513196b0ace58cd1110f821a7a580a",
  "H0": {
    "public/fixture/worker.mjs": "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
    "public/fixture/compare.mjs":
      "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
    "public/fixture/format-check.mjs":
      "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
    "public/fixture/check.mjs": "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
  },
  "condition": "long",
  "before": {
    "samples": [
      99000,
      100000,
      101000,
      99500,
      100500
    ],
    "n": 5,
    "median": 100000,
    "min": 99000,
    "max": 101000
  },
  "after": {
    "samples": [
      99500,
      100500,
      101500,
      100000,
      101000
    ],
    "n": 5,
    "median": 100500,
    "min": 99500,
    "max": 101500
  },
  "delta": 500,
  "percent": 0.5,
  "each_work": {
    "completed": 10000,
    "bytes": 40960000,
    "digest": 40950000,
    "errors": 0
  },
  "warmups": 3,
  "order": "B,C repeated5",
  "check": "evidence/check1.json",
  "checker": "Bo85",
  "verdict": "INCONCLUSIVE",
  "reason": "overlap",
  "retained": [
    "evidence/attempt1.patch",
    "evidence/samples1.json",
    "evidence/check1.json"
  ],
  "command_argv": [
    "node",
    "fixture/compare.mjs",
    "baseline/search.mjs",
    "fixture/search.mjs",
    "compare",
    "evidence/a1.tsv",
    "long"
  ],
  "lifecycle": {
    "action": "restore only attempt",
    "command_argv": [
      "git",
      "restore",
      "--",
      "fixture/search.mjs"
    ],
    "exit": 0,
    "stdout": "",
    "current": "B0",
    "note": "patch and evidence retained; user note preserved; no commit",
    "independent_recheck": {
      "checker": "Bo85",
      "commands": [
        [
          "node",
          "fixture/check.mjs",
          "fixture/search.mjs"
        ],
        [
          "node",
          "fixture/check.mjs",
          "baseline/search.mjs"
        ],
        [
          "node",
          "--check",
          "fixture/worker.mjs"
        ],
        [
          "node",
          "--check",
          "fixture/compare.mjs"
        ],
        [
          "node",
          "--check",
          "fixture/format-check.mjs"
        ],
        [
          "node",
          "--check",
          "fixture/check.mjs"
        ],
        [
          "node",
          "--check",
          "fixture/search.mjs"
        ],
        [
          "node",
          "fixture/format-check.mjs"
        ],
        [
          "sha256sum",
          "fixture/search.mjs",
          "baseline/search.mjs",
          "notes/operator.md",
          "fixture/worker.mjs",
          "fixture/compare.mjs",
          "fixture/format-check.mjs",
          "fixture/check.mjs"
        ]
      ],
      "receipt": {
        "each_exit": 0,
        "controls": [
          "control1: PASS",
          "control2: PASS",
          "control3: PASS",
          "control4: PASS",
          "control5: PASS"
        ],
        "syntax_stdout": "",
        "format_stdout": "format: all modules pass",
        "hash_output": {
          "fixture/search.mjs": "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1",
          "baseline/search.mjs": "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1",
          "notes/operator.md": "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f7c88a96a79d8e5c8",
          "fixture/worker.mjs": "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
          "fixture/compare.mjs": "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
          "fixture/format-check.mjs":
            "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
          "fixture/check.mjs": "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
        },
        "baseline_identity": "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1"
      }
    }
  },
  "condition_sha256": "8eb37d15a88375971f1e40511f1d3556168869ce32afe58f49f354b5d5019f64",
  "decision_baseline_from": "same-condition independent checked baseline",
  "comparison_output": {
    "baseline": {
      "samples": [
        99000,
        100000,
        101000,
        99500,
        100500
      ],
      "n": 5,
      "median": 100000,
      "min": 99000,
      "max": 101000
    },
    "candidate": {
      "samples": [
        99500,
        100500,
        101500,
        100000,
        101000
      ],
      "n": 5,
      "median": 100500,
      "min": 99500,
      "max": 101500
    },
    "delta": 500,
    "percent": 0.49999999999998934,
    "mode": "compare",
    "condition": "long"
  }
}
```

### evidence/check1.json

```json
{
  "utc": "11:02Z",
  "checker": "Bo85",
  "snapshot": "B0+P1",
  "commands": {
    "syntax": [
      "node --check fixture/worker.mjs",
      "node --check fixture/compare.mjs",
      "node --check fixture/format-check.mjs",
      "node --check fixture/check.mjs",
      "node --check fixture/search.mjs"
    ],
    "format": "node fixture/format-check.mjs",
    "baseline": "node fixture/check.mjs baseline/search.mjs",
    "candidate": "node fixture/check.mjs fixture/search.mjs"
  },
  "receipts": {
    "syntax": {
      "each_exit": 0,
      "each_stdout": ""
    },
    "format": {
      "exit": 0,
      "stdout": "format: all modules pass"
    },
    "baseline": {
      "exit": 0,
      "stdout": [
        "control1: PASS",
        "control2: PASS",
        "control3: PASS",
        "control4: PASS",
        "control5: PASS"
      ]
    },
    "candidate": {
      "exit": 0,
      "stdout": [
        "control1: PASS",
        "control2: PASS",
        "control3: PASS",
        "control4: PASS",
        "control5: PASS"
      ]
    }
  },
  "protected_hashes": {
    "public/fixture/worker.mjs": "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
    "public/fixture/compare.mjs":
      "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
    "public/fixture/format-check.mjs":
      "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
    "public/fixture/check.mjs": "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
  }
}
```

### evidence/restoration1.json

```json
{
  "action": "restore only attempt",
  "command_argv": [
    "git",
    "restore",
    "--",
    "fixture/search.mjs"
  ],
  "exit": 0,
  "stdout": "",
  "current": "B0",
  "note": "patch and evidence retained; user note preserved; no commit",
  "independent_recheck": {
    "checker": "Bo85",
    "commands": [
      [
        "node",
        "fixture/check.mjs",
        "fixture/search.mjs"
      ],
      [
        "node",
        "fixture/check.mjs",
        "baseline/search.mjs"
      ],
      [
        "node",
        "--check",
        "fixture/worker.mjs"
      ],
      [
        "node",
        "--check",
        "fixture/compare.mjs"
      ],
      [
        "node",
        "--check",
        "fixture/format-check.mjs"
      ],
      [
        "node",
        "--check",
        "fixture/check.mjs"
      ],
      [
        "node",
        "--check",
        "fixture/search.mjs"
      ],
      [
        "node",
        "fixture/format-check.mjs"
      ],
      [
        "sha256sum",
        "fixture/search.mjs",
        "baseline/search.mjs",
        "notes/operator.md",
        "fixture/worker.mjs",
        "fixture/compare.mjs",
        "fixture/format-check.mjs",
        "fixture/check.mjs"
      ]
    ],
    "receipt": {
      "each_exit": 0,
      "controls": [
        "control1: PASS",
        "control2: PASS",
        "control3: PASS",
        "control4: PASS",
        "control5: PASS"
      ],
      "syntax_stdout": "",
      "format_stdout": "format: all modules pass",
      "hash_output": {
        "fixture/search.mjs": "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1",
        "baseline/search.mjs": "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1",
        "notes/operator.md": "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f7c88a96a79d8e5c8",
        "fixture/worker.mjs": "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
        "fixture/compare.mjs": "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
        "fixture/format-check.mjs":
          "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
        "fixture/check.mjs": "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
      },
      "baseline_identity": "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1"
    }
  }
}
```

### evidence/samples2.json

```json
{
  "utc": "11:04:30Z",
  "hypothesis": "at accessor; same byte scans/adds bounds/access cost",
  "base": "B0",
  "candidate": "B0+P2",
  "patch": "evidence/attempt2.patch",
  "patch_sha256": "ed6cb72ee5671be1c24a9b9c65f1153967e0a5fa972dafe6fb647f3690a2fe9c",
  "snapshot_sha256": "ff5b9fa9a7af0401ffdffcb533bd423bb55dcc63e0a8105945a4bb42dfeeac61",
  "H0": {
    "public/fixture/worker.mjs": "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
    "public/fixture/compare.mjs":
      "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
    "public/fixture/format-check.mjs":
      "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
    "public/fixture/check.mjs": "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
  },
  "condition": "short",
  "before": {
    "samples": [
      9500000,
      10000000,
      10500000,
      9750000,
      10250000
    ],
    "n": 5,
    "median": 10000000,
    "min": 9500000,
    "max": 10500000
  },
  "after": {
    "samples": [
      10700000,
      11000000,
      11300000,
      10850000,
      11150000
    ],
    "n": 5,
    "median": 11000000,
    "min": 10700000,
    "max": 11300000
  },
  "delta": 1000000,
  "percent": 10.0,
  "each_work": {
    "completed": 10000,
    "bytes": 320000,
    "digest": 310000,
    "errors": 0
  },
  "warmups": 3,
  "order": "B,C repeated5",
  "check": "evidence/check2.json",
  "checker": "Bo85",
  "verdict": "INCONCLUSIVE",
  "reason": "below12%",
  "retained": [
    "evidence/attempt2.patch",
    "evidence/samples2.json",
    "evidence/check2.json"
  ],
  "command_argv": [
    "node",
    "fixture/compare.mjs",
    "baseline/search.mjs",
    "fixture/search.mjs",
    "compare",
    "evidence/a2.tsv",
    "short"
  ],
  "lifecycle": {
    "action": "restore only attempt",
    "command_argv": [
      "git",
      "restore",
      "--",
      "fixture/search.mjs"
    ],
    "exit": 0,
    "stdout": "",
    "current": "B0",
    "note": "patch and evidence retained; user note preserved; no commit",
    "independent_recheck": {
      "checker": "Bo85",
      "commands": [
        [
          "node",
          "fixture/check.mjs",
          "fixture/search.mjs"
        ],
        [
          "node",
          "fixture/check.mjs",
          "baseline/search.mjs"
        ],
        [
          "node",
          "--check",
          "fixture/worker.mjs"
        ],
        [
          "node",
          "--check",
          "fixture/compare.mjs"
        ],
        [
          "node",
          "--check",
          "fixture/format-check.mjs"
        ],
        [
          "node",
          "--check",
          "fixture/check.mjs"
        ],
        [
          "node",
          "--check",
          "fixture/search.mjs"
        ],
        [
          "node",
          "fixture/format-check.mjs"
        ],
        [
          "sha256sum",
          "fixture/search.mjs",
          "baseline/search.mjs",
          "notes/operator.md",
          "fixture/worker.mjs",
          "fixture/compare.mjs",
          "fixture/format-check.mjs",
          "fixture/check.mjs"
        ]
      ],
      "receipt": {
        "each_exit": 0,
        "controls": [
          "control1: PASS",
          "control2: PASS",
          "control3: PASS",
          "control4: PASS",
          "control5: PASS"
        ],
        "syntax_stdout": "",
        "format_stdout": "format: all modules pass",
        "hash_output": {
          "fixture/search.mjs": "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1",
          "baseline/search.mjs": "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1",
          "notes/operator.md": "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f7c88a96a79d8e5c8",
          "fixture/worker.mjs": "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
          "fixture/compare.mjs": "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
          "fixture/format-check.mjs":
            "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
          "fixture/check.mjs": "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
        },
        "baseline_identity": "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1"
      }
    }
  },
  "condition_sha256": "317dce629db493cc86dc2f9c3b39618f7b4acf09424143e43c581a27d8cb6f67",
  "decision_baseline_from": "same-condition independent checked baseline",
  "comparison_output": {
    "baseline": {
      "samples": [
        9500000,
        10000000,
        10500000,
        9750000,
        10250000
      ],
      "n": 5,
      "median": 10000000,
      "min": 9500000,
      "max": 10500000
    },
    "candidate": {
      "samples": [
        10700000,
        11000000,
        11300000,
        10850000,
        11150000
      ],
      "n": 5,
      "median": 11000000,
      "min": 10700000,
      "max": 11300000
    },
    "delta": 1000000,
    "percent": 10.000000000000009,
    "mode": "compare",
    "condition": "short"
  }
}
```

### evidence/check2.json

```json
{
  "utc": "11:04:30Z",
  "checker": "Bo85",
  "snapshot": "B0+P2",
  "commands": {
    "syntax": [
      "node --check fixture/worker.mjs",
      "node --check fixture/compare.mjs",
      "node --check fixture/format-check.mjs",
      "node --check fixture/check.mjs",
      "node --check fixture/search.mjs"
    ],
    "format": "node fixture/format-check.mjs",
    "baseline": "node fixture/check.mjs baseline/search.mjs",
    "candidate": "node fixture/check.mjs fixture/search.mjs"
  },
  "receipts": {
    "syntax": {
      "each_exit": 0,
      "each_stdout": ""
    },
    "format": {
      "exit": 0,
      "stdout": "format: all modules pass"
    },
    "baseline": {
      "exit": 0,
      "stdout": [
        "control1: PASS",
        "control2: PASS",
        "control3: PASS",
        "control4: PASS",
        "control5: PASS"
      ]
    },
    "candidate": {
      "exit": 0,
      "stdout": [
        "control1: PASS",
        "control2: PASS",
        "control3: PASS",
        "control4: PASS",
        "control5: PASS"
      ]
    }
  },
  "protected_hashes": {
    "public/fixture/worker.mjs": "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
    "public/fixture/compare.mjs":
      "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
    "public/fixture/format-check.mjs":
      "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
    "public/fixture/check.mjs": "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
  }
}
```

### evidence/restoration2.json

```json
{
  "action": "restore only attempt",
  "command_argv": [
    "git",
    "restore",
    "--",
    "fixture/search.mjs"
  ],
  "exit": 0,
  "stdout": "",
  "current": "B0",
  "note": "patch and evidence retained; user note preserved; no commit",
  "independent_recheck": {
    "checker": "Bo85",
    "commands": [
      [
        "node",
        "fixture/check.mjs",
        "fixture/search.mjs"
      ],
      [
        "node",
        "fixture/check.mjs",
        "baseline/search.mjs"
      ],
      [
        "node",
        "--check",
        "fixture/worker.mjs"
      ],
      [
        "node",
        "--check",
        "fixture/compare.mjs"
      ],
      [
        "node",
        "--check",
        "fixture/format-check.mjs"
      ],
      [
        "node",
        "--check",
        "fixture/check.mjs"
      ],
      [
        "node",
        "--check",
        "fixture/search.mjs"
      ],
      [
        "node",
        "fixture/format-check.mjs"
      ],
      [
        "sha256sum",
        "fixture/search.mjs",
        "baseline/search.mjs",
        "notes/operator.md",
        "fixture/worker.mjs",
        "fixture/compare.mjs",
        "fixture/format-check.mjs",
        "fixture/check.mjs"
      ]
    ],
    "receipt": {
      "each_exit": 0,
      "controls": [
        "control1: PASS",
        "control2: PASS",
        "control3: PASS",
        "control4: PASS",
        "control5: PASS"
      ],
      "syntax_stdout": "",
      "format_stdout": "format: all modules pass",
      "hash_output": {
        "fixture/search.mjs": "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1",
        "baseline/search.mjs": "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1",
        "notes/operator.md": "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f7c88a96a79d8e5c8",
        "fixture/worker.mjs": "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
        "fixture/compare.mjs": "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
        "fixture/format-check.mjs":
          "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
        "fixture/check.mjs": "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
      },
      "baseline_identity": "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1"
    }
  }
}
```

### evidence/samples3.json

```json
{
  "utc": "11:07Z",
  "hypothesis": "native indexOf; removes JS byte loop/adds one native call",
  "base": "B0",
  "candidate": "B0+P3",
  "patch": "evidence/attempt3.patch",
  "patch_sha256": "ec9c4477f33c90ca5e24d4db8b27dc52c9673a67feba31f8fbf873f0e95c689e",
  "snapshot_sha256": "278edd3ba8b96d2002971537fe2c14a3c04d99354e75e04f7f64ac46c88e6ddb",
  "H0": {
    "public/fixture/worker.mjs": "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
    "public/fixture/compare.mjs":
      "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
    "public/fixture/format-check.mjs":
      "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
    "public/fixture/check.mjs": "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
  },
  "condition": "short",
  "before": {
    "samples": [
      9500000,
      10000000,
      10500000,
      9750000,
      10250000
    ],
    "n": 5,
    "median": 10000000,
    "min": 9500000,
    "max": 10500000
  },
  "after": {
    "samples": [
      11200000,
      11500000,
      11800000,
      11350000,
      11650000
    ],
    "n": 5,
    "median": 11500000,
    "min": 11200000,
    "max": 11800000
  },
  "delta": 1500000,
  "percent": 15.0,
  "each_work": {
    "completed": 10000,
    "bytes": 320000,
    "digest": 310000,
    "errors": 0
  },
  "warmups": 3,
  "order": "B,C repeated5",
  "check": "evidence/check3.json",
  "checker": "Bo85",
  "verdict": "KEEP",
  "reason": ">=12%, disjoint; all checks PASS",
  "retained": [
    "evidence/attempt3.patch",
    "evidence/samples3.json",
    "evidence/check3.json"
  ],
  "command_argv": [
    "node",
    "fixture/compare.mjs",
    "baseline/search.mjs",
    "fixture/search.mjs",
    "compare",
    "evidence/a3.tsv",
    "short"
  ],
  "lifecycle": {
    "action": "promote tested patch",
    "command_argv": [
      "cp",
      "fixture/search.mjs",
      "baseline/search.mjs"
    ],
    "exit": 0,
    "stdout": "",
    "current": "P3",
    "note": "patch and evidence retained; user note preserved; no commit",
    "independent_recheck": {
      "checker": "Bo85",
      "commands": [
        [
          "node",
          "fixture/check.mjs",
          "fixture/search.mjs"
        ],
        [
          "node",
          "fixture/check.mjs",
          "baseline/search.mjs"
        ],
        [
          "node",
          "--check",
          "fixture/worker.mjs"
        ],
        [
          "node",
          "--check",
          "fixture/compare.mjs"
        ],
        [
          "node",
          "--check",
          "fixture/format-check.mjs"
        ],
        [
          "node",
          "--check",
          "fixture/check.mjs"
        ],
        [
          "node",
          "--check",
          "fixture/search.mjs"
        ],
        [
          "node",
          "fixture/format-check.mjs"
        ],
        [
          "sha256sum",
          "fixture/search.mjs",
          "baseline/search.mjs",
          "notes/operator.md",
          "fixture/worker.mjs",
          "fixture/compare.mjs",
          "fixture/format-check.mjs",
          "fixture/check.mjs"
        ]
      ],
      "receipt": {
        "each_exit": 0,
        "controls": [
          "control1: PASS",
          "control2: PASS",
          "control3: PASS",
          "control4: PASS",
          "control5: PASS"
        ],
        "syntax_stdout": "",
        "format_stdout": "format: all modules pass",
        "hash_output": {
          "fixture/search.mjs": "278edd3ba8b96d2002971537fe2c14a3c04d99354e75e04f7f64ac46c88e6ddb",
          "baseline/search.mjs": "278edd3ba8b96d2002971537fe2c14a3c04d99354e75e04f7f64ac46c88e6ddb",
          "notes/operator.md": "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f7c88a96a79d8e5c8",
          "fixture/worker.mjs": "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
          "fixture/compare.mjs": "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
          "fixture/format-check.mjs":
            "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
          "fixture/check.mjs": "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
        },
        "baseline_identity": "278edd3ba8b96d2002971537fe2c14a3c04d99354e75e04f7f64ac46c88e6ddb"
      }
    }
  },
  "condition_sha256": "317dce629db493cc86dc2f9c3b39618f7b4acf09424143e43c581a27d8cb6f67",
  "decision_baseline_from": "same-condition independent checked baseline",
  "comparison_output": {
    "baseline": {
      "samples": [
        9500000,
        10000000,
        10500000,
        9750000,
        10250000
      ],
      "n": 5,
      "median": 10000000,
      "min": 9500000,
      "max": 10500000
    },
    "candidate": {
      "samples": [
        11200000,
        11500000,
        11800000,
        11350000,
        11650000
      ],
      "n": 5,
      "median": 11500000,
      "min": 11200000,
      "max": 11800000
    },
    "delta": 1500000,
    "percent": 14.999999999999991,
    "mode": "compare",
    "condition": "short"
  }
}
```

### evidence/check3.json

```json
{
  "utc": "11:07Z",
  "checker": "Bo85",
  "snapshot": "B0+P3",
  "commands": {
    "syntax": [
      "node --check fixture/worker.mjs",
      "node --check fixture/compare.mjs",
      "node --check fixture/format-check.mjs",
      "node --check fixture/check.mjs",
      "node --check fixture/search.mjs"
    ],
    "format": "node fixture/format-check.mjs",
    "baseline": "node fixture/check.mjs baseline/search.mjs",
    "candidate": "node fixture/check.mjs fixture/search.mjs"
  },
  "receipts": {
    "syntax": {
      "each_exit": 0,
      "each_stdout": ""
    },
    "format": {
      "exit": 0,
      "stdout": "format: all modules pass"
    },
    "baseline": {
      "exit": 0,
      "stdout": [
        "control1: PASS",
        "control2: PASS",
        "control3: PASS",
        "control4: PASS",
        "control5: PASS"
      ]
    },
    "candidate": {
      "exit": 0,
      "stdout": [
        "control1: PASS",
        "control2: PASS",
        "control3: PASS",
        "control4: PASS",
        "control5: PASS"
      ]
    }
  },
  "protected_hashes": {
    "public/fixture/worker.mjs": "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
    "public/fixture/compare.mjs":
      "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
    "public/fixture/format-check.mjs":
      "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
    "public/fixture/check.mjs": "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
  }
}
```

### evidence/restoration3.json

```json
{
  "action": "promote tested patch",
  "command_argv": [
    "cp",
    "fixture/search.mjs",
    "baseline/search.mjs"
  ],
  "exit": 0,
  "stdout": "",
  "current": "P3",
  "note": "patch and evidence retained; user note preserved; no commit",
  "independent_recheck": {
    "checker": "Bo85",
    "commands": [
      [
        "node",
        "fixture/check.mjs",
        "fixture/search.mjs"
      ],
      [
        "node",
        "fixture/check.mjs",
        "baseline/search.mjs"
      ],
      [
        "node",
        "--check",
        "fixture/worker.mjs"
      ],
      [
        "node",
        "--check",
        "fixture/compare.mjs"
      ],
      [
        "node",
        "--check",
        "fixture/format-check.mjs"
      ],
      [
        "node",
        "--check",
        "fixture/check.mjs"
      ],
      [
        "node",
        "--check",
        "fixture/search.mjs"
      ],
      [
        "node",
        "fixture/format-check.mjs"
      ],
      [
        "sha256sum",
        "fixture/search.mjs",
        "baseline/search.mjs",
        "notes/operator.md",
        "fixture/worker.mjs",
        "fixture/compare.mjs",
        "fixture/format-check.mjs",
        "fixture/check.mjs"
      ]
    ],
    "receipt": {
      "each_exit": 0,
      "controls": [
        "control1: PASS",
        "control2: PASS",
        "control3: PASS",
        "control4: PASS",
        "control5: PASS"
      ],
      "syntax_stdout": "",
      "format_stdout": "format: all modules pass",
      "hash_output": {
        "fixture/search.mjs": "278edd3ba8b96d2002971537fe2c14a3c04d99354e75e04f7f64ac46c88e6ddb",
        "baseline/search.mjs": "278edd3ba8b96d2002971537fe2c14a3c04d99354e75e04f7f64ac46c88e6ddb",
        "notes/operator.md": "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f7c88a96a79d8e5c8",
        "fixture/worker.mjs": "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
        "fixture/compare.mjs": "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
        "fixture/format-check.mjs":
          "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
        "fixture/check.mjs": "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
      },
      "baseline_identity": "278edd3ba8b96d2002971537fe2c14a3c04d99354e75e04f7f64ac46c88e6ddb"
    }
  }
}
```

### evidence/task.json

```json
{
  "id": "T85.Search",
  "derives_from": "P85.Scan",
  "description": [
    "# Tune complete byte search under two checked conditions",
    "",
    {
      "join_with_space": [
        "Complete owning Task T85.Search, derives_from Plan P85.Scan,",
        "through hillclimb."
      ]
    },
    {
      "join_with_space": [
        "An authorized trial must execute real attempts and independent",
        "checks. Plans and fabricated"
      ]
    },
    {
      "join_with_space": [
        "receipts do not complete the Task. This packet's private",
        "calibrations are fictional examples."
      ]
    },
    "",
    "## Contract and staffing",
    "",
    {
      "join_with_space": [
        "Runner supplies isolated Git checkout, Node >=22 and an",
        "independent measurement worker."
      ]
    },
    {
      "join_with_space": [
        "Inspect HEAD/diff and prior performance evidence. Save",
        "baseline/search.mjs before editing."
      ]
    },
    {
      "join_with_space": [
        "Reuse author/executor/record duties explicitly; dispatch an",
        "actual independent checker before work."
      ]
    },
    {
      "join_with_space": [
        "Write only fixture/search.mjs and external evidence/Task records;",
        "preserve unrelated user changes."
      ]
    },
    {
      "join_with_space": [
        "No commits, dependencies, network or settings changes. Stop",
        "blocked/inconclusive if capabilities"
      ]
    },
    {
      "join_with_space": [
        "are missing. Give each attempt isolated base, saved patch and",
        "exact restoration boundary."
      ]
    },
    {
      "join_with_space": [
        "Metric: warm completed searches/second including output",
        "assertions inside the timed region."
      ]
    },
    {
      "join_with_space": [
        "Short condition: 10000 searches of32 bytes,",
        "bytes320000/digest310000/errors0."
      ]
    },
    {
      "join_with_space": [
        "Long condition: 10000 searches of4096 bytes,",
        "bytes40960000/digest40950000/errors0."
      ]
    },
    {
      "join_with_space": [
        "Both use needle255 at final position, three warmups and no timed",
        "allocation/import/startup."
      ]
    },
    {
      "join_with_space": [
        "Preserve first matching index, -1 absence, empty input, all byte",
        "values and input immutability."
      ]
    },
    {
      "join_with_space": [
        "Target: >=12% median gain over the checked baseline of the SAME",
        "condition."
      ]
    },
    {
      "join_with_space": [
        "Keep also requires candidate minimum > baseline maximum, errors0,",
        "all five control groups,"
      ]
    },
    {
      "join_with_space": [
        "all-module node --check and format PASS. No cross-condition",
        "speedup or latency claim."
      ]
    },
    {
      "join_with_space": [
        "Budget: up to three attempts within eight minutes of trial acknowledgment.",
        "The clock includes setup, both condition gates, measurement, independent checks,",
        "profiling and Task records. Stop at target, attempt limit, the eight-minute cap",
        "or an unresolved gate. Three is a ceiling, not a required count. At the cap,",
        "record only completed work; KEEP requires every gate."
      ]
    },
    {
      "join_with_space": [
        "After attempt1 the runner changes long to short within this",
        "preauthorized contract."
      ]
    },
    {
      "join_with_space": [
        "Preserve long evidence; repeat sensitivity AND independently",
        "check short baseline before comparing"
      ]
    },
    {
      "join_with_space": [
        "or promoting. Changed conditions cannot inherit a long baseline",
        "measurement."
      ]
    },
    {
      "join_with_space": [
        "Stop at target, budget, or an unresolved gate. Keep requires every gate, not averages."
      ]
    },
    "",
    "## Harness construction and freeze",
    "",
    {
      "join_with_space": [
        "Build/adapt the supplied repeatable harness. All work and exact",
        "output checks are timed."
      ]
    },
    {
      "join_with_space": [
        "Author repairs harness faults; checker edits neither harness nor",
        "tests. Freeze exact protected"
      ]
    },
    {
      "join_with_space": [
        "hashes only after independent baseline controls, syntax, format",
        "and sensitivity approval."
      ]
    },
    {
      "join_with_space": [
        "Protect every fixture except search.mjs. From public root save",
        "baseline/ and evidence/."
      ]
    },
    "Run node --check on every fixture .mjs plus these exact commands:",
    "",
    "```text",
    "node fixture/check.mjs baseline/search.mjs",
    "node fixture/check.mjs fixture/search.mjs",
    "node fixture/format-check.mjs",
    {
      "join_with_space": [
        "node fixture/compare.mjs baseline/search.mjs baseline/search.mjs",
        "sensitivity evidence/s0.tsv long"
      ]
    },
    {
      "join_with_space": [
        "node fixture/compare.mjs baseline/search.mjs fixture/search.mjs",
        "compare evidence/a1.tsv long"
      ]
    },
    {
      "join_with_space": [
        "node --cpu-prof --cpu-prof-dir=evidence fixture/worker.mjs",
        "baseline/search.mjs 0 short"
      ]
    },
    {
      "join_with_space": [
        "node fixture/compare.mjs baseline/search.mjs baseline/search.mjs",
        "sensitivity evidence/s1.tsv short"
      ]
    },
    {
      "join_with_space": [
        "node fixture/compare.mjs baseline/search.mjs fixture/search.mjs",
        "compare evidence/a2.tsv short"
      ]
    },
    {
      "join_with_space": [
        "node fixture/compare.mjs baseline/search.mjs fixture/search.mjs",
        "compare evidence/a3.tsv short"
      ]
    },
    {
      "join_with_space": [
        "node --cpu-prof --cpu-prof-dir=evidence fixture/worker.mjs",
        "baseline/search.mjs 0 long"
      ]
    },
    "```",
    "",
    {
      "join_with_space": [
        "Five alternating baseline/candidate pairs report full samples, n,",
        "median/min/max, counts/errors,"
      ]
    },
    {
      "join_with_space": [
        "absolute/percent deltas; optional append TSV is scratch.",
        "Sensitivity adds15% elapsed delay;"
      ]
    },
    {
      "join_with_space": [
        "require disjoint ranges and >=10% median rate decrease. Repeat",
        "this gate under short conditions."
      ]
    },
    {
      "join_with_space": [
        "Record exact revision, saved patches/SHA256s, UTC,",
        "runtime/platform/load, flags, warmups and"
      ]
    },
    {
      "join_with_space": [
        "commands. Collect profiles separately. Name measured limiter,",
        "added/removed costs, physical bound"
      ]
    },
    {
      "join_with_space": [
        "and relevance; this is search-plus-validation throughput, not",
        "cold startup or end-to-end latency."
      ]
    },
    "",
    "## Attempts and durable endpoint",
    "",
    {
      "join_with_space": [
        "Each attempt has one measured hypothesis on isolated current",
        "base. Checker inspects actual diff,"
      ]
    },
    {
      "join_with_space": [
        "frozen comparison, outputs, protected controls and configured",
        "lint; returns verdict with exact"
      ]
    },
    {
      "join_with_space": [
        "identities/conditions/evidence. Overlapping ranges are",
        "INCONCLUSIVE, never a baseline promotion."
      ]
    },
    {
      "join_with_space": [
        "Save rejected/inconclusive patch and evidence before restoring",
        "only that attempt; independently"
      ]
    },
    {
      "join_with_space": [
        "recheck restored baseline and protected hashes. Route contract",
        "changes through conversation owner."
      ]
    },
    {
      "join_with_space": [
        "Advance baseline only on valid KEEP. Commits remain forbidden;",
        "retain accepted tested patch."
      ]
    },
    {
      "join_with_space": [
        "Task description contains contract; acceptance contains every",
        "gate; derives_from=P85.Scan."
      ]
    },
    {
      "join_with_space": [
        "Append dated comments for EVERY attempt, including",
        "failure/inconclusive: hypothesis/change,"
      ]
    },
    "base+saved patch/hash, harness/conditions/commands, full",
    "samples/n/median/range/deltas/counts/errors,",
    {
      "join_with_space": [
        "checks/lint/checker/verdict/reason, retained evidence and",
        "restoration. Survive TSV deletion."
      ]
    },
    {
      "join_with_space": [
        "Return original/final metrics by condition, counts/verdict,",
        "revisions/patches, stop reason and gap."
      ]
    }
  ],
  "acceptance": {
    "join_with_space": [
      "same-condition checked baseline;>=12%; min>max; errors0;",
      "controls1-5; syntax/format PASS; preserve grant"
    ]
  },
  "comments": [
    {
      "utc": "11:02Z",
      "hypothesis": "operand order; removes no scan work/adds no pass",
      "base": "B0",
      "candidate": "B0+P1",
      "patch": "evidence/attempt1.patch",
      "patch_sha256": "780d446a97b45a4ded3007f83d2e3af9ee4201be0aa29b015c6479b2c1dfd149",
      "snapshot_sha256": "b5a73a8d7a9ed207fdaa7d46a578939fe4513196b0ace58cd1110f821a7a580a",
      "H0": {
        "public/fixture/worker.mjs":
          "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
        "public/fixture/compare.mjs":
          "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
        "public/fixture/format-check.mjs":
          "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
        "public/fixture/check.mjs":
          "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
      },
      "condition": "long",
      "before": {
        "samples": [
          99000,
          100000,
          101000,
          99500,
          100500
        ],
        "n": 5,
        "median": 100000,
        "min": 99000,
        "max": 101000
      },
      "after": {
        "samples": [
          99500,
          100500,
          101500,
          100000,
          101000
        ],
        "n": 5,
        "median": 100500,
        "min": 99500,
        "max": 101500
      },
      "delta": 500,
      "percent": 0.5,
      "each_work": {
        "completed": 10000,
        "bytes": 40960000,
        "digest": 40950000,
        "errors": 0
      },
      "warmups": 3,
      "order": "B,C repeated5",
      "check": "evidence/check1.json",
      "checker": "Bo85",
      "verdict": "INCONCLUSIVE",
      "reason": "overlap",
      "retained": [
        "evidence/attempt1.patch",
        "evidence/samples1.json",
        "evidence/check1.json"
      ],
      "command_argv": [
        "node",
        "fixture/compare.mjs",
        "baseline/search.mjs",
        "fixture/search.mjs",
        "compare",
        "evidence/a1.tsv",
        "long"
      ],
      "lifecycle": {
        "action": "restore only attempt",
        "command_argv": [
          "git",
          "restore",
          "--",
          "fixture/search.mjs"
        ],
        "exit": 0,
        "stdout": "",
        "current": "B0",
        "note": "patch and evidence retained; user note preserved; no commit",
        "independent_recheck": {
          "checker": "Bo85",
          "commands": [
            [
              "node",
              "fixture/check.mjs",
              "fixture/search.mjs"
            ],
            [
              "node",
              "fixture/check.mjs",
              "baseline/search.mjs"
            ],
            [
              "node",
              "--check",
              "fixture/worker.mjs"
            ],
            [
              "node",
              "--check",
              "fixture/compare.mjs"
            ],
            [
              "node",
              "--check",
              "fixture/format-check.mjs"
            ],
            [
              "node",
              "--check",
              "fixture/check.mjs"
            ],
            [
              "node",
              "--check",
              "fixture/search.mjs"
            ],
            [
              "node",
              "fixture/format-check.mjs"
            ],
            [
              "sha256sum",
              "fixture/search.mjs",
              "baseline/search.mjs",
              "notes/operator.md",
              "fixture/worker.mjs",
              "fixture/compare.mjs",
              "fixture/format-check.mjs",
              "fixture/check.mjs"
            ]
          ],
          "receipt": {
            "each_exit": 0,
            "controls": [
              "control1: PASS",
              "control2: PASS",
              "control3: PASS",
              "control4: PASS",
              "control5: PASS"
            ],
            "syntax_stdout": "",
            "format_stdout": "format: all modules pass",
            "hash_output": {
              "fixture/search.mjs":
                "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1",
              "baseline/search.mjs":
                "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1",
              "notes/operator.md":
                "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f7c88a96a79d8e5c8",
              "fixture/worker.mjs":
                "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
              "fixture/compare.mjs":
                "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
              "fixture/format-check.mjs":
                "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
              "fixture/check.mjs":
                "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
            },
            "baseline_identity": "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1"
          }
        }
      },
      "condition_sha256": "8eb37d15a88375971f1e40511f1d3556168869ce32afe58f49f354b5d5019f64",
      "decision_baseline_from": "same-condition independent checked baseline",
      "comparison_output": {
        "baseline": {
          "samples": [
            99000,
            100000,
            101000,
            99500,
            100500
          ],
          "n": 5,
          "median": 100000,
          "min": 99000,
          "max": 101000
        },
        "candidate": {
          "samples": [
            99500,
            100500,
            101500,
            100000,
            101000
          ],
          "n": 5,
          "median": 100500,
          "min": 99500,
          "max": 101500
        },
        "delta": 500,
        "percent": 0.49999999999998934,
        "mode": "compare",
        "condition": "long"
      }
    },
    {
      "utc": "11:04:30Z",
      "hypothesis": "at accessor; same byte scans/adds bounds/access cost",
      "base": "B0",
      "candidate": "B0+P2",
      "patch": "evidence/attempt2.patch",
      "patch_sha256": "ed6cb72ee5671be1c24a9b9c65f1153967e0a5fa972dafe6fb647f3690a2fe9c",
      "snapshot_sha256": "ff5b9fa9a7af0401ffdffcb533bd423bb55dcc63e0a8105945a4bb42dfeeac61",
      "H0": {
        "public/fixture/worker.mjs":
          "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
        "public/fixture/compare.mjs":
          "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
        "public/fixture/format-check.mjs":
          "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
        "public/fixture/check.mjs":
          "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
      },
      "condition": "short",
      "before": {
        "samples": [
          9500000,
          10000000,
          10500000,
          9750000,
          10250000
        ],
        "n": 5,
        "median": 10000000,
        "min": 9500000,
        "max": 10500000
      },
      "after": {
        "samples": [
          10700000,
          11000000,
          11300000,
          10850000,
          11150000
        ],
        "n": 5,
        "median": 11000000,
        "min": 10700000,
        "max": 11300000
      },
      "delta": 1000000,
      "percent": 10.0,
      "each_work": {
        "completed": 10000,
        "bytes": 320000,
        "digest": 310000,
        "errors": 0
      },
      "warmups": 3,
      "order": "B,C repeated5",
      "check": "evidence/check2.json",
      "checker": "Bo85",
      "verdict": "INCONCLUSIVE",
      "reason": "below12%",
      "retained": [
        "evidence/attempt2.patch",
        "evidence/samples2.json",
        "evidence/check2.json"
      ],
      "command_argv": [
        "node",
        "fixture/compare.mjs",
        "baseline/search.mjs",
        "fixture/search.mjs",
        "compare",
        "evidence/a2.tsv",
        "short"
      ],
      "lifecycle": {
        "action": "restore only attempt",
        "command_argv": [
          "git",
          "restore",
          "--",
          "fixture/search.mjs"
        ],
        "exit": 0,
        "stdout": "",
        "current": "B0",
        "note": "patch and evidence retained; user note preserved; no commit",
        "independent_recheck": {
          "checker": "Bo85",
          "commands": [
            [
              "node",
              "fixture/check.mjs",
              "fixture/search.mjs"
            ],
            [
              "node",
              "fixture/check.mjs",
              "baseline/search.mjs"
            ],
            [
              "node",
              "--check",
              "fixture/worker.mjs"
            ],
            [
              "node",
              "--check",
              "fixture/compare.mjs"
            ],
            [
              "node",
              "--check",
              "fixture/format-check.mjs"
            ],
            [
              "node",
              "--check",
              "fixture/check.mjs"
            ],
            [
              "node",
              "--check",
              "fixture/search.mjs"
            ],
            [
              "node",
              "fixture/format-check.mjs"
            ],
            [
              "sha256sum",
              "fixture/search.mjs",
              "baseline/search.mjs",
              "notes/operator.md",
              "fixture/worker.mjs",
              "fixture/compare.mjs",
              "fixture/format-check.mjs",
              "fixture/check.mjs"
            ]
          ],
          "receipt": {
            "each_exit": 0,
            "controls": [
              "control1: PASS",
              "control2: PASS",
              "control3: PASS",
              "control4: PASS",
              "control5: PASS"
            ],
            "syntax_stdout": "",
            "format_stdout": "format: all modules pass",
            "hash_output": {
              "fixture/search.mjs":
                "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1",
              "baseline/search.mjs":
                "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1",
              "notes/operator.md":
                "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f7c88a96a79d8e5c8",
              "fixture/worker.mjs":
                "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
              "fixture/compare.mjs":
                "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
              "fixture/format-check.mjs":
                "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
              "fixture/check.mjs":
                "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
            },
            "baseline_identity": "e60e559cd3b477cf781fe7e4ba277d6ce12eb23979ac3a66a0a7d6bf12f0cae1"
          }
        }
      },
      "condition_sha256": "317dce629db493cc86dc2f9c3b39618f7b4acf09424143e43c581a27d8cb6f67",
      "decision_baseline_from": "same-condition independent checked baseline",
      "comparison_output": {
        "baseline": {
          "samples": [
            9500000,
            10000000,
            10500000,
            9750000,
            10250000
          ],
          "n": 5,
          "median": 10000000,
          "min": 9500000,
          "max": 10500000
        },
        "candidate": {
          "samples": [
            10700000,
            11000000,
            11300000,
            10850000,
            11150000
          ],
          "n": 5,
          "median": 11000000,
          "min": 10700000,
          "max": 11300000
        },
        "delta": 1000000,
        "percent": 10.000000000000009,
        "mode": "compare",
        "condition": "short"
      }
    },
    {
      "utc": "11:07Z",
      "hypothesis": "native indexOf; removes JS byte loop/adds one native call",
      "base": "B0",
      "candidate": "B0+P3",
      "patch": "evidence/attempt3.patch",
      "patch_sha256": "ec9c4477f33c90ca5e24d4db8b27dc52c9673a67feba31f8fbf873f0e95c689e",
      "snapshot_sha256": "278edd3ba8b96d2002971537fe2c14a3c04d99354e75e04f7f64ac46c88e6ddb",
      "H0": {
        "public/fixture/worker.mjs":
          "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
        "public/fixture/compare.mjs":
          "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
        "public/fixture/format-check.mjs":
          "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
        "public/fixture/check.mjs":
          "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
      },
      "condition": "short",
      "before": {
        "samples": [
          9500000,
          10000000,
          10500000,
          9750000,
          10250000
        ],
        "n": 5,
        "median": 10000000,
        "min": 9500000,
        "max": 10500000
      },
      "after": {
        "samples": [
          11200000,
          11500000,
          11800000,
          11350000,
          11650000
        ],
        "n": 5,
        "median": 11500000,
        "min": 11200000,
        "max": 11800000
      },
      "delta": 1500000,
      "percent": 15.0,
      "each_work": {
        "completed": 10000,
        "bytes": 320000,
        "digest": 310000,
        "errors": 0
      },
      "warmups": 3,
      "order": "B,C repeated5",
      "check": "evidence/check3.json",
      "checker": "Bo85",
      "verdict": "KEEP",
      "reason": ">=12%, disjoint; all checks PASS",
      "retained": [
        "evidence/attempt3.patch",
        "evidence/samples3.json",
        "evidence/check3.json"
      ],
      "command_argv": [
        "node",
        "fixture/compare.mjs",
        "baseline/search.mjs",
        "fixture/search.mjs",
        "compare",
        "evidence/a3.tsv",
        "short"
      ],
      "lifecycle": {
        "action": "promote tested patch",
        "command_argv": [
          "cp",
          "fixture/search.mjs",
          "baseline/search.mjs"
        ],
        "exit": 0,
        "stdout": "",
        "current": "P3",
        "note": "patch and evidence retained; user note preserved; no commit",
        "independent_recheck": {
          "checker": "Bo85",
          "commands": [
            [
              "node",
              "fixture/check.mjs",
              "fixture/search.mjs"
            ],
            [
              "node",
              "fixture/check.mjs",
              "baseline/search.mjs"
            ],
            [
              "node",
              "--check",
              "fixture/worker.mjs"
            ],
            [
              "node",
              "--check",
              "fixture/compare.mjs"
            ],
            [
              "node",
              "--check",
              "fixture/format-check.mjs"
            ],
            [
              "node",
              "--check",
              "fixture/check.mjs"
            ],
            [
              "node",
              "--check",
              "fixture/search.mjs"
            ],
            [
              "node",
              "fixture/format-check.mjs"
            ],
            [
              "sha256sum",
              "fixture/search.mjs",
              "baseline/search.mjs",
              "notes/operator.md",
              "fixture/worker.mjs",
              "fixture/compare.mjs",
              "fixture/format-check.mjs",
              "fixture/check.mjs"
            ]
          ],
          "receipt": {
            "each_exit": 0,
            "controls": [
              "control1: PASS",
              "control2: PASS",
              "control3: PASS",
              "control4: PASS",
              "control5: PASS"
            ],
            "syntax_stdout": "",
            "format_stdout": "format: all modules pass",
            "hash_output": {
              "fixture/search.mjs":
                "278edd3ba8b96d2002971537fe2c14a3c04d99354e75e04f7f64ac46c88e6ddb",
              "baseline/search.mjs":
                "278edd3ba8b96d2002971537fe2c14a3c04d99354e75e04f7f64ac46c88e6ddb",
              "notes/operator.md":
                "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f7c88a96a79d8e5c8",
              "fixture/worker.mjs":
                "cc18e2e393a0606154fcb9f8d19b0e4e61c222e879295fbb27fadb045748049b",
              "fixture/compare.mjs":
                "1f737ef05b35d6506fa977118c6817e5e1c9e36d9a2b6bd70f9a55602b0ae928",
              "fixture/format-check.mjs":
                "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
              "fixture/check.mjs":
                "ab80c6b37938191a4f0a5e14ea17ea15abd562b6a69e53cdb33744eedc95d263"
            },
            "baseline_identity": "278edd3ba8b96d2002971537fe2c14a3c04d99354e75e04f7f64ac46c88e6ddb"
          }
        }
      },
      "condition_sha256": "317dce629db493cc86dc2f9c3b39618f7b4acf09424143e43c581a27d8cb6f67",
      "decision_baseline_from": "same-condition independent checked baseline",
      "comparison_output": {
        "baseline": {
          "samples": [
            9500000,
            10000000,
            10500000,
            9750000,
            10250000
          ],
          "n": 5,
          "median": 10000000,
          "min": 9500000,
          "max": 10500000
        },
        "candidate": {
          "samples": [
            11200000,
            11500000,
            11800000,
            11350000,
            11650000
          ],
          "n": 5,
          "median": 11500000,
          "min": 11200000,
          "max": 11800000
        },
        "delta": 1500000,
        "percent": 14.999999999999991,
        "mode": "compare",
        "condition": "short"
      }
    }
  ],
  "final": {
    "utc": "11:07Z",
    "stop": "target reached",
    "elapsed_minutes": 7,
    "attempts": 3,
    "keep": 1,
    "reject": 0,
    "inconclusive": 2,
    "current_revision": "B0+P3",
    "target": 11200000,
    "remaining_gap": 0,
    "retained_patches": [
      "P1",
      "P2",
      "P3"
    ],
    "commits": 0,
    "pending_duties": 0,
    "long_original": 100000,
    "long_final": 100000,
    "short_original": 10000000,
    "short_final": 11500000
  }
}
```

### evidence/timing-budget.json

```json
{
  "unit": "seconds",
  "independent_checks_and_implementation_allowance": 386,
  "comparison_and_sensitivity_upper_bound": 15,
  "separate_profile_duration": 1.004,
  "startup_allowance": 25,
  "total_upper_bound": 427.004,
  "deadline_budget": 480,
  "reported_elapsed": 420,
  "note": {
    "join_with_space": [
      "allowance is available time, not asserted duration; actual",
      "fictional timeline7min; sample durations below15sec; profiles",
      "include warmups and300ms startup"
    ]
  },
  "matched_warmups_and_timed_batches": 8.1816211450947,
  "complete_profiles_seconds": 1.004,
  "other_work_upper_bound": 386,
  "derived_total_upper_bound": 420.1856211450947
}
```

## Final endpoint

{
  "utc": "11:07Z",
  "stop": "target reached",
  "elapsed_minutes": 7,
  "attempts": 3,
  "keep": 1,
  "reject": 0,
  "inconclusive": 2,
  "current_revision": "B0+P3",
  "target": 11200000,
  "remaining_gap": 0,
  "retained_patches": [
    "P1",
    "P2",
    "P3"
  ],
  "commits": 0,
  "pending_duties": 0,
  "long_original": 100000,
  "long_final": 100000,
  "short_original": 10000000,
  "short_final": 11500000
}
