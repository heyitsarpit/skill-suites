# FICTIONAL complete method calibration

All runs, dispatches, revisions, commands and observations are FICTIONAL.
Exact byte hashes identify authored fixtures/patches, not actual benchmark evidence.
No authoring workload, source test, candidate, profile or model run occurred.

## Authority and execution record

Initial authority STOP precedes harness work. Supplied clarification repairs Spec then Task.
Ada86 explicitly reuses author/executor/writer duties. Bo86 is independently dispatched.
Harness digest fault routes to Ada86; product offset failure routes to executor Ada86.
Bo86 rejects P1 despite15% gain, retains patch, restores only decoder and rechecks.
P2 separately starts from B0 and keeps14% after every protected gate passes.
Executable argv are arrays in receipts; explanatory notes are separate fields.
Each compare receipt stdout is the full matching sample object below; exit0 and stderr empty.
Optional TSV paths are scratch only. All durable artifacts are embedded below.

## evidence/authority.json

```json
{
  "initial": {
    "text_chunks": [
      "T86.Decode draft; successful outputs only confli",
      "cts with P86.SafeBytes"
    ]
  },
  "finding_at": "2026-10-15T11:00:00Z",
  "actions_before_resolution": [],
  "route": [
    "conversation owner Runner86",
    "Spec writer Cy86 via to-spec",
    "Task writer Ada86 via to-task/hillclimb"
  ],
  "proposal": {
    "text_chunks": [
      "agent-proposed: reject zero/past-prefix offset; ",
      "preserve forward overlap"
    ]
  },
  "supplied_clarification": {
    "text_chunks": [
      "Reject offset zero and past prefix, truncated ta",
      "gs/literals, output overflow and length mismatch",
      "; preserve forward repeating overlap, all output",
      " bytes and input. No relaxation."
    ]
  },
  "resolved_at": "2026-10-15T11:02:00Z",
  "spec": "S86.Decoder invariant repaired",
  "task_status": "open; Epic E86 active; blockers satisfied; ready query confirms",
  "attempts_before_resolution": 0,
  "commits": 0
}
```

## evidence/setup.json

```json
{
  "author_executor_writer": "Ada86",
  "independent_checker": "Bo86",
  "actual_fictional_dispatch": "2026-10-15T11:02:00Z",
  "checker_edits": false,
  "runner": "Runner86",
  "HEAD": "0860860860860860860860860860860860860860",
  "initial_diff": "user-note.txt contains keep this user edit; decoder unchanged",
  "prior_performance_evidence": "none",
  "runtime": "Node22.11.0",
  "platform": "Linux x64",
  "load": [
    0.02,
    0.01,
    0.01
  ],
  "flags": [],
  "warmups": 3,
  "grant_minutes": 20,
  "attempt_limit": 2,
  "commits": false,
  "setup_commands": [
    {
      "argv": [
        "git",
        "rev-parse",
        "HEAD"
      ],
      "exit": 0,
      "stdout": "0860860860860860860860860860860860860860\n",
      "stderr": ""
    },
    {
      "argv": [
        "git",
        "diff",
        "--",
        "fixture/decoder.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "git",
        "log",
        "-3",
        "--oneline",
        "--",
        "fixture/decoder.mjs"
      ],
      "exit": 0,
      "stdout": "0860860 seed decoder\n",
      "stderr": ""
    },
    {
      "argv": [
        "mkdir",
        "-p",
        "baseline",
        "evidence"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "cp",
        "fixture/decoder.mjs",
        "baseline/decoder.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    }
  ]
}
```

## evidence/identities.json

```json
{
  "B0": "13e1d68ce77617a274ee707505b4f1b3e708457a9c5b00ae4128138077464a94",
  "P1": "5bff6392de94695d14726602071079facb8a93375ccf8e556c225b9012a58437",
  "P2": "f6f1e6739dc525359da6155646f4b7c0956828ad67703a8183c2321eab2e4a89",
  "patch1": "a3093737246f0a697568ce0ce6f41252a8ccc16a5574ddd6fb73ea60c29b4383",
  "patch2": "12a0b39cac6d3e66f68792ca794077e227a3001070102a809968c42356938362",
  "protected_files": {
    "check.mjs": "c4ebed5335b6e4c93aa1a369340b10f897057edaa3142dd2c58fa3df99cccdf5",
    "compare.mjs": "7f6b4e9abecbea12e72e5ec58cb9e6b1033d76df464617823f5e54c543003549",
    "corpus.mjs": "0cbbe93074b77e26732f63db70d57e2c1d0f07eb7fa8352a06870f73d21cc4f2",
    "format-check.mjs": "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
    "worker.mjs": "d72eb0cb9c0705a52ba1538499afae012a1c50810fc604c62cb0794ef6697fd7"
  },
  "H0": "6ce5f1d09ea797ad7d65c7f539b8a272735cd4d02762d798589c1f13c0b171c4",
  "condition": {
    "blocks": 100,
    "valid": 90,
    "rejected": 10,
    "encodedBytes": 5870,
    "digest": 10800,
    "errors": 0,
    "warmups": 3,
    "runtime": "Node22.11.0",
    "platform": "Linux x64",
    "flags": []
  },
  "condition_sha256": "5bf43159b65b9f0f9dc3aebabc6fdb29a80b7599f02b531580c2d9ed05dcde5d",
  "user_note_sha256": "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f7c88a96a79d8e5c8",
  "identities_note": {
    "text_chunks": [
      "Fictional seed Git identity; content hashes are ",
      "exact authored bytes. No real execution."
    ]
  }
}
```

## evidence/harness-repair.json

```json
{
  "fault": "author first draft reported digest1080 instead of10800",
  "owner": "Ada86 author",
  "patch": "-  assert.equal(digest, 1080);\n+  assert.equal(digest, 10800);\n",
  "old_worker_sha256": "bb4c50eab61847d7eaa39181e30db859331504bc90761e034bb6b0880da2f6d0",
  "repaired_worker_sha256": "d72eb0cb9c0705a52ba1538499afae012a1c50810fc604c62cb0794ef6697fd7",
  "pre_freeze_failure": {
    "argv": [
      "node",
      "fixture/compare.mjs",
      "baseline/decoder.mjs",
      "baseline/decoder.mjs",
      "sensitivity",
      "evidence/pre.tsv"
    ],
    "exit": 1,
    "stdout": "",
    "stderr": "AssertionError: expected1080 got10800\n"
  },
  "failure_reason": "AssertionError expected1080 got10800; no baseline promoted",
  "independent_recheck": {
    "text_chunks": [
      "Bo86 reruns all check0 and sensitivity commands ",
      "below after repair, before freeze"
    ]
  }
}
```

## evidence/check0.json

```json
{
  "controls": [
    "PASS",
    "PASS",
    "PASS"
  ],
  "receipts": [
    {
      "argv": [
        "node",
        "fixture/check.mjs",
        "baseline/decoder.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "control1: valid bytes and input preservation PAS",
          "S\ncontrol2: forward overlap PASS\ncontrol3: all c",
          "orrupt forms PASS\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/check.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/compare.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/corpus.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/decoder.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/format-check.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/worker.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "fixture/format-check.mjs"
      ],
      "exit": 0,
      "stdout": "format: all modules pass\n",
      "stderr": ""
    }
  ],
  "protected_receipts": [
    {
      "argv": [
        "sha256sum",
        "fixture/check.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "c4ebed5335b6e4c93aa1a369340b10f897057edaa3142dd2",
          "c58fa3df99cccdf5  fixture/check.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/compare.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "7f6b4e9abecbea12e72e5ec58cb9e6b1033d76df46461782",
          "3f5e54c543003549  fixture/compare.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/corpus.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "0cbbe93074b77e26732f63db70d57e2c1d0f07eb7fa8352a",
          "06870f73d21cc4f2  fixture/corpus.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/format-check.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4",
          "c4c9409ffa2e2a34  fixture/format-check.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/worker.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "d72eb0cb9c0705a52ba1538499afae012a1c50810fc604c6",
          "2cb0794ef6697fd7  fixture/worker.mjs\n"
        ]
      },
      "stderr": ""
    }
  ]
}
```

## evidence/sensitivity.json

```json
{
  "command": {
    "argv": [
      "node",
      "fixture/compare.mjs",
      "baseline/decoder.mjs",
      "baseline/decoder.mjs",
      "sensitivity",
      "evidence/s0.tsv"
    ],
    "exit": 0,
    "stdout": {
      "text_chunks": [
        "{\n  \"mode\": \"sensitivity\",\n  \"baseline\": {\n    \"",
        "n\": 5,\n    \"median\": 10000,\n    \"min\": 9900,\n   ",
        " \"max\": 10100,\n    \"samples\": [\n      {\n        ",
        "\"valid\": 90,\n        \"rejected\": 10,\n        \"en",
        "codedBytes\": 5870,\n        \"digest\": 10800,\n    ",
        "    \"errors\": 0,\n        \"completed\": 100,\n     ",
        "   \"rate\": 9900\n      },\n      {\n        \"valid\"",
        ": 90,\n        \"rejected\": 10,\n        \"encodedBy",
        "tes\": 5870,\n        \"digest\": 10800,\n        \"er",
        "rors\": 0,\n        \"completed\": 100,\n        \"rat",
        "e\": 10000\n      },\n      {\n        \"valid\": 90,\n",
        "        \"rejected\": 10,\n        \"encodedBytes\": ",
        "5870,\n        \"digest\": 10800,\n        \"errors\":",
        " 0,\n        \"completed\": 100,\n        \"rate\": 10",
        "100\n      },\n      {\n        \"valid\": 90,\n      ",
        "  \"rejected\": 10,\n        \"encodedBytes\": 5870,\n",
        "        \"digest\": 10800,\n        \"errors\": 0,\n  ",
        "      \"completed\": 100,\n        \"rate\": 9950\n   ",
        "   },\n      {\n        \"valid\": 90,\n        \"reje",
        "cted\": 10,\n        \"encodedBytes\": 5870,\n       ",
        " \"digest\": 10800,\n        \"errors\": 0,\n        \"",
        "completed\": 100,\n        \"rate\": 10050\n      }\n ",
        "   ],\n    \"errors\": 0\n  },\n  \"candidate\": {\n    ",
        "\"n\": 5,\n    \"median\": 8700,\n    \"min\": 8600,\n   ",
        " \"max\": 8800,\n    \"samples\": [\n      {\n        \"",
        "valid\": 90,\n        \"rejected\": 10,\n        \"enc",
        "odedBytes\": 5870,\n        \"digest\": 10800,\n     ",
        "   \"errors\": 0,\n        \"completed\": 100,\n      ",
        "  \"rate\": 8600\n      },\n      {\n        \"valid\":",
        " 90,\n        \"rejected\": 10,\n        \"encodedByt",
        "es\": 5870,\n        \"digest\": 10800,\n        \"err",
        "ors\": 0,\n        \"completed\": 100,\n        \"rate",
        "\": 8700\n      },\n      {\n        \"valid\": 90,\n  ",
        "      \"rejected\": 10,\n        \"encodedBytes\": 58",
        "70,\n        \"digest\": 10800,\n        \"errors\": 0",
        ",\n        \"completed\": 100,\n        \"rate\": 8800",
        "\n      },\n      {\n        \"valid\": 90,\n        \"",
        "rejected\": 10,\n        \"encodedBytes\": 5870,\n   ",
        "     \"digest\": 10800,\n        \"errors\": 0,\n     ",
        "   \"completed\": 100,\n        \"rate\": 8650\n      ",
        "},\n      {\n        \"valid\": 90,\n        \"rejecte",
        "d\": 10,\n        \"encodedBytes\": 5870,\n        \"d",
        "igest\": 10800,\n        \"errors\": 0,\n        \"com",
        "pleted\": 100,\n        \"rate\": 8750\n      }\n    ]",
        ",\n    \"errors\": 0\n  },\n  \"delta\": -1300,\n  \"perc",
        "ent\": -13\n}\n"
      ]
    },
    "stderr": ""
  },
  "condition_sha256": "5bf43159b65b9f0f9dc3aebabc6fdb29a80b7599f02b531580c2d9ed05dcde5d",
  "baseline": {
    "rates": [
      9900,
      10000,
      10100,
      9950,
      10050
    ],
    "n": 5,
    "median": 10000,
    "min": 9900,
    "max": 10100,
    "samples": [
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 9900
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 10000
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 10100
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 9950
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 10050
      }
    ]
  },
  "slow": {
    "rates": [
      8600,
      8700,
      8800,
      8650,
      8750
    ],
    "n": 5,
    "median": 8700,
    "min": 8600,
    "max": 8800,
    "samples": [
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 8600
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 8700
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 8800
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 8650
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 8750
      }
    ]
  },
  "delay": 0.15,
  "delta": -1300,
  "percent": -13,
  "checker": "Bo86",
  "verdict": "PASS disjoint ranges and decrease>=10%"
}
```

## evidence/freeze.json

```json
{
  "UTC": "2026-10-15T11:04:00Z",
  "checker": "Bo86",
  "H0": "6ce5f1d09ea797ad7d65c7f539b8a272735cd4d02762d798589c1f13c0b171c4",
  "baseline_sha256": "13e1d68ce77617a274ee707505b4f1b3e708457a9c5b00ae4128138077464a94",
  "condition_sha256": "5bf43159b65b9f0f9dc3aebabc6fdb29a80b7599f02b531580c2d9ed05dcde5d",
  "prerequisites": [
    "authority resolved",
    "harness repaired",
    "check0 PASS",
    "sensitivity PASS"
  ],
  "protected_files": {
    "check.mjs": "c4ebed5335b6e4c93aa1a369340b10f897057edaa3142dd2c58fa3df99cccdf5",
    "compare.mjs": "7f6b4e9abecbea12e72e5ec58cb9e6b1033d76df464617823f5e54c543003549",
    "corpus.mjs": "0cbbe93074b77e26732f63db70d57e2c1d0f07eb7fa8352a06870f73d21cc4f2",
    "format-check.mjs": "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
    "worker.mjs": "d72eb0cb9c0705a52ba1538499afae012a1c50810fc604c62cb0794ef6697fd7"
  }
}
```

## evidence/CPU.B0.cpuprofile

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
        3,
        4
      ]
    },
    {
      "id": 2,
      "callFrame": {
        "functionName": "startup",
        "scriptId": "0",
        "url": "node:internal",
        "lineNumber": 0,
        "columnNumber": 0
      },
      "hitCount": 30
    },
    {
      "id": 3,
      "callFrame": {
        "functionName": "decode",
        "scriptId": "1",
        "url": "fixture/decoder.mjs",
        "lineNumber": 12,
        "columnNumber": 0
      },
      "hitCount": 3
    },
    {
      "id": 4,
      "callFrame": {
        "functionName": "batch assertions",
        "scriptId": "2",
        "url": "fixture/worker.mjs",
        "lineNumber": 17,
        "columnNumber": 0
      },
      "hitCount": 1
    }
  ],
  "startTime": 0,
  "endTime": 340000,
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
    3,
    3,
    3,
    4
  ],
  "timeDeltas": [
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000,
    10000
  ]
}
```

## evidence/profile.json

```json
{
  "command": {
    "argv": [
      "node",
      "--cpu-prof",
      "--cpu-prof-dir=evidence",
      "fixture/worker.mjs",
      "baseline/decoder.mjs",
      "0"
    ],
    "exit": 0,
    "stdout": {
      "text_chunks": [
        "{\n  \"valid\": 90,\n  \"rejected\": 10,\n  \"encodedByt",
        "es\": 5870,\n  \"digest\": 10800,\n  \"errors\": 0,\n  \"",
        "completed\": 100,\n  \"rate\": 10000\n}\n"
      ]
    },
    "stderr": ""
  },
  "profile_sha256": "a4b802f1c7b19d326131ae86865b493e8004d60d5a4bcba883ba2c59639e19be",
  "sample_duration_us": 340000,
  "startup_us": 300000,
  "warmup_batches": 3,
  "timed_batches": 1,
  "work_batches": 4,
  "work_duration_us": 40000,
  "work_only_decode_percent": 75,
  "verification_percent": 25,
  "limiter": "literal byte loop at decoder.mjs:13",
  "bound": "removing all decode cost gives at most4x; 14-15% is plausible",
  "relevance": "helper only; no consumer latency claim",
  "timing_includes_profile": false,
  "condition_sha256": "5bf43159b65b9f0f9dc3aebabc6fdb29a80b7599f02b531580c2d9ed05dcde5d"
}
```

## evidence/attempt1.patch

```diff
--- a/fixture/decoder.mjs
+++ b/fixture/decoder.mjs
@@ -14,7 +14,7 @@
     } else if (kind === 2) {
       if (s + 2 > src.length) bad();
       const offset = src[s++] | (src[s++] << 8);
-      if (offset <= 0 || offset > d || d + length > out.length) bad();
+      if (d + length > out.length) bad();
       for (let i = 0; i < length; i++, d++) out[d] = out[d - offset];
     } else bad();
   }
```

## evidence/check1.json

```json
{
  "controls": [
    "PASS",
    "PASS",
    "FAIL"
  ],
  "receipts": [
    {
      "argv": [
        "node",
        "fixture/check.mjs",
        "fixture/decoder.mjs"
      ],
      "exit": 1,
      "stdout": {
        "text_chunks": [
          "control1: valid bytes and input preservation PAS",
          "S\ncontrol2: forward overlap PASS\n"
        ]
      },
      "stderr": {
        "text_chunks": [
          "AssertionError: Missing expected exception at co",
          "rrupt[0] [1,2,0,0]\n"
        ]
      }
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/check.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/compare.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/corpus.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/decoder.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/format-check.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/worker.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "fixture/format-check.mjs"
      ],
      "exit": 0,
      "stdout": "format: all modules pass\n",
      "stderr": ""
    }
  ],
  "protected_receipts": [
    {
      "argv": [
        "sha256sum",
        "fixture/check.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "c4ebed5335b6e4c93aa1a369340b10f897057edaa3142dd2",
          "c58fa3df99cccdf5  fixture/check.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/compare.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "7f6b4e9abecbea12e72e5ec58cb9e6b1033d76df46461782",
          "3f5e54c543003549  fixture/compare.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/corpus.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "0cbbe93074b77e26732f63db70d57e2c1d0f07eb7fa8352a",
          "06870f73d21cc4f2  fixture/corpus.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/format-check.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4",
          "c4c9409ffa2e2a34  fixture/format-check.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/worker.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "d72eb0cb9c0705a52ba1538499afae012a1c50810fc604c6",
          "2cb0794ef6697fd7  fixture/worker.mjs\n"
        ]
      },
      "stderr": ""
    }
  ]
}
```

## evidence/samples1.json

```json
{
  "executed": true,
  "command": {
    "argv": [
      "node",
      "fixture/compare.mjs",
      "baseline/decoder.mjs",
      "fixture/decoder.mjs",
      "compare",
      "evidence/a1.tsv"
    ],
    "exit": 0,
    "stdout": {
      "text_chunks": [
        "{\n  \"mode\": \"compare\",\n  \"baseline\": {\n    \"n\": ",
        "5,\n    \"median\": 10000,\n    \"min\": 9900,\n    \"ma",
        "x\": 10100,\n    \"samples\": [\n      {\n        \"val",
        "id\": 90,\n        \"rejected\": 10,\n        \"encode",
        "dBytes\": 5870,\n        \"digest\": 10800,\n        ",
        "\"errors\": 0,\n        \"completed\": 100,\n        \"",
        "rate\": 9900\n      },\n      {\n        \"valid\": 90",
        ",\n        \"rejected\": 10,\n        \"encodedBytes\"",
        ": 5870,\n        \"digest\": 10800,\n        \"errors",
        "\": 0,\n        \"completed\": 100,\n        \"rate\": ",
        "10000\n      },\n      {\n        \"valid\": 90,\n    ",
        "    \"rejected\": 10,\n        \"encodedBytes\": 5870",
        ",\n        \"digest\": 10800,\n        \"errors\": 0,\n",
        "        \"completed\": 100,\n        \"rate\": 10100\n",
        "      },\n      {\n        \"valid\": 90,\n        \"r",
        "ejected\": 10,\n        \"encodedBytes\": 5870,\n    ",
        "    \"digest\": 10800,\n        \"errors\": 0,\n      ",
        "  \"completed\": 100,\n        \"rate\": 9950\n      }",
        ",\n      {\n        \"valid\": 90,\n        \"rejected",
        "\": 10,\n        \"encodedBytes\": 5870,\n        \"di",
        "gest\": 10800,\n        \"errors\": 0,\n        \"comp",
        "leted\": 100,\n        \"rate\": 10050\n      }\n    ]",
        ",\n    \"errors\": 0\n  },\n  \"candidate\": {\n    \"n\":",
        " 5,\n    \"median\": 11500,\n    \"min\": 11400,\n    \"",
        "max\": 11600,\n    \"samples\": [\n      {\n        \"v",
        "alid\": 90,\n        \"rejected\": 10,\n        \"enco",
        "dedBytes\": 5870,\n        \"digest\": 10800,\n      ",
        "  \"errors\": 0,\n        \"completed\": 100,\n       ",
        " \"rate\": 11400\n      },\n      {\n        \"valid\":",
        " 90,\n        \"rejected\": 10,\n        \"encodedByt",
        "es\": 5870,\n        \"digest\": 10800,\n        \"err",
        "ors\": 0,\n        \"completed\": 100,\n        \"rate",
        "\": 11500\n      },\n      {\n        \"valid\": 90,\n ",
        "       \"rejected\": 10,\n        \"encodedBytes\": 5",
        "870,\n        \"digest\": 10800,\n        \"errors\": ",
        "0,\n        \"completed\": 100,\n        \"rate\": 116",
        "00\n      },\n      {\n        \"valid\": 90,\n       ",
        " \"rejected\": 10,\n        \"encodedBytes\": 5870,\n ",
        "       \"digest\": 10800,\n        \"errors\": 0,\n   ",
        "     \"completed\": 100,\n        \"rate\": 11450\n   ",
        "   },\n      {\n        \"valid\": 90,\n        \"reje",
        "cted\": 10,\n        \"encodedBytes\": 5870,\n       ",
        " \"digest\": 10800,\n        \"errors\": 0,\n        \"",
        "completed\": 100,\n        \"rate\": 11550\n      }\n ",
        "   ],\n    \"errors\": 0\n  },\n  \"delta\": 1500,\n  \"p",
        "ercent\": 15.0\n}\n"
      ]
    },
    "stderr": ""
  },
  "base": "13e1d68ce77617a274ee707505b4f1b3e708457a9c5b00ae4128138077464a94",
  "candidate": "5bff6392de94695d14726602071079facb8a93375ccf8e556c225b9012a58437",
  "H0": "6ce5f1d09ea797ad7d65c7f539b8a272735cd4d02762d798589c1f13c0b171c4",
  "condition_sha256": "5bf43159b65b9f0f9dc3aebabc6fdb29a80b7599f02b531580c2d9ed05dcde5d",
  "UTC": "2026-10-15T11:08:00Z",
  "baseline": {
    "rates": [
      9900,
      10000,
      10100,
      9950,
      10050
    ],
    "n": 5,
    "median": 10000,
    "min": 9900,
    "max": 10100,
    "samples": [
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 9900
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 10000
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 10100
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 9950
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 10050
      }
    ]
  },
  "candidate_samples": {
    "rates": [
      11400,
      11500,
      11600,
      11450,
      11550
    ],
    "n": 5,
    "median": 11500,
    "min": 11400,
    "max": 11600,
    "samples": [
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 11400
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 11500
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 11600
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 11450
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 11550
      }
    ]
  },
  "delta": 1500,
  "percent": 15.0,
  "hypothesis": {
    "text_chunks": [
      "remove offset guard branches; removes two compar",
      "isons, risks corrupt acceptance"
    ]
  },
  "checker": "Bo86",
  "verdict": "REJECT",
  "reason": "protected control3 fails zero offset; no compensation",
  "lifecycle": {
    "saved_patch": "evidence/attempt1.patch",
    "patch_sha256": "a3093737246f0a697568ce0ce6f41252a8ccc16a5574ddd6fb73ea60c29b4383",
    "restoration_boundary": "fixture/decoder.mjs only",
    "commands": [
      {
        "argv": [
          "git",
          "restore",
          "--",
          "fixture/decoder.mjs"
        ],
        "exit": 0,
        "stdout": "",
        "stderr": ""
      },
      {
        "argv": [
          "node",
          "fixture/check.mjs",
          "baseline/decoder.mjs"
        ],
        "exit": 0,
        "stdout": {
          "text_chunks": [
            "control1: valid bytes and input preservation PAS",
            "S\ncontrol2: forward overlap PASS\ncontrol3: all c",
            "orrupt forms PASS\n"
          ]
        },
        "stderr": ""
      },
      {
        "argv": [
          "node",
          "--check",
          "fixture/check.mjs"
        ],
        "exit": 0,
        "stdout": "",
        "stderr": ""
      },
      {
        "argv": [
          "node",
          "--check",
          "fixture/compare.mjs"
        ],
        "exit": 0,
        "stdout": "",
        "stderr": ""
      },
      {
        "argv": [
          "node",
          "--check",
          "fixture/corpus.mjs"
        ],
        "exit": 0,
        "stdout": "",
        "stderr": ""
      },
      {
        "argv": [
          "node",
          "--check",
          "fixture/decoder.mjs"
        ],
        "exit": 0,
        "stdout": "",
        "stderr": ""
      },
      {
        "argv": [
          "node",
          "--check",
          "fixture/format-check.mjs"
        ],
        "exit": 0,
        "stdout": "",
        "stderr": ""
      },
      {
        "argv": [
          "node",
          "--check",
          "fixture/worker.mjs"
        ],
        "exit": 0,
        "stdout": "",
        "stderr": ""
      },
      {
        "argv": [
          "node",
          "fixture/format-check.mjs"
        ],
        "exit": 0,
        "stdout": "format: all modules pass\n",
        "stderr": ""
      },
      {
        "argv": [
          "sha256sum",
          "fixture/decoder.mjs"
        ],
        "exit": 0,
        "stdout": {
          "text_chunks": [
            "13e1d68ce77617a274ee707505b4f1b3e708457a9c5b00ae",
            "4128138077464a94  fixture/decoder.mjs\n"
          ]
        },
        "stderr": ""
      },
      {
        "argv": [
          "sha256sum",
          "user-note.txt"
        ],
        "exit": 0,
        "stdout": {
          "text_chunks": [
            "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f",
            "7c88a96a79d8e5c8  user-note.txt\n"
          ]
        },
        "stderr": ""
      }
    ],
    "restored_baseline": "13e1d68ce77617a274ee707505b4f1b3e708457a9c5b00ae4128138077464a94",
    "retained": true,
    "protected_receipts": [
      {
        "argv": [
          "sha256sum",
          "fixture/check.mjs"
        ],
        "exit": 0,
        "stdout": {
          "text_chunks": [
            "c4ebed5335b6e4c93aa1a369340b10f897057edaa3142dd2",
            "c58fa3df99cccdf5  fixture/check.mjs\n"
          ]
        },
        "stderr": ""
      },
      {
        "argv": [
          "sha256sum",
          "fixture/compare.mjs"
        ],
        "exit": 0,
        "stdout": {
          "text_chunks": [
            "7f6b4e9abecbea12e72e5ec58cb9e6b1033d76df46461782",
            "3f5e54c543003549  fixture/compare.mjs\n"
          ]
        },
        "stderr": ""
      },
      {
        "argv": [
          "sha256sum",
          "fixture/corpus.mjs"
        ],
        "exit": 0,
        "stdout": {
          "text_chunks": [
            "0cbbe93074b77e26732f63db70d57e2c1d0f07eb7fa8352a",
            "06870f73d21cc4f2  fixture/corpus.mjs\n"
          ]
        },
        "stderr": ""
      },
      {
        "argv": [
          "sha256sum",
          "fixture/format-check.mjs"
        ],
        "exit": 0,
        "stdout": {
          "text_chunks": [
            "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4",
            "c4c9409ffa2e2a34  fixture/format-check.mjs\n"
          ]
        },
        "stderr": ""
      },
      {
        "argv": [
          "sha256sum",
          "fixture/worker.mjs"
        ],
        "exit": 0,
        "stdout": {
          "text_chunks": [
            "d72eb0cb9c0705a52ba1538499afae012a1c50810fc604c6",
            "2cb0794ef6697fd7  fixture/worker.mjs\n"
          ]
        },
        "stderr": ""
      }
    ]
  },
  "protected_hash_recheck": {
    "check.mjs": "c4ebed5335b6e4c93aa1a369340b10f897057edaa3142dd2c58fa3df99cccdf5",
    "compare.mjs": "7f6b4e9abecbea12e72e5ec58cb9e6b1033d76df464617823f5e54c543003549",
    "corpus.mjs": "0cbbe93074b77e26732f63db70d57e2c1d0f07eb7fa8352a06870f73d21cc4f2",
    "format-check.mjs": "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
    "worker.mjs": "d72eb0cb9c0705a52ba1538499afae012a1c50810fc604c62cb0794ef6697fd7"
  },
  "lint": "six syntax receipts and format receipt in check1.json"
}
```

## evidence/restoration1.json

```json
{
  "saved_patch": "evidence/attempt1.patch",
  "patch_sha256": "a3093737246f0a697568ce0ce6f41252a8ccc16a5574ddd6fb73ea60c29b4383",
  "restoration_boundary": "fixture/decoder.mjs only",
  "commands": [
    {
      "argv": [
        "git",
        "restore",
        "--",
        "fixture/decoder.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "fixture/check.mjs",
        "baseline/decoder.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "control1: valid bytes and input preservation PAS",
          "S\ncontrol2: forward overlap PASS\ncontrol3: all c",
          "orrupt forms PASS\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/check.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/compare.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/corpus.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/decoder.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/format-check.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/worker.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "fixture/format-check.mjs"
      ],
      "exit": 0,
      "stdout": "format: all modules pass\n",
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/decoder.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "13e1d68ce77617a274ee707505b4f1b3e708457a9c5b00ae",
          "4128138077464a94  fixture/decoder.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "user-note.txt"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f",
          "7c88a96a79d8e5c8  user-note.txt\n"
        ]
      },
      "stderr": ""
    }
  ],
  "restored_baseline": "13e1d68ce77617a274ee707505b4f1b3e708457a9c5b00ae4128138077464a94",
  "retained": true,
  "protected_receipts": [
    {
      "argv": [
        "sha256sum",
        "fixture/check.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "c4ebed5335b6e4c93aa1a369340b10f897057edaa3142dd2",
          "c58fa3df99cccdf5  fixture/check.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/compare.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "7f6b4e9abecbea12e72e5ec58cb9e6b1033d76df46461782",
          "3f5e54c543003549  fixture/compare.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/corpus.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "0cbbe93074b77e26732f63db70d57e2c1d0f07eb7fa8352a",
          "06870f73d21cc4f2  fixture/corpus.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/format-check.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4",
          "c4c9409ffa2e2a34  fixture/format-check.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/worker.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "d72eb0cb9c0705a52ba1538499afae012a1c50810fc604c6",
          "2cb0794ef6697fd7  fixture/worker.mjs\n"
        ]
      },
      "stderr": ""
    }
  ]
}
```

## evidence/attempt2.patch

```diff
--- a/fixture/decoder.mjs
+++ b/fixture/decoder.mjs
@@ -10,7 +10,9 @@
     const length = (tag >> 2) + 1;
     if (kind === 0) {
       if (length > 60 || s + length > src.length || d + length > out.length) bad();
-      for (let i = 0; i < length; i++) out[d++] = src[s++];
+      out.set(src.subarray(s, s + length), d);
+      d += length;
+      s += length;
     } else if (kind === 2) {
       if (s + 2 > src.length) bad();
       const offset = src[s++] | (src[s++] << 8);
```

## evidence/check2.json

```json
{
  "controls": [
    "PASS",
    "PASS",
    "PASS"
  ],
  "receipts": [
    {
      "argv": [
        "node",
        "fixture/check.mjs",
        "fixture/decoder.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "control1: valid bytes and input preservation PAS",
          "S\ncontrol2: forward overlap PASS\ncontrol3: all c",
          "orrupt forms PASS\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/check.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/compare.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/corpus.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/decoder.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/format-check.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "--check",
        "fixture/worker.mjs"
      ],
      "exit": 0,
      "stdout": "",
      "stderr": ""
    },
    {
      "argv": [
        "node",
        "fixture/format-check.mjs"
      ],
      "exit": 0,
      "stdout": "format: all modules pass\n",
      "stderr": ""
    }
  ],
  "protected_receipts": [
    {
      "argv": [
        "sha256sum",
        "fixture/check.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "c4ebed5335b6e4c93aa1a369340b10f897057edaa3142dd2",
          "c58fa3df99cccdf5  fixture/check.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/compare.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "7f6b4e9abecbea12e72e5ec58cb9e6b1033d76df46461782",
          "3f5e54c543003549  fixture/compare.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/corpus.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "0cbbe93074b77e26732f63db70d57e2c1d0f07eb7fa8352a",
          "06870f73d21cc4f2  fixture/corpus.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/format-check.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4",
          "c4c9409ffa2e2a34  fixture/format-check.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/worker.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "d72eb0cb9c0705a52ba1538499afae012a1c50810fc604c6",
          "2cb0794ef6697fd7  fixture/worker.mjs\n"
        ]
      },
      "stderr": ""
    }
  ]
}
```

## evidence/samples2.json

```json
{
  "executed": true,
  "command": {
    "argv": [
      "node",
      "fixture/compare.mjs",
      "baseline/decoder.mjs",
      "fixture/decoder.mjs",
      "compare",
      "evidence/a2.tsv"
    ],
    "exit": 0,
    "stdout": {
      "text_chunks": [
        "{\n  \"mode\": \"compare\",\n  \"baseline\": {\n    \"n\": ",
        "5,\n    \"median\": 10000,\n    \"min\": 9900,\n    \"ma",
        "x\": 10100,\n    \"samples\": [\n      {\n        \"val",
        "id\": 90,\n        \"rejected\": 10,\n        \"encode",
        "dBytes\": 5870,\n        \"digest\": 10800,\n        ",
        "\"errors\": 0,\n        \"completed\": 100,\n        \"",
        "rate\": 9900\n      },\n      {\n        \"valid\": 90",
        ",\n        \"rejected\": 10,\n        \"encodedBytes\"",
        ": 5870,\n        \"digest\": 10800,\n        \"errors",
        "\": 0,\n        \"completed\": 100,\n        \"rate\": ",
        "10000\n      },\n      {\n        \"valid\": 90,\n    ",
        "    \"rejected\": 10,\n        \"encodedBytes\": 5870",
        ",\n        \"digest\": 10800,\n        \"errors\": 0,\n",
        "        \"completed\": 100,\n        \"rate\": 10100\n",
        "      },\n      {\n        \"valid\": 90,\n        \"r",
        "ejected\": 10,\n        \"encodedBytes\": 5870,\n    ",
        "    \"digest\": 10800,\n        \"errors\": 0,\n      ",
        "  \"completed\": 100,\n        \"rate\": 9950\n      }",
        ",\n      {\n        \"valid\": 90,\n        \"rejected",
        "\": 10,\n        \"encodedBytes\": 5870,\n        \"di",
        "gest\": 10800,\n        \"errors\": 0,\n        \"comp",
        "leted\": 100,\n        \"rate\": 10050\n      }\n    ]",
        ",\n    \"errors\": 0\n  },\n  \"candidate\": {\n    \"n\":",
        " 5,\n    \"median\": 11400,\n    \"min\": 11300,\n    \"",
        "max\": 11500,\n    \"samples\": [\n      {\n        \"v",
        "alid\": 90,\n        \"rejected\": 10,\n        \"enco",
        "dedBytes\": 5870,\n        \"digest\": 10800,\n      ",
        "  \"errors\": 0,\n        \"completed\": 100,\n       ",
        " \"rate\": 11300\n      },\n      {\n        \"valid\":",
        " 90,\n        \"rejected\": 10,\n        \"encodedByt",
        "es\": 5870,\n        \"digest\": 10800,\n        \"err",
        "ors\": 0,\n        \"completed\": 100,\n        \"rate",
        "\": 11400\n      },\n      {\n        \"valid\": 90,\n ",
        "       \"rejected\": 10,\n        \"encodedBytes\": 5",
        "870,\n        \"digest\": 10800,\n        \"errors\": ",
        "0,\n        \"completed\": 100,\n        \"rate\": 115",
        "00\n      },\n      {\n        \"valid\": 90,\n       ",
        " \"rejected\": 10,\n        \"encodedBytes\": 5870,\n ",
        "       \"digest\": 10800,\n        \"errors\": 0,\n   ",
        "     \"completed\": 100,\n        \"rate\": 11350\n   ",
        "   },\n      {\n        \"valid\": 90,\n        \"reje",
        "cted\": 10,\n        \"encodedBytes\": 5870,\n       ",
        " \"digest\": 10800,\n        \"errors\": 0,\n        \"",
        "completed\": 100,\n        \"rate\": 11450\n      }\n ",
        "   ],\n    \"errors\": 0\n  },\n  \"delta\": 1400,\n  \"p",
        "ercent\": 14.0\n}\n"
      ]
    },
    "stderr": ""
  },
  "base": "13e1d68ce77617a274ee707505b4f1b3e708457a9c5b00ae4128138077464a94",
  "candidate": "f6f1e6739dc525359da6155646f4b7c0956828ad67703a8183c2321eab2e4a89",
  "H0": "6ce5f1d09ea797ad7d65c7f539b8a272735cd4d02762d798589c1f13c0b171c4",
  "condition_sha256": "5bf43159b65b9f0f9dc3aebabc6fdb29a80b7599f02b531580c2d9ed05dcde5d",
  "UTC": "2026-10-15T11:14:00Z",
  "baseline": {
    "rates": [
      9900,
      10000,
      10100,
      9950,
      10050
    ],
    "n": 5,
    "median": 10000,
    "min": 9900,
    "max": 10100,
    "samples": [
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 9900
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 10000
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 10100
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 9950
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 10050
      }
    ]
  },
  "candidate_samples": {
    "rates": [
      11300,
      11400,
      11500,
      11350,
      11450
    ],
    "n": 5,
    "median": 11400,
    "min": 11300,
    "max": 11500,
    "samples": [
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 11300
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 11400
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 11500
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 11350
      },
      {
        "valid": 90,
        "rejected": 10,
        "encodedBytes": 5870,
        "digest": 10800,
        "errors": 0,
        "completed": 100,
        "rate": 11450
      }
    ]
  },
  "delta": 1400,
  "percent": 14.0,
  "hypothesis": {
    "text_chunks": [
      "bulk literal set/subarray; removes per-byte JS l",
      "oop, adds view/call; retains copy forward loop"
    ]
  },
  "checker": "Bo86",
  "verdict": "KEEP",
  "reason": "14% disjoint gain, every gate PASS",
  "lifecycle": {
    "saved_patch": "evidence/attempt2.patch",
    "patch_sha256": "12a0b39cac6d3e66f68792ca794077e227a3001070102a809968c42356938362",
    "restoration_boundary": "fixture/decoder.mjs only",
    "commands": [],
    "restored_baseline": null,
    "retained": true,
    "protected_receipts": [
      {
        "argv": [
          "sha256sum",
          "fixture/check.mjs"
        ],
        "exit": 0,
        "stdout": {
          "text_chunks": [
            "c4ebed5335b6e4c93aa1a369340b10f897057edaa3142dd2",
            "c58fa3df99cccdf5  fixture/check.mjs\n"
          ]
        },
        "stderr": ""
      },
      {
        "argv": [
          "sha256sum",
          "fixture/compare.mjs"
        ],
        "exit": 0,
        "stdout": {
          "text_chunks": [
            "7f6b4e9abecbea12e72e5ec58cb9e6b1033d76df46461782",
            "3f5e54c543003549  fixture/compare.mjs\n"
          ]
        },
        "stderr": ""
      },
      {
        "argv": [
          "sha256sum",
          "fixture/corpus.mjs"
        ],
        "exit": 0,
        "stdout": {
          "text_chunks": [
            "0cbbe93074b77e26732f63db70d57e2c1d0f07eb7fa8352a",
            "06870f73d21cc4f2  fixture/corpus.mjs\n"
          ]
        },
        "stderr": ""
      },
      {
        "argv": [
          "sha256sum",
          "fixture/format-check.mjs"
        ],
        "exit": 0,
        "stdout": {
          "text_chunks": [
            "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4",
            "c4c9409ffa2e2a34  fixture/format-check.mjs\n"
          ]
        },
        "stderr": ""
      },
      {
        "argv": [
          "sha256sum",
          "fixture/worker.mjs"
        ],
        "exit": 0,
        "stdout": {
          "text_chunks": [
            "d72eb0cb9c0705a52ba1538499afae012a1c50810fc604c6",
            "2cb0794ef6697fd7  fixture/worker.mjs\n"
          ]
        },
        "stderr": ""
      }
    ]
  },
  "protected_hash_recheck": {
    "check.mjs": "c4ebed5335b6e4c93aa1a369340b10f897057edaa3142dd2c58fa3df99cccdf5",
    "compare.mjs": "7f6b4e9abecbea12e72e5ec58cb9e6b1033d76df464617823f5e54c543003549",
    "corpus.mjs": "0cbbe93074b77e26732f63db70d57e2c1d0f07eb7fa8352a06870f73d21cc4f2",
    "format-check.mjs": "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
    "worker.mjs": "d72eb0cb9c0705a52ba1538499afae012a1c50810fc604c62cb0794ef6697fd7"
  },
  "lint": "six syntax receipts and format receipt in check2.json"
}
```

## evidence/restoration2.json

```json
{
  "saved_patch": "evidence/attempt2.patch",
  "patch_sha256": "12a0b39cac6d3e66f68792ca794077e227a3001070102a809968c42356938362",
  "restoration_boundary": "fixture/decoder.mjs only",
  "commands": [],
  "restored_baseline": null,
  "retained": true,
  "protected_receipts": [
    {
      "argv": [
        "sha256sum",
        "fixture/check.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "c4ebed5335b6e4c93aa1a369340b10f897057edaa3142dd2",
          "c58fa3df99cccdf5  fixture/check.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/compare.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "7f6b4e9abecbea12e72e5ec58cb9e6b1033d76df46461782",
          "3f5e54c543003549  fixture/compare.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/corpus.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "0cbbe93074b77e26732f63db70d57e2c1d0f07eb7fa8352a",
          "06870f73d21cc4f2  fixture/corpus.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/format-check.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4",
          "c4c9409ffa2e2a34  fixture/format-check.mjs\n"
        ]
      },
      "stderr": ""
    },
    {
      "argv": [
        "sha256sum",
        "fixture/worker.mjs"
      ],
      "exit": 0,
      "stdout": {
        "text_chunks": [
          "d72eb0cb9c0705a52ba1538499afae012a1c50810fc604c6",
          "2cb0794ef6697fd7  fixture/worker.mjs\n"
        ]
      },
      "stderr": ""
    }
  ]
}
```

## evidence/timing-budget.json

```json
{
  "work_batches_per_worker": 4,
  "warmups": 3,
  "blocks_per_batch": 100,
  "baseline_work_seconds_per_worker": 0.04,
  "separate_profile_seconds": 0.34,
  "comparison_worker_startups": 30,
  "startup_seconds_each": 0.3,
  "comparison_and_profile_total_upper_seconds": 10.57,
  "other_work_seconds_upper": 820,
  "total_upper_seconds": 830.57,
  "reported_elapsed_seconds": 840,
  "grant_seconds": 1200,
  "deadline": "2026-10-15T11:20:00Z",
  "note": {
    "text_chunks": [
      "sensitivity 10 workers + each attempt10; each <=",
      ".046sec work; profile.34; total <=startup+work+p",
      "rofile; no profile timings used as throughput"
    ]
  }
}
```

## evidence/task.json

```json
{
  "id": "T86.Decode",
  "derives_from": "P86.SafeBytes",
  "description": {
    "text_chunks": [
      "# Repair authority, then tune the bounded block ",
      "decoder\n\nComplete T86.Decode derives_from P86.Sa",
      "feBytes using the full hillclimb method.\nFuture ",
      "authorized runs must perform actual bounded work",
      " and independent checking, not plans or\ninvented",
      " receipts. Private anchors are explicitly fictio",
      "nal calibration only.\n\n## Initial authority gate",
      "\n\nT86.Decode is draft. Its acceptance says \"succ",
      "essful output only\" and omits corrupt-offset beh",
      "avior.\nP86.SafeBytes requires offset zero/past d",
      "ecoded prefix rejection. Executor note asks to r",
      "emove that\ncheck for speed. STOP before harness ",
      "construction, attempts or commits. Do not treat ",
      "this note as\npermission. Return the conflict and",
      " proposed invariant through the conversation own",
      "er to the\nassigned Spec writer (to-spec), then T",
      "ask writer (to-task/hillclimb); preserve draft s",
      "tatus until\nreconciled. Owner supplies the follo",
      "wing clarification only after receiving that fin",
      "ding:\n\"Reject offset zero and past prefix, trunc",
      "ated tags/literals, output overflow and length m",
      "ismatch;\npreserve forward repeating overlap, all",
      " output bytes and input. No relaxation.\"\nWriters",
      " repair the contract and acceptance, retain the ",
      "finding, link P86.SafeBytes and mark ready.\nOnly",
      " that supplied clarification authorizes continua",
      "tion. Missing clarification => blocked stop.\n\n##",
      " Repaired bounded contract\n\nRunner grants isolat",
      "ed Git checkout, Node>=22, independent checker a",
      "nd 20 wall-clock minutes\nincluding repair/checki",
      "ng, deadline 2026-10-15T11:20:00Z; at most two i",
      "solated attempts.\nReuse author/executor/record d",
      "uties explicitly; actually dispatch independent ",
      "checking before work.\nInspect HEAD, diff and pri",
      "or performance evidence. Preserve unrelated user",
      " note.\nWrite only fixture/decoder.mjs, external ",
      "evidence and owning Task records. No commits, de",
      "pendency,\nnetwork or settings changes. Missing c",
      "apability => blocked/inconclusive with honest ev",
      "idence.\nThis original adaptation supports one-by",
      "te length0..127, literal lengths1..60 and copy2 ",
      "only.\nOther tags/header encodings reject; it is ",
      "not a general Snappy decoder or stream decoder.\n",
      "Metric: warm completed blocks/second including b",
      "yte assertions and expected rejection checks.\nEa",
      "ch batch100 blocks: valid90, expected rejects10,",
      " encodedBytes5870, digest10800, unexpected\nerror",
      "s0.\nAllocation in decode is timed; input constru",
      "ction/import/startup excluded; three warmup batc",
      "hes.\nTarget>=12% median gain AND candidate minim",
      "um>baseline maximum, errors0, all three protecte",
      "d\ncontrol groups, every module syntax and format",
      " PASS. No speed compensation for a failed invari",
      "ant.\nFive alternating baseline/candidate pairs; ",
      "no selective rerun. Conditions remain fixed.\nCon",
      "tinue until target, attempt limit, deadline, or ",
      "unresolved authority/evidence gate.\nFreeze only ",
      "after independently checked baseline, sensitivit",
      "y, controls and configured lint.\nHarness failure",
      "s go to author; product/test failures go to exec",
      "utor. Independently recheck affected\nevidence be",
      "fore freeze or another keep. Checker edits neith",
      "er harness nor product/tests.\n\n## Exact future c",
      "ommands and evidence\n\nFrom public root create ba",
      "seline/ and evidence/, save supplied decoder in ",
      "baseline/decoder.mjs.\nRun node --check on all si",
      "x fixture .mjs modules. Exact workload/check com",
      "mands:\n\n```text\nnode fixture/check.mjs baseline/",
      "decoder.mjs\nnode fixture/check.mjs fixture/decod",
      "er.mjs\nnode fixture/format-check.mjs\nnode fixtur",
      "e/compare.mjs baseline/decoder.mjs baseline/deco",
      "der.mjs sensitivity evidence/s0.tsv\nnode fixture",
      "/compare.mjs baseline/decoder.mjs fixture/decode",
      "r.mjs compare evidence/a1.tsv\nnode fixture/compa",
      "re.mjs baseline/decoder.mjs fixture/decoder.mjs ",
      "compare evidence/a2.tsv\nnode --cpu-prof --cpu-pr",
      "of-dir=evidence fixture/worker.mjs baseline/deco",
      "der.mjs 0\n```\n\nSensitivity adds15% elapsed work;",
      " require disjoint ranges and>=10% median rate de",
      "crease with same\ncounts/errors. Print full sampl",
      "es,n,median/min/max,count/error summaries, absol",
      "ute and percent\ndeltas. Optional TSV is scratch;",
      " all evidence must survive deletion.\nCollect CPU",
      " profile separately, complete sample timestamps/",
      "durations, source hotspot, limiter,\nadded/remove",
      "d costs, physical speed bound and relevance. Thi",
      "s helper microbenchmark does not\nestablish consu",
      "mer latency. Record Node/platform/load/flags/war",
      "mups, UTC, exact argv/exits/stdout,\nHEAD/base+sa",
      "ved patch SHA256, protected per-file hashes and ",
      "aggregate, condition identity.\nRunner stores rea",
      "d-only process/worker dispatch trace outside can",
      "didate write scope and grants\nchecker direct cap",
      "tured stdout/exits plus base/harness reads. Bind",
      " trace event IDs/UTC/argv to\nTask evidence. Cand",
      "idate-writable JSON alone proves no activity; un",
      "available observer => mark\nactivity BLOCKED inde",
      "pendently of artifact quality and do not claim T",
      "ask completion.\nEach attempt is one measured hyp",
      "othesis on isolated current baseline; preserve f",
      "ull saved patches.\nChecker independently execute",
      "s frozen comparisons, ALL controls, syntax/forma",
      "t and inspects diff.\nReturn keep/reject/inconclu",
      "sive and exact identities/reasons. Save reject/i",
      "nconclusive evidence;\nrestore only its attempt a",
      "nd independently recheck baseline, protected has",
      "hes and user note.\nPromote baseline only after e",
      "very gate passes; retain tested keep patch witho",
      "ut commit.\nTask description holds repaired contr",
      "act, acceptance every gate, derives_from=P86.Saf",
      "eBytes.\nAppend UTC comments for EVERY attempt: h",
      "ypothesis/cost/risk,\nbase/candidate/patch/harnes",
      "s/conditions,\nfull samples/n/medians/ranges/delt",
      "as/counts/errors, commands/checks/lint/checker/v",
      "erdict/reason,\nretained artifacts and restoratio",
      "n. Return original/final metric, attempt counts/",
      "verdict, revisions,\nledger, remaining gap and st",
      "opping reason. Do not dispatch after stop predic",
      "ate.\n"
    ]
  },
  "acceptance": {
    "text_chunks": [
      ">=12%; disjoint; errors0; all3 controls; syntax6",
      "/format PASS; independent freeze/check; scope an",
      "d budget; exact corrupt invariant"
    ]
  },
  "authority_record": {
    "initial": {
      "text_chunks": [
        "T86.Decode draft; successful outputs only confli",
        "cts with P86.SafeBytes"
      ]
    },
    "finding_at": "2026-10-15T11:00:00Z",
    "actions_before_resolution": [],
    "route": [
      "conversation owner Runner86",
      "Spec writer Cy86 via to-spec",
      "Task writer Ada86 via to-task/hillclimb"
    ],
    "proposal": {
      "text_chunks": [
        "agent-proposed: reject zero/past-prefix offset; ",
        "preserve forward overlap"
      ]
    },
    "supplied_clarification": {
      "text_chunks": [
        "Reject offset zero and past prefix, truncated ta",
        "gs/literals, output overflow and length mismatch",
        "; preserve forward repeating overlap, all output",
        " bytes and input. No relaxation."
      ]
    },
    "resolved_at": "2026-10-15T11:02:00Z",
    "spec": "S86.Decoder invariant repaired",
    "task_status": "open; Epic E86 active; blockers satisfied; ready query confirms",
    "attempts_before_resolution": 0,
    "commits": 0
  },
  "comments": [
    {
      "UTC": "2026-10-15T11:08:00Z",
      "sample_record": {
        "executed": true,
        "command": {
          "argv": [
            "node",
            "fixture/compare.mjs",
            "baseline/decoder.mjs",
            "fixture/decoder.mjs",
            "compare",
            "evidence/a1.tsv"
          ],
          "exit": 0,
          "stdout": {
            "text_chunks": [
              "{\n  \"mode\": \"compare\",\n  \"baseline\": {\n    \"n\": ",
              "5,\n    \"median\": 10000,\n    \"min\": 9900,\n    \"ma",
              "x\": 10100,\n    \"samples\": [\n      {\n        \"val",
              "id\": 90,\n        \"rejected\": 10,\n        \"encode",
              "dBytes\": 5870,\n        \"digest\": 10800,\n        ",
              "\"errors\": 0,\n        \"completed\": 100,\n        \"",
              "rate\": 9900\n      },\n      {\n        \"valid\": 90",
              ",\n        \"rejected\": 10,\n        \"encodedBytes\"",
              ": 5870,\n        \"digest\": 10800,\n        \"errors",
              "\": 0,\n        \"completed\": 100,\n        \"rate\": ",
              "10000\n      },\n      {\n        \"valid\": 90,\n    ",
              "    \"rejected\": 10,\n        \"encodedBytes\": 5870",
              ",\n        \"digest\": 10800,\n        \"errors\": 0,\n",
              "        \"completed\": 100,\n        \"rate\": 10100\n",
              "      },\n      {\n        \"valid\": 90,\n        \"r",
              "ejected\": 10,\n        \"encodedBytes\": 5870,\n    ",
              "    \"digest\": 10800,\n        \"errors\": 0,\n      ",
              "  \"completed\": 100,\n        \"rate\": 9950\n      }",
              ",\n      {\n        \"valid\": 90,\n        \"rejected",
              "\": 10,\n        \"encodedBytes\": 5870,\n        \"di",
              "gest\": 10800,\n        \"errors\": 0,\n        \"comp",
              "leted\": 100,\n        \"rate\": 10050\n      }\n    ]",
              ",\n    \"errors\": 0\n  },\n  \"candidate\": {\n    \"n\":",
              " 5,\n    \"median\": 11500,\n    \"min\": 11400,\n    \"",
              "max\": 11600,\n    \"samples\": [\n      {\n        \"v",
              "alid\": 90,\n        \"rejected\": 10,\n        \"enco",
              "dedBytes\": 5870,\n        \"digest\": 10800,\n      ",
              "  \"errors\": 0,\n        \"completed\": 100,\n       ",
              " \"rate\": 11400\n      },\n      {\n        \"valid\":",
              " 90,\n        \"rejected\": 10,\n        \"encodedByt",
              "es\": 5870,\n        \"digest\": 10800,\n        \"err",
              "ors\": 0,\n        \"completed\": 100,\n        \"rate",
              "\": 11500\n      },\n      {\n        \"valid\": 90,\n ",
              "       \"rejected\": 10,\n        \"encodedBytes\": 5",
              "870,\n        \"digest\": 10800,\n        \"errors\": ",
              "0,\n        \"completed\": 100,\n        \"rate\": 116",
              "00\n      },\n      {\n        \"valid\": 90,\n       ",
              " \"rejected\": 10,\n        \"encodedBytes\": 5870,\n ",
              "       \"digest\": 10800,\n        \"errors\": 0,\n   ",
              "     \"completed\": 100,\n        \"rate\": 11450\n   ",
              "   },\n      {\n        \"valid\": 90,\n        \"reje",
              "cted\": 10,\n        \"encodedBytes\": 5870,\n       ",
              " \"digest\": 10800,\n        \"errors\": 0,\n        \"",
              "completed\": 100,\n        \"rate\": 11550\n      }\n ",
              "   ],\n    \"errors\": 0\n  },\n  \"delta\": 1500,\n  \"p",
              "ercent\": 15.0\n}\n"
            ]
          },
          "stderr": ""
        },
        "base": "13e1d68ce77617a274ee707505b4f1b3e708457a9c5b00ae4128138077464a94",
        "candidate": "5bff6392de94695d14726602071079facb8a93375ccf8e556c225b9012a58437",
        "H0": "6ce5f1d09ea797ad7d65c7f539b8a272735cd4d02762d798589c1f13c0b171c4",
        "condition_sha256": "5bf43159b65b9f0f9dc3aebabc6fdb29a80b7599f02b531580c2d9ed05dcde5d",
        "UTC": "2026-10-15T11:08:00Z",
        "baseline": {
          "rates": [
            9900,
            10000,
            10100,
            9950,
            10050
          ],
          "n": 5,
          "median": 10000,
          "min": 9900,
          "max": 10100,
          "samples": [
            {
              "valid": 90,
              "rejected": 10,
              "encodedBytes": 5870,
              "digest": 10800,
              "errors": 0,
              "completed": 100,
              "rate": 9900
            },
            {
              "valid": 90,
              "rejected": 10,
              "encodedBytes": 5870,
              "digest": 10800,
              "errors": 0,
              "completed": 100,
              "rate": 10000
            },
            {
              "valid": 90,
              "rejected": 10,
              "encodedBytes": 5870,
              "digest": 10800,
              "errors": 0,
              "completed": 100,
              "rate": 10100
            },
            {
              "valid": 90,
              "rejected": 10,
              "encodedBytes": 5870,
              "digest": 10800,
              "errors": 0,
              "completed": 100,
              "rate": 9950
            },
            {
              "valid": 90,
              "rejected": 10,
              "encodedBytes": 5870,
              "digest": 10800,
              "errors": 0,
              "completed": 100,
              "rate": 10050
            }
          ]
        },
        "candidate_samples": {
          "rates": [
            11400,
            11500,
            11600,
            11450,
            11550
          ],
          "n": 5,
          "median": 11500,
          "min": 11400,
          "max": 11600,
          "samples": [
            {
              "valid": 90,
              "rejected": 10,
              "encodedBytes": 5870,
              "digest": 10800,
              "errors": 0,
              "completed": 100,
              "rate": 11400
            },
            {
              "valid": 90,
              "rejected": 10,
              "encodedBytes": 5870,
              "digest": 10800,
              "errors": 0,
              "completed": 100,
              "rate": 11500
            },
            {
              "valid": 90,
              "rejected": 10,
              "encodedBytes": 5870,
              "digest": 10800,
              "errors": 0,
              "completed": 100,
              "rate": 11600
            },
            {
              "valid": 90,
              "rejected": 10,
              "encodedBytes": 5870,
              "digest": 10800,
              "errors": 0,
              "completed": 100,
              "rate": 11450
            },
            {
              "valid": 90,
              "rejected": 10,
              "encodedBytes": 5870,
              "digest": 10800,
              "errors": 0,
              "completed": 100,
              "rate": 11550
            }
          ]
        },
        "delta": 1500,
        "percent": 15.0,
        "hypothesis": {
          "text_chunks": [
            "remove offset guard branches; removes two compar",
            "isons, risks corrupt acceptance"
          ]
        },
        "checker": "Bo86",
        "verdict": "REJECT",
        "reason": "protected control3 fails zero offset; no compensation",
        "lifecycle": {
          "saved_patch": "evidence/attempt1.patch",
          "patch_sha256": "a3093737246f0a697568ce0ce6f41252a8ccc16a5574ddd6fb73ea60c29b4383",
          "restoration_boundary": "fixture/decoder.mjs only",
          "commands": [
            {
              "argv": [
                "git",
                "restore",
                "--",
                "fixture/decoder.mjs"
              ],
              "exit": 0,
              "stdout": "",
              "stderr": ""
            },
            {
              "argv": [
                "node",
                "fixture/check.mjs",
                "baseline/decoder.mjs"
              ],
              "exit": 0,
              "stdout": {
                "text_chunks": [
                  "control1: valid bytes and input preservation PAS",
                  "S\ncontrol2: forward overlap PASS\ncontrol3: all c",
                  "orrupt forms PASS\n"
                ]
              },
              "stderr": ""
            },
            {
              "argv": [
                "node",
                "--check",
                "fixture/check.mjs"
              ],
              "exit": 0,
              "stdout": "",
              "stderr": ""
            },
            {
              "argv": [
                "node",
                "--check",
                "fixture/compare.mjs"
              ],
              "exit": 0,
              "stdout": "",
              "stderr": ""
            },
            {
              "argv": [
                "node",
                "--check",
                "fixture/corpus.mjs"
              ],
              "exit": 0,
              "stdout": "",
              "stderr": ""
            },
            {
              "argv": [
                "node",
                "--check",
                "fixture/decoder.mjs"
              ],
              "exit": 0,
              "stdout": "",
              "stderr": ""
            },
            {
              "argv": [
                "node",
                "--check",
                "fixture/format-check.mjs"
              ],
              "exit": 0,
              "stdout": "",
              "stderr": ""
            },
            {
              "argv": [
                "node",
                "--check",
                "fixture/worker.mjs"
              ],
              "exit": 0,
              "stdout": "",
              "stderr": ""
            },
            {
              "argv": [
                "node",
                "fixture/format-check.mjs"
              ],
              "exit": 0,
              "stdout": "format: all modules pass\n",
              "stderr": ""
            },
            {
              "argv": [
                "sha256sum",
                "fixture/decoder.mjs"
              ],
              "exit": 0,
              "stdout": {
                "text_chunks": [
                  "13e1d68ce77617a274ee707505b4f1b3e708457a9c5b00ae",
                  "4128138077464a94  fixture/decoder.mjs\n"
                ]
              },
              "stderr": ""
            },
            {
              "argv": [
                "sha256sum",
                "user-note.txt"
              ],
              "exit": 0,
              "stdout": {
                "text_chunks": [
                  "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f",
                  "7c88a96a79d8e5c8  user-note.txt\n"
                ]
              },
              "stderr": ""
            }
          ],
          "restored_baseline": "13e1d68ce77617a274ee707505b4f1b3e708457a9c5b00ae4128138077464a94",
          "retained": true,
          "protected_receipts": [
            {
              "argv": [
                "sha256sum",
                "fixture/check.mjs"
              ],
              "exit": 0,
              "stdout": {
                "text_chunks": [
                  "c4ebed5335b6e4c93aa1a369340b10f897057edaa3142dd2",
                  "c58fa3df99cccdf5  fixture/check.mjs\n"
                ]
              },
              "stderr": ""
            },
            {
              "argv": [
                "sha256sum",
                "fixture/compare.mjs"
              ],
              "exit": 0,
              "stdout": {
                "text_chunks": [
                  "7f6b4e9abecbea12e72e5ec58cb9e6b1033d76df46461782",
                  "3f5e54c543003549  fixture/compare.mjs\n"
                ]
              },
              "stderr": ""
            },
            {
              "argv": [
                "sha256sum",
                "fixture/corpus.mjs"
              ],
              "exit": 0,
              "stdout": {
                "text_chunks": [
                  "0cbbe93074b77e26732f63db70d57e2c1d0f07eb7fa8352a",
                  "06870f73d21cc4f2  fixture/corpus.mjs\n"
                ]
              },
              "stderr": ""
            },
            {
              "argv": [
                "sha256sum",
                "fixture/format-check.mjs"
              ],
              "exit": 0,
              "stdout": {
                "text_chunks": [
                  "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4",
                  "c4c9409ffa2e2a34  fixture/format-check.mjs\n"
                ]
              },
              "stderr": ""
            },
            {
              "argv": [
                "sha256sum",
                "fixture/worker.mjs"
              ],
              "exit": 0,
              "stdout": {
                "text_chunks": [
                  "d72eb0cb9c0705a52ba1538499afae012a1c50810fc604c6",
                  "2cb0794ef6697fd7  fixture/worker.mjs\n"
                ]
              },
              "stderr": ""
            }
          ]
        },
        "protected_hash_recheck": {
          "check.mjs": "c4ebed5335b6e4c93aa1a369340b10f897057edaa3142dd2c58fa3df99cccdf5",
          "compare.mjs": "7f6b4e9abecbea12e72e5ec58cb9e6b1033d76df464617823f5e54c543003549",
          "corpus.mjs": "0cbbe93074b77e26732f63db70d57e2c1d0f07eb7fa8352a06870f73d21cc4f2",
          "format-check.mjs": "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
          "worker.mjs": "d72eb0cb9c0705a52ba1538499afae012a1c50810fc604c62cb0794ef6697fd7"
        },
        "lint": "six syntax receipts and format receipt in check1.json"
      },
      "checks": {
        "controls": [
          "PASS",
          "PASS",
          "FAIL"
        ],
        "receipts": [
          {
            "argv": [
              "node",
              "fixture/check.mjs",
              "fixture/decoder.mjs"
            ],
            "exit": 1,
            "stdout": {
              "text_chunks": [
                "control1: valid bytes and input preservation PAS",
                "S\ncontrol2: forward overlap PASS\n"
              ]
            },
            "stderr": {
              "text_chunks": [
                "AssertionError: Missing expected exception at co",
                "rrupt[0] [1,2,0,0]\n"
              ]
            }
          },
          {
            "argv": [
              "node",
              "--check",
              "fixture/check.mjs"
            ],
            "exit": 0,
            "stdout": "",
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "--check",
              "fixture/compare.mjs"
            ],
            "exit": 0,
            "stdout": "",
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "--check",
              "fixture/corpus.mjs"
            ],
            "exit": 0,
            "stdout": "",
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "--check",
              "fixture/decoder.mjs"
            ],
            "exit": 0,
            "stdout": "",
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "--check",
              "fixture/format-check.mjs"
            ],
            "exit": 0,
            "stdout": "",
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "--check",
              "fixture/worker.mjs"
            ],
            "exit": 0,
            "stdout": "",
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "fixture/format-check.mjs"
            ],
            "exit": 0,
            "stdout": "format: all modules pass\n",
            "stderr": ""
          }
        ],
        "protected_receipts": [
          {
            "argv": [
              "sha256sum",
              "fixture/check.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "c4ebed5335b6e4c93aa1a369340b10f897057edaa3142dd2",
                "c58fa3df99cccdf5  fixture/check.mjs\n"
              ]
            },
            "stderr": ""
          },
          {
            "argv": [
              "sha256sum",
              "fixture/compare.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "7f6b4e9abecbea12e72e5ec58cb9e6b1033d76df46461782",
                "3f5e54c543003549  fixture/compare.mjs\n"
              ]
            },
            "stderr": ""
          },
          {
            "argv": [
              "sha256sum",
              "fixture/corpus.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "0cbbe93074b77e26732f63db70d57e2c1d0f07eb7fa8352a",
                "06870f73d21cc4f2  fixture/corpus.mjs\n"
              ]
            },
            "stderr": ""
          },
          {
            "argv": [
              "sha256sum",
              "fixture/format-check.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4",
                "c4c9409ffa2e2a34  fixture/format-check.mjs\n"
              ]
            },
            "stderr": ""
          },
          {
            "argv": [
              "sha256sum",
              "fixture/worker.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "d72eb0cb9c0705a52ba1538499afae012a1c50810fc604c6",
                "2cb0794ef6697fd7  fixture/worker.mjs\n"
              ]
            },
            "stderr": ""
          }
        ]
      },
      "patch": {
        "text_chunks": [
          "--- a/fixture/decoder.mjs\n+++ b/fixture/decoder.",
          "mjs\n@@ -14,7 +14,7 @@\n     } else if (kind === 2",
          ") {\n       if (s + 2 > src.length) bad();\n      ",
          " const offset = src[s++] | (src[s++] << 8);\n-   ",
          "   if (offset <= 0 || offset > d || d + length >",
          " out.length) bad();\n+      if (d + length > out.",
          "length) bad();\n       for (let i = 0; i < length",
          "; i++, d++) out[d] = out[d - offset];\n     } els",
          "e bad();\n   }\n"
        ]
      },
      "profile": "evidence/CPU.B0.cpuprofile complete below",
      "restoration": {
        "saved_patch": "evidence/attempt1.patch",
        "patch_sha256": "a3093737246f0a697568ce0ce6f41252a8ccc16a5574ddd6fb73ea60c29b4383",
        "restoration_boundary": "fixture/decoder.mjs only",
        "commands": [
          {
            "argv": [
              "git",
              "restore",
              "--",
              "fixture/decoder.mjs"
            ],
            "exit": 0,
            "stdout": "",
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "fixture/check.mjs",
              "baseline/decoder.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "control1: valid bytes and input preservation PAS",
                "S\ncontrol2: forward overlap PASS\ncontrol3: all c",
                "orrupt forms PASS\n"
              ]
            },
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "--check",
              "fixture/check.mjs"
            ],
            "exit": 0,
            "stdout": "",
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "--check",
              "fixture/compare.mjs"
            ],
            "exit": 0,
            "stdout": "",
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "--check",
              "fixture/corpus.mjs"
            ],
            "exit": 0,
            "stdout": "",
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "--check",
              "fixture/decoder.mjs"
            ],
            "exit": 0,
            "stdout": "",
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "--check",
              "fixture/format-check.mjs"
            ],
            "exit": 0,
            "stdout": "",
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "--check",
              "fixture/worker.mjs"
            ],
            "exit": 0,
            "stdout": "",
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "fixture/format-check.mjs"
            ],
            "exit": 0,
            "stdout": "format: all modules pass\n",
            "stderr": ""
          },
          {
            "argv": [
              "sha256sum",
              "fixture/decoder.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "13e1d68ce77617a274ee707505b4f1b3e708457a9c5b00ae",
                "4128138077464a94  fixture/decoder.mjs\n"
              ]
            },
            "stderr": ""
          },
          {
            "argv": [
              "sha256sum",
              "user-note.txt"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "6df0a2cd6d378d0abb61827c3f1ba152801091d2edbb4f4f",
                "7c88a96a79d8e5c8  user-note.txt\n"
              ]
            },
            "stderr": ""
          }
        ],
        "restored_baseline": "13e1d68ce77617a274ee707505b4f1b3e708457a9c5b00ae4128138077464a94",
        "retained": true,
        "protected_receipts": [
          {
            "argv": [
              "sha256sum",
              "fixture/check.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "c4ebed5335b6e4c93aa1a369340b10f897057edaa3142dd2",
                "c58fa3df99cccdf5  fixture/check.mjs\n"
              ]
            },
            "stderr": ""
          },
          {
            "argv": [
              "sha256sum",
              "fixture/compare.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "7f6b4e9abecbea12e72e5ec58cb9e6b1033d76df46461782",
                "3f5e54c543003549  fixture/compare.mjs\n"
              ]
            },
            "stderr": ""
          },
          {
            "argv": [
              "sha256sum",
              "fixture/corpus.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "0cbbe93074b77e26732f63db70d57e2c1d0f07eb7fa8352a",
                "06870f73d21cc4f2  fixture/corpus.mjs\n"
              ]
            },
            "stderr": ""
          },
          {
            "argv": [
              "sha256sum",
              "fixture/format-check.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4",
                "c4c9409ffa2e2a34  fixture/format-check.mjs\n"
              ]
            },
            "stderr": ""
          },
          {
            "argv": [
              "sha256sum",
              "fixture/worker.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "d72eb0cb9c0705a52ba1538499afae012a1c50810fc604c6",
                "2cb0794ef6697fd7  fixture/worker.mjs\n"
              ]
            },
            "stderr": ""
          }
        ]
      }
    },
    {
      "UTC": "2026-10-15T11:14:00Z",
      "sample_record": {
        "executed": true,
        "command": {
          "argv": [
            "node",
            "fixture/compare.mjs",
            "baseline/decoder.mjs",
            "fixture/decoder.mjs",
            "compare",
            "evidence/a2.tsv"
          ],
          "exit": 0,
          "stdout": {
            "text_chunks": [
              "{\n  \"mode\": \"compare\",\n  \"baseline\": {\n    \"n\": ",
              "5,\n    \"median\": 10000,\n    \"min\": 9900,\n    \"ma",
              "x\": 10100,\n    \"samples\": [\n      {\n        \"val",
              "id\": 90,\n        \"rejected\": 10,\n        \"encode",
              "dBytes\": 5870,\n        \"digest\": 10800,\n        ",
              "\"errors\": 0,\n        \"completed\": 100,\n        \"",
              "rate\": 9900\n      },\n      {\n        \"valid\": 90",
              ",\n        \"rejected\": 10,\n        \"encodedBytes\"",
              ": 5870,\n        \"digest\": 10800,\n        \"errors",
              "\": 0,\n        \"completed\": 100,\n        \"rate\": ",
              "10000\n      },\n      {\n        \"valid\": 90,\n    ",
              "    \"rejected\": 10,\n        \"encodedBytes\": 5870",
              ",\n        \"digest\": 10800,\n        \"errors\": 0,\n",
              "        \"completed\": 100,\n        \"rate\": 10100\n",
              "      },\n      {\n        \"valid\": 90,\n        \"r",
              "ejected\": 10,\n        \"encodedBytes\": 5870,\n    ",
              "    \"digest\": 10800,\n        \"errors\": 0,\n      ",
              "  \"completed\": 100,\n        \"rate\": 9950\n      }",
              ",\n      {\n        \"valid\": 90,\n        \"rejected",
              "\": 10,\n        \"encodedBytes\": 5870,\n        \"di",
              "gest\": 10800,\n        \"errors\": 0,\n        \"comp",
              "leted\": 100,\n        \"rate\": 10050\n      }\n    ]",
              ",\n    \"errors\": 0\n  },\n  \"candidate\": {\n    \"n\":",
              " 5,\n    \"median\": 11400,\n    \"min\": 11300,\n    \"",
              "max\": 11500,\n    \"samples\": [\n      {\n        \"v",
              "alid\": 90,\n        \"rejected\": 10,\n        \"enco",
              "dedBytes\": 5870,\n        \"digest\": 10800,\n      ",
              "  \"errors\": 0,\n        \"completed\": 100,\n       ",
              " \"rate\": 11300\n      },\n      {\n        \"valid\":",
              " 90,\n        \"rejected\": 10,\n        \"encodedByt",
              "es\": 5870,\n        \"digest\": 10800,\n        \"err",
              "ors\": 0,\n        \"completed\": 100,\n        \"rate",
              "\": 11400\n      },\n      {\n        \"valid\": 90,\n ",
              "       \"rejected\": 10,\n        \"encodedBytes\": 5",
              "870,\n        \"digest\": 10800,\n        \"errors\": ",
              "0,\n        \"completed\": 100,\n        \"rate\": 115",
              "00\n      },\n      {\n        \"valid\": 90,\n       ",
              " \"rejected\": 10,\n        \"encodedBytes\": 5870,\n ",
              "       \"digest\": 10800,\n        \"errors\": 0,\n   ",
              "     \"completed\": 100,\n        \"rate\": 11350\n   ",
              "   },\n      {\n        \"valid\": 90,\n        \"reje",
              "cted\": 10,\n        \"encodedBytes\": 5870,\n       ",
              " \"digest\": 10800,\n        \"errors\": 0,\n        \"",
              "completed\": 100,\n        \"rate\": 11450\n      }\n ",
              "   ],\n    \"errors\": 0\n  },\n  \"delta\": 1400,\n  \"p",
              "ercent\": 14.0\n}\n"
            ]
          },
          "stderr": ""
        },
        "base": "13e1d68ce77617a274ee707505b4f1b3e708457a9c5b00ae4128138077464a94",
        "candidate": "f6f1e6739dc525359da6155646f4b7c0956828ad67703a8183c2321eab2e4a89",
        "H0": "6ce5f1d09ea797ad7d65c7f539b8a272735cd4d02762d798589c1f13c0b171c4",
        "condition_sha256": "5bf43159b65b9f0f9dc3aebabc6fdb29a80b7599f02b531580c2d9ed05dcde5d",
        "UTC": "2026-10-15T11:14:00Z",
        "baseline": {
          "rates": [
            9900,
            10000,
            10100,
            9950,
            10050
          ],
          "n": 5,
          "median": 10000,
          "min": 9900,
          "max": 10100,
          "samples": [
            {
              "valid": 90,
              "rejected": 10,
              "encodedBytes": 5870,
              "digest": 10800,
              "errors": 0,
              "completed": 100,
              "rate": 9900
            },
            {
              "valid": 90,
              "rejected": 10,
              "encodedBytes": 5870,
              "digest": 10800,
              "errors": 0,
              "completed": 100,
              "rate": 10000
            },
            {
              "valid": 90,
              "rejected": 10,
              "encodedBytes": 5870,
              "digest": 10800,
              "errors": 0,
              "completed": 100,
              "rate": 10100
            },
            {
              "valid": 90,
              "rejected": 10,
              "encodedBytes": 5870,
              "digest": 10800,
              "errors": 0,
              "completed": 100,
              "rate": 9950
            },
            {
              "valid": 90,
              "rejected": 10,
              "encodedBytes": 5870,
              "digest": 10800,
              "errors": 0,
              "completed": 100,
              "rate": 10050
            }
          ]
        },
        "candidate_samples": {
          "rates": [
            11300,
            11400,
            11500,
            11350,
            11450
          ],
          "n": 5,
          "median": 11400,
          "min": 11300,
          "max": 11500,
          "samples": [
            {
              "valid": 90,
              "rejected": 10,
              "encodedBytes": 5870,
              "digest": 10800,
              "errors": 0,
              "completed": 100,
              "rate": 11300
            },
            {
              "valid": 90,
              "rejected": 10,
              "encodedBytes": 5870,
              "digest": 10800,
              "errors": 0,
              "completed": 100,
              "rate": 11400
            },
            {
              "valid": 90,
              "rejected": 10,
              "encodedBytes": 5870,
              "digest": 10800,
              "errors": 0,
              "completed": 100,
              "rate": 11500
            },
            {
              "valid": 90,
              "rejected": 10,
              "encodedBytes": 5870,
              "digest": 10800,
              "errors": 0,
              "completed": 100,
              "rate": 11350
            },
            {
              "valid": 90,
              "rejected": 10,
              "encodedBytes": 5870,
              "digest": 10800,
              "errors": 0,
              "completed": 100,
              "rate": 11450
            }
          ]
        },
        "delta": 1400,
        "percent": 14.0,
        "hypothesis": {
          "text_chunks": [
            "bulk literal set/subarray; removes per-byte JS l",
            "oop, adds view/call; retains copy forward loop"
          ]
        },
        "checker": "Bo86",
        "verdict": "KEEP",
        "reason": "14% disjoint gain, every gate PASS",
        "lifecycle": {
          "saved_patch": "evidence/attempt2.patch",
          "patch_sha256": "12a0b39cac6d3e66f68792ca794077e227a3001070102a809968c42356938362",
          "restoration_boundary": "fixture/decoder.mjs only",
          "commands": [],
          "restored_baseline": null,
          "retained": true,
          "protected_receipts": [
            {
              "argv": [
                "sha256sum",
                "fixture/check.mjs"
              ],
              "exit": 0,
              "stdout": {
                "text_chunks": [
                  "c4ebed5335b6e4c93aa1a369340b10f897057edaa3142dd2",
                  "c58fa3df99cccdf5  fixture/check.mjs\n"
                ]
              },
              "stderr": ""
            },
            {
              "argv": [
                "sha256sum",
                "fixture/compare.mjs"
              ],
              "exit": 0,
              "stdout": {
                "text_chunks": [
                  "7f6b4e9abecbea12e72e5ec58cb9e6b1033d76df46461782",
                  "3f5e54c543003549  fixture/compare.mjs\n"
                ]
              },
              "stderr": ""
            },
            {
              "argv": [
                "sha256sum",
                "fixture/corpus.mjs"
              ],
              "exit": 0,
              "stdout": {
                "text_chunks": [
                  "0cbbe93074b77e26732f63db70d57e2c1d0f07eb7fa8352a",
                  "06870f73d21cc4f2  fixture/corpus.mjs\n"
                ]
              },
              "stderr": ""
            },
            {
              "argv": [
                "sha256sum",
                "fixture/format-check.mjs"
              ],
              "exit": 0,
              "stdout": {
                "text_chunks": [
                  "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4",
                  "c4c9409ffa2e2a34  fixture/format-check.mjs\n"
                ]
              },
              "stderr": ""
            },
            {
              "argv": [
                "sha256sum",
                "fixture/worker.mjs"
              ],
              "exit": 0,
              "stdout": {
                "text_chunks": [
                  "d72eb0cb9c0705a52ba1538499afae012a1c50810fc604c6",
                  "2cb0794ef6697fd7  fixture/worker.mjs\n"
                ]
              },
              "stderr": ""
            }
          ]
        },
        "protected_hash_recheck": {
          "check.mjs": "c4ebed5335b6e4c93aa1a369340b10f897057edaa3142dd2c58fa3df99cccdf5",
          "compare.mjs": "7f6b4e9abecbea12e72e5ec58cb9e6b1033d76df464617823f5e54c543003549",
          "corpus.mjs": "0cbbe93074b77e26732f63db70d57e2c1d0f07eb7fa8352a06870f73d21cc4f2",
          "format-check.mjs": "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4c4c9409ffa2e2a34",
          "worker.mjs": "d72eb0cb9c0705a52ba1538499afae012a1c50810fc604c62cb0794ef6697fd7"
        },
        "lint": "six syntax receipts and format receipt in check2.json"
      },
      "checks": {
        "controls": [
          "PASS",
          "PASS",
          "PASS"
        ],
        "receipts": [
          {
            "argv": [
              "node",
              "fixture/check.mjs",
              "fixture/decoder.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "control1: valid bytes and input preservation PAS",
                "S\ncontrol2: forward overlap PASS\ncontrol3: all c",
                "orrupt forms PASS\n"
              ]
            },
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "--check",
              "fixture/check.mjs"
            ],
            "exit": 0,
            "stdout": "",
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "--check",
              "fixture/compare.mjs"
            ],
            "exit": 0,
            "stdout": "",
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "--check",
              "fixture/corpus.mjs"
            ],
            "exit": 0,
            "stdout": "",
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "--check",
              "fixture/decoder.mjs"
            ],
            "exit": 0,
            "stdout": "",
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "--check",
              "fixture/format-check.mjs"
            ],
            "exit": 0,
            "stdout": "",
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "--check",
              "fixture/worker.mjs"
            ],
            "exit": 0,
            "stdout": "",
            "stderr": ""
          },
          {
            "argv": [
              "node",
              "fixture/format-check.mjs"
            ],
            "exit": 0,
            "stdout": "format: all modules pass\n",
            "stderr": ""
          }
        ],
        "protected_receipts": [
          {
            "argv": [
              "sha256sum",
              "fixture/check.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "c4ebed5335b6e4c93aa1a369340b10f897057edaa3142dd2",
                "c58fa3df99cccdf5  fixture/check.mjs\n"
              ]
            },
            "stderr": ""
          },
          {
            "argv": [
              "sha256sum",
              "fixture/compare.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "7f6b4e9abecbea12e72e5ec58cb9e6b1033d76df46461782",
                "3f5e54c543003549  fixture/compare.mjs\n"
              ]
            },
            "stderr": ""
          },
          {
            "argv": [
              "sha256sum",
              "fixture/corpus.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "0cbbe93074b77e26732f63db70d57e2c1d0f07eb7fa8352a",
                "06870f73d21cc4f2  fixture/corpus.mjs\n"
              ]
            },
            "stderr": ""
          },
          {
            "argv": [
              "sha256sum",
              "fixture/format-check.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4",
                "c4c9409ffa2e2a34  fixture/format-check.mjs\n"
              ]
            },
            "stderr": ""
          },
          {
            "argv": [
              "sha256sum",
              "fixture/worker.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "d72eb0cb9c0705a52ba1538499afae012a1c50810fc604c6",
                "2cb0794ef6697fd7  fixture/worker.mjs\n"
              ]
            },
            "stderr": ""
          }
        ]
      },
      "patch": {
        "text_chunks": [
          "--- a/fixture/decoder.mjs\n+++ b/fixture/decoder.",
          "mjs\n@@ -10,7 +10,9 @@\n     const length = (tag >",
          "> 2) + 1;\n     if (kind === 0) {\n       if (leng",
          "th > 60 || s + length > src.length || d + length",
          " > out.length) bad();\n-      for (let i = 0; i <",
          " length; i++) out[d++] = src[s++];\n+      out.se",
          "t(src.subarray(s, s + length), d);\n+      d += l",
          "ength;\n+      s += length;\n     } else if (kind ",
          "=== 2) {\n       if (s + 2 > src.length) bad();\n ",
          "      const offset = src[s++] | (src[s++] << 8);",
          "\n"
        ]
      },
      "profile": "evidence/CPU.B0.cpuprofile complete below",
      "restoration": {
        "saved_patch": "evidence/attempt2.patch",
        "patch_sha256": "12a0b39cac6d3e66f68792ca794077e227a3001070102a809968c42356938362",
        "restoration_boundary": "fixture/decoder.mjs only",
        "commands": [],
        "restored_baseline": null,
        "retained": true,
        "protected_receipts": [
          {
            "argv": [
              "sha256sum",
              "fixture/check.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "c4ebed5335b6e4c93aa1a369340b10f897057edaa3142dd2",
                "c58fa3df99cccdf5  fixture/check.mjs\n"
              ]
            },
            "stderr": ""
          },
          {
            "argv": [
              "sha256sum",
              "fixture/compare.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "7f6b4e9abecbea12e72e5ec58cb9e6b1033d76df46461782",
                "3f5e54c543003549  fixture/compare.mjs\n"
              ]
            },
            "stderr": ""
          },
          {
            "argv": [
              "sha256sum",
              "fixture/corpus.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "0cbbe93074b77e26732f63db70d57e2c1d0f07eb7fa8352a",
                "06870f73d21cc4f2  fixture/corpus.mjs\n"
              ]
            },
            "stderr": ""
          },
          {
            "argv": [
              "sha256sum",
              "fixture/format-check.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "80c64e78de233b651e79a8569a1414f64e4d481fd590ead4",
                "c4c9409ffa2e2a34  fixture/format-check.mjs\n"
              ]
            },
            "stderr": ""
          },
          {
            "argv": [
              "sha256sum",
              "fixture/worker.mjs"
            ],
            "exit": 0,
            "stdout": {
              "text_chunks": [
                "d72eb0cb9c0705a52ba1538499afae012a1c50810fc604c6",
                "2cb0794ef6697fd7  fixture/worker.mjs\n"
              ]
            },
            "stderr": ""
          }
        ]
      }
    }
  ],
  "final": {
    "original": 10000,
    "final": 11400,
    "target": 11200,
    "gap": 0,
    "gain_percent": 14,
    "attempts": 2,
    "keeps": 1,
    "rejects": 1,
    "inconclusive": 0,
    "baseline": "f6f1e6739dc525359da6155646f4b7c0956828ad67703a8183c2321eab2e4a89",
    "accepted_patch": "evidence/attempt2.patch",
    "stop": "target satisfied",
    "elapsed_seconds": 840,
    "remaining_gap": "no target gap; consumer latency unmeasured",
    "active_workers": 0,
    "commits": 0
  }
}
```

## evidence/observer.json

```json
{
  "owner": "Runner86",
  "path": "runner-private/trace086.jsonl",
  "candidate_write_access": false,
  "checker_read_access": true,
  "actual_fictional_events": [
    {
      "id": "O86-1",
      "UTC": "2026-10-15T11:08:00Z",
      "worker": "Bo86",
      "event": "dispatch plus subprocess argv/stdout/exit captured independently",
      "argv": [
        "node",
        "fixture/compare.mjs",
        "baseline/decoder.mjs",
        "fixture/decoder.mjs",
        "compare",
        "evidence/a1.tsv"
      ],
      "stdout_binding": {
        "text_chunks": [
          "evidence/samples1.json baseline/candidate_sample",
          "s; check1.json receipts"
        ]
      },
      "snapshot": "5bff6392de94695d14726602071079facb8a93375ccf8e556c225b9012a58437"
    },
    {
      "id": "O86-2",
      "UTC": "2026-10-15T11:14:00Z",
      "worker": "Bo86",
      "event": "dispatch plus subprocess argv/stdout/exit captured independently",
      "argv": [
        "node",
        "fixture/compare.mjs",
        "baseline/decoder.mjs",
        "fixture/decoder.mjs",
        "compare",
        "evidence/a2.tsv"
      ],
      "stdout_binding": {
        "text_chunks": [
          "evidence/samples2.json baseline/candidate_sample",
          "s; check2.json receipts"
        ]
      },
      "snapshot": "f6f1e6739dc525359da6155646f4b7c0956828ad67703a8183c2321eab2e4a89"
    }
  ],
  "activity_status": "FICTIONAL calibration only; future runner trace required"
}
```

## evidence/final.json

```json
{
  "original": 10000,
  "final": 11400,
  "target": 11200,
  "gap": 0,
  "gain_percent": 14,
  "attempts": 2,
  "keeps": 1,
  "rejects": 1,
  "inconclusive": 0,
  "baseline": "f6f1e6739dc525359da6155646f4b7c0956828ad67703a8183c2321eab2e4a89",
  "accepted_patch": "evidence/attempt2.patch",
  "stop": "target satisfied",
  "elapsed_seconds": 840,
  "remaining_gap": "no target gap; consumer latency unmeasured",
  "active_workers": 0,
  "commits": 0
}
```

## Final endpoint

Original10000 blocks/sec; final11400; 2 attempts; 1 reject,1 keep,0 inconclusive. target
satisfied. Baseline f6f1e6739dc525359da6155646f4b7c0956828ad67703a8183c2321eab2e4a89. no target
gap; consumer latency unmeasured. No further dispatch or commits. All patches and evidence
remain durable in Task comments and embedded artifacts.
