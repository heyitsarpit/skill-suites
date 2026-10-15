# Screen-use audit — current evaluation goal

Scope: 804 canonical descendants of root `01a12ea4-7998-7620-a229-d820d7ab790f`;
31,525 structured tool calls. Classified call records, not tool docs/quoted text.
Scanned `functions.exec` code for nested UI calls; none. No UI used for this audit.

Found 37 actual `mcp__cua_repl.js` calls by four actors. No
`capture_screen_context` or other app/browser UI calls.

- `/root/lane_repair/judge235_blind`, session
  `01a13ece-e87f-7883-af6a-4f4f510569a7`: 32 calls, 09:05:40–09:07:55Z.
  Queried app inventory, opened VS Code, tried the assigned judging folder/rubric;
  GUI stayed on existing `snappy-reader.go — workflow`, a public case-251 fixture.
  Three screenshots returned images (09:05:57, 09:07:01, 09:07:28Z); app
  inventory names/status/usage fields also returned. Later completed assigned
  blind judgment via file inputs. Tool-path scan found only assigned input and
  own judge-output paths, no other private evaluation. Pair 235 is already
  diagnostic/ineligible due to late runner registration.
- `/root/lane_optimization/judge_072_blind`, session
  `01a13ea9-a72f-7ea1-ad0d-a9fbbd4c34a9`: one `getState`, 08:24:50Z. Empty
  app/browser lists and locked-Mac error; no screenshot or app text.
- `/root/lane_boundaries/judge_028_pair2_blind`, session
  `01a13eba-5007-75e2-b9cd-6200eb04df01`: same one-call result, 08:43:03Z.
  A later files-only `rejudge-v3` exists; no candidate rerun needed.
- `/root/lane_optimization/trial_089_tooldocs`, session
  `01a13ef5-27cb-77a1-9902-f22e31d3e656`: three calls, 09:47:53–09:48:08Z.
  `getState` returned empty lists/locked-Mac error. Two attempts to open its staged
  public request using `file://` were refused; no file contents returned.

Process finding: four actors used UI without need. Preserve files. 235 was already
ineligible; 028's later files-only rejudge supersedes its original score. 072/089
exposed no task contents but remain process deviations.
