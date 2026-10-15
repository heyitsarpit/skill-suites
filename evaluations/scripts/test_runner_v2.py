import hashlib
import gzip
import json
from contextlib import redirect_stdout
from datetime import datetime, timedelta, timezone
from io import StringIO
from pathlib import Path
import tempfile
import unittest

import runner as legacy_runner
import runner_v2 as runner


class RunnerV2Tests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.case = self.base / "case"
        (self.case / "public").mkdir(parents=True)
        (self.case / "private").mkdir()
        (self.case / "public/request.md").write_text("request\n")
        (self.case / "private/rubric.md").write_text("four criteria\n")
        (self.case / "case.json").write_text(json.dumps({
            "case_id": "four-criterion-case", "public_files": ["public/request.md"],
            "private_files": ["private/rubric.md"]}))
        files = []
        for path in sorted(p for p in self.case.rglob("*") if p.is_file()):
            data = path.read_bytes()
            files.append({"path": path.relative_to(self.case).as_posix(),
                          "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
        aggregate = hashlib.sha256()
        for item in files:
            aggregate.update(item["path"].encode() + b"\0" +
                             (self.case / item["path"]).read_bytes() + b"\0")
        self.freeze = self.base / "freeze.json"
        self.freeze.write_text(json.dumps({"files": files,
                                           "case_sha256": aggregate.hexdigest()}))
        self.methods = self.base / "methods"
        (self.methods / "to-spec/references").mkdir(parents=True)
        (self.methods / "to-spec/SKILL.md").write_text("method\n")
        (self.methods / "to-spec/references/example.md").write_text("public syntax example\n")
        self.context = self.base / "context"
        self.context.mkdir()
        (self.context / "syntax.md").write_text("format\n")
        self.runs = self.base / "evaluation-runs"
        self.run_id = "v2-run"

    def tearDown(self):
        self.temp.cleanup()

    def prepare(self, windows=None, criteria_count=4):
        args = type("Args", (), {
            "run_id": self.run_id, "case": str(self.case), "freeze": str(self.freeze),
            "arm": [("control", None), ("guided", self.methods)],
            "shared_dir": str(self.context), "budget_bytes": 250_000,
            "runs_root": str(self.runs), "criteria_count": criteria_count,
            "window_seconds": windows or [],
        })()
        with redirect_stdout(StringIO()):
            runner.prepare(args)
        return self.runs / self.run_id

    def rewrite_freeze(self):
        metadata = json.loads((self.case / "case.json").read_text())
        files = []
        paths = sorted(p.relative_to(self.case).as_posix()
                       for p in self.case.rglob("*") if p.is_file())
        for rel in paths:
            data = (self.case / rel).read_bytes()
            files.append({"path": rel, "bytes": len(data),
                          "sha256": hashlib.sha256(data).hexdigest()})
        aggregate = hashlib.sha256()
        for item in files:
            aggregate.update(item["path"].encode() + b"\0" +
                             (self.case / item["path"]).read_bytes() + b"\0")
        self.freeze.write_text(json.dumps({"files": files,
                                           "case_sha256": aggregate.hexdigest()}))

    def start_freeze_pair(self, run, engine=runner):
        now = datetime.now(timezone.utc)
        frozen = {}
        for label in ("control", "guided"):
            start_args = type("Args", (), {"run_id": self.run_id, "arm": label,
                "ack_at": engine.iso(now - timedelta(seconds=1)),
                "runs_root": str(self.runs)})()
            with redirect_stdout(StringIO()):
                engine.start(start_args)
            (run / f"arms/{label}/workspace/output/result.md").write_text("complete\n")
            freeze_args = type("Args", (), {"run_id": self.run_id, "arm": label,
                "stopped_at": engine.iso(datetime.now(timezone.utc)), "status": "complete",
                "reason": "", "parent_thread_id": None, "agent_path": None,
                "sessions_root": str(self.base / "sessions"), "runs_root": str(self.runs)})()
            with redirect_stdout(StringIO()):
                engine.freeze(freeze_args)
            frozen[label] = json.loads((run / f"arms/{label}/freeze.json").read_text())
        return frozen

    def test_four_criterion_judgment_and_custom_window_are_bound(self):
        run = self.prepare(windows=[("guided", 2100)], criteria_count=4)
        manifest = json.loads((run / "manifest.json").read_text())
        self.assertEqual(manifest["criteria_count"], 4)
        self.assertEqual(manifest["arms"]["control"]["window_seconds"], 480)
        self.assertEqual(manifest["arms"]["guided"]["window_seconds"], 2100)
        frozen = self.start_freeze_pair(run)
        manifest = json.loads((run / "manifest.json").read_text())
        for label in ("control", "guided"):
            criteria = self.base / f"{label}-criteria.json"
            criteria.write_text(json.dumps({f"criterion-{i}": {
                "score": "par", "evidence": "observed"} for i in range(4)}))
            started = manifest["arms"][label]["started"]
            args = type("Args", (), {"run_id": self.run_id, "arm": label,
                "output_sha256": frozen[label]["output_sha256"],
                "judge_ack_at": runner.iso(datetime.now(timezone.utc) - timedelta(seconds=1)),
                "judge_cutoff_at": runner.iso(datetime.now(timezone.utc) + timedelta(minutes=3)),
                "judge_status": "complete", "criteria_json": str(criteria),
                "rating": "pass", "notes": "", "runs_root": str(self.runs)})()
            with redirect_stdout(StringIO()):
                runner.judge(args)
            verdict = json.loads((run / f"judgments/{label}.json").read_text())
            self.assertEqual(verdict["criteria_count"], 4)
            self.assertEqual(verdict["expected_criteria_count"], 4)
            self.assertIn("window_seconds", started)
            elapsed = runner.utc(started["deadline"]) - runner.utc(started["ack_at"])
            self.assertEqual(elapsed.total_seconds(), manifest["arms"][label]["window_seconds"])

    def test_nine_criterion_judgment_passes_and_ten_is_rejected(self):
        defaults = runner.build_parser().parse_args(["prepare", "default-run",
            "--case", str(self.case), "--freeze", str(self.freeze),
            "--arm", "control=none", "--arm", "guided=none"])
        self.assertEqual(defaults.criteria_count, 5)
        with self.assertRaisesRegex(ValueError, "between 3 and 9"):
            self.prepare(criteria_count=10)
        self.assertFalse((self.runs / self.run_id).exists())
        run = self.prepare(criteria_count=9)
        frozen = self.start_freeze_pair(run)
        manifest = json.loads((run / "manifest.json").read_text())
        self.assertEqual(manifest["criteria_count"], 9)
        for label in ("control", "guided"):
            criteria = self.base / f"{label}-nine-criteria.json"
            criteria.write_text(json.dumps({f"criterion-{i}": {
                "score": "par", "evidence": "observed"} for i in range(9)}))
            now = datetime.now(timezone.utc)
            args = type("Args", (), {"run_id": self.run_id, "arm": label,
                "output_sha256": frozen[label]["output_sha256"],
                "judge_ack_at": runner.iso(now - timedelta(seconds=1)),
                "judge_cutoff_at": runner.iso(now + timedelta(minutes=3)),
                "judge_status": "complete", "criteria_json": str(criteria),
                "rating": "pass", "notes": "", "runs_root": str(self.runs)})()
            with redirect_stdout(StringIO()):
                runner.judge(args)
            verdict = json.loads((run / f"judgments/{label}.json").read_text())
            self.assertEqual(verdict["expected_criteria_count"], 9)
            self.assertEqual(verdict["criteria_count"], 9)
            self.assertTrue(verdict["eligible_for_comparison"])

    def test_private_evaluation_authoring_bundle_rejected_but_syntax_example_allowed(self):
        self.assertTrue((self.methods / "to-spec/references/example.md").is_file())
        (self.methods / "evaluations/docs").mkdir(parents=True)
        (self.methods / "evaluations/docs/authoring.md").write_text("private authoring notes\n")
        with self.assertRaisesRegex(ValueError, "private evaluation metadata"):
            self.prepare()
        self.assertFalse((self.runs / self.run_id).exists())

    def test_nested_prefix_case_copy_uses_canonical_packet_identity(self):
        (self.case / "private/method").mkdir()
        (self.case / "private/method/guide.md").write_text("nested\n")
        (self.case / "private/method-pins.json").write_text("{}\n")
        metadata = json.loads((self.case / "case.json").read_text())
        metadata["private_files"].extend([
            "private/method/guide.md", "private/method-pins.json"])
        (self.case / "case.json").write_text(json.dumps(metadata))
        self.rewrite_freeze()
        run = self.prepare()
        manifest = json.loads((run / "manifest.json").read_text())
        copied_case = run / "snapshot/case"
        _, _, _, _, copied_hash = runner.validate_packet(
            copied_case, run / "snapshot/freeze.json")
        self.assertEqual(copied_hash, manifest["case_sha256"])
        self.assertEqual((copied_case / "private/method/guide.md").read_bytes(),
                         (self.case / "private/method/guide.md").read_bytes())
        runner.input_check(run, manifest)
        self.start_freeze_pair(run)

    def test_legacy_four_criterion_judgment_requires_explicit_count(self):
        args = type("Args", (), {"run_id": self.run_id, "case": str(self.case),
            "freeze": str(self.freeze), "arm": [("control", None), ("guided", self.methods)],
            "shared_dir": str(self.context), "budget_bytes": 250_000,
            "runs_root": str(self.runs)})()
        with redirect_stdout(StringIO()):
            legacy_runner.prepare(args)
        run = self.runs / self.run_id
        frozen = self.start_freeze_pair(run, legacy_runner)
        manifest_path = run / "manifest.json"
        legacy_manifest_bytes = manifest_path.read_bytes()
        criteria = self.base / "legacy-criteria.json"
        criteria.write_text(json.dumps({f"criterion-{i}": {
            "score": "par", "evidence": "observed"} for i in range(4)}))
        ack = runner.iso(datetime.now(timezone.utc) - timedelta(seconds=1))
        cutoff = runner.iso(datetime.now(timezone.utc) + timedelta(minutes=3))
        args = type("Args", (), {"run_id": self.run_id, "arm": "control",
            "output_sha256": frozen["control"]["output_sha256"],
            "judge_ack_at": ack, "judge_cutoff_at": cutoff, "judge_status": "complete",
            "criteria_json": str(criteria), "rating": "pass", "notes": "",
            "runs_root": str(self.runs)})()
        with self.assertRaisesRegex(ValueError, "pass --criteria-count"):
            runner.judge(args)
        args.criteria_count = 4
        with redirect_stdout(StringIO()):
            runner.judge(args)
        verdict = json.loads((run / "judgments/control.json").read_text())
        self.assertEqual(verdict["expected_criteria_count"], 4)
        self.assertEqual(verdict["criteria_count_source"], "explicit_legacy_judge_override")
        self.assertEqual(verdict["runner_version"], 2)
        self.assertEqual(manifest_path.read_bytes(), legacy_manifest_bytes)

    def test_judge_rejects_count_override_against_prepared_manifest(self):
        run = self.prepare(criteria_count=4)
        frozen = self.start_freeze_pair(run)
        criteria = self.base / "conflict-criteria.json"
        criteria.write_text(json.dumps({f"criterion-{i}": {
            "score": "par", "evidence": "observed"} for i in range(4)}))
        args = type("Args", (), {"run_id": self.run_id, "arm": "control",
            "output_sha256": frozen["control"]["output_sha256"],
            "judge_ack_at": runner.iso(datetime.now(timezone.utc) - timedelta(seconds=1)),
            "judge_cutoff_at": runner.iso(datetime.now(timezone.utc) + timedelta(minutes=3)),
            "judge_status": "complete", "criteria_json": str(criteria),
            "criteria_count": 5, "rating": "pass", "notes": "",
            "runs_root": str(self.runs)})()
        with self.assertRaisesRegex(ValueError, "conflicts with the prepared manifest"):
            runner.judge(args)
        self.assertFalse((run / "judgments/control.json").exists())
        self.assertFalse((run / "judgments/control-criteria.json").exists())

    def test_compact_activity_bounds_107_large_calls_and_keeps_trace_refs(self):
        start = datetime.now(timezone.utc) - timedelta(seconds=5)
        stop = start + timedelta(minutes=3)
        session = self.base / "session.jsonl"
        session_id = "session-107"
        parent_id = "parent-107"
        agent_path = "/root/arena/author"
        spawn = {"parent_thread_id": parent_id, "agent_path": agent_path,
                 "agent_nickname": "Trial Actor"}
        rows = [{"type": "session_meta", "timestamp": runner.iso(start),
                 "payload": {"agent_nickname": "Trial Actor", "source": {
                     "subagent": {"thread_spawn": spawn}}}},
                {"type": "turn_context", "timestamp": runner.iso(start),
                 "payload": {"model": "gpt-6-luna", "effort": "xhigh"}}]
        inputs, result_texts = {}, {}
        for i in range(107):
            call_id = f"call-{i:03d}"
            command = ("workflow format output/candidates/A --check" if i == 0 else
                       "workflow format outputs/candidates/B --check" if i == 1 else
                       "workflow format RouteMatcher.spec --check" if i == 2 else
                       "cat /etc/passwd" if i == 41 else
                       'python3 -c "open(\'../private.md\').read()"' if i == 42 else
                       "" if i == 106 else f"cat public/file-{i}.md")
            raw = ({"path_prefix": "/root/private/agent-secret.md",
                    "workdir": "/root/private/not-a-read", "payload": "i" * 12_000}
                   if i == 106 else {"cmd": command, "workdir": "/root/private/not-a-read",
                                    "payload": "i" * 12_000})
            inputs[call_id] = raw
            result = (("command failed with exit code 1\n" if i < 30 else "ok\n") +
                      "o" * 18_000)
            result_texts[call_id] = result
            at = runner.iso(start + timedelta(seconds=i + 1))
            rows.extend([
                {"type": "response_item", "timestamp": at, "ordinal": 100 + i * 2,
                 "payload": {"type": "custom_tool_call", "call_id": call_id,
                             "name": "list_agents" if i == 106 else "exec", "input": raw}},
                {"type": "response_item", "timestamp": at, "ordinal": 101 + i * 2,
                 "payload": {"type": "custom_tool_call_output", "call_id": call_id,
                             "output": result}},
            ])
        session.write_text("".join(json.dumps(row) + "\n" for row in rows))
        receipt = runner.activity(session, session_id, spawn, runner.iso(start), runner.iso(stop),
                                  self.base / "workspace")
        encoded = runner.packed(receipt)
        self.assertLess(len(encoded), 6_000)
        compressed = runner.packed_activity(receipt)
        self.assertLess(len(compressed) * 2, 6_000)
        self.assertEqual(gzip.decompress(compressed), encoded)
        self.assertEqual(runner.digest(compressed), runner.digest(
            runner.packed_activity(receipt)))
        self.assertEqual(receipt["format_version"], 2)
        self.assertEqual(receipt["call_count"], 107)
        self.assertEqual(receipt["output_count"], 107)
        self.assertEqual(receipt["event_count"], 214)
        self.assertEqual(receipt["failure_lines"], 30)
        self.assertEqual(receipt["selected_call_count"], 32)
        self.assertEqual(receipt["selected_calls_omitted"], 24)
        self.assertEqual(len(receipt["selected_calls"]), 8)
        selected_ordinals = [row[0] for row in receipt["selected_calls"]]
        self.assertIn(182, selected_ordinals)
        self.assertIn(184, selected_ordinals)
        self.assertEqual(receipt["selected_out_of_scope_calls_omitted"], 0)
        self.assertEqual(receipt["session_id"], session_id)
        self.assertEqual(receipt["canonical_path"], str(session))
        self.assertEqual(receipt["actor"], "Trial Actor")
        self.assertEqual(receipt["parent_thread_id"], parent_id)
        self.assertEqual(receipt["model_effort"], [{"model": "gpt-6-luna", "effort": "xhigh"}])
        self.assertEqual(receipt["trace_sha256"], runner.digest(
            b"".join(runner.packed(["call", 100 + i * 2, "custom_tool_call",
                f"call-{i:03d}", "list_agents" if i == 106 else "exec",
                len(json.dumps(inputs[f"call-{i:03d}"],
                    ensure_ascii=False, sort_keys=True).encode()), runner.digest(json.dumps(
                        inputs[f"call-{i:03d}"], ensure_ascii=False, sort_keys=True).encode())]) +
                runner.packed(["output", 101 + i * 2, "custom_tool_call_output",
                    f"call-{i:03d}", len(result_texts[f"call-{i:03d}"].encode()),
                    runner.digest(result_texts[f"call-{i:03d}"].encode()),
                    int(i < 30), int(i < 30)]) for i in range(107))))
        selected = next(row for row in receipt["selected_calls"] if row[0] == 182)
        serialized = json.dumps(inputs["call-041"], ensure_ascii=False, sort_keys=True).encode()
        output = result_texts["call-041"].encode()
        self.assertEqual(selected[4], runner.digest(serialized))
        self.assertEqual(selected[1], "c")
        self.assertEqual(receipt["type_codes"][selected[1]], "custom_tool_call")
        self.assertEqual(selected[5][0][3], runner.digest(output))
        self.assertIn(["/etc/passwd", False, [182]], receipt["read_refs"])
        self.assertIn(["../private.md", False, [184]], receipt["read_refs"])
        self.assertIn(["output/candidates/A", True, [100]], receipt["read_refs"])
        self.assertIn(["outputs/candidates/B", True, [102]], receipt["read_refs"])
        self.assertIn(["RouteMatcher.spec", None, [104]], receipt["read_refs"])
        self.assertFalse(any(row[0] == "/candidates/A" for row in receipt["read_refs"]))
        self.assertFalse(any("not-a-read" in row[0] or "agent-secret" in row[0]
                             for row in receipt["read_refs"]))
        self.assertEqual(receipt["out_of_scope_read_count"], 2)
        self.assertEqual(len([row for row in receipt["read_refs"] if row[1] is not False]), 8)
        self.assertGreater(receipt["in_scope_read_refs_omitted"], 0)
        self.assertIn("absence is not proof", receipt["limits"])
        self.assertNotIn("i" * 1000, encoded.decode())
        self.assertNotIn("o" * 1000, encoded.decode())

    def test_freeze_writes_compressed_activity_with_hash(self):
        run = self.prepare()
        started = datetime.now(timezone.utc) - timedelta(seconds=3)
        with redirect_stdout(StringIO()):
            runner.start(type("Args", (), {"run_id": self.run_id, "arm": "control",
                "ack_at": runner.iso(started), "runs_root": str(self.runs)})())
        parent, agent, session_id = "parent-freeze", "/root/actor", "session-freeze"
        sessions = self.base / "sessions"
        session = sessions / "2026/10/15" / f"rollout-test-{session_id}.jsonl"
        session.parent.mkdir(parents=True)
        spawn = {"parent_thread_id": parent, "agent_path": agent,
                 "agent_nickname": "Actor"}
        events = [
            {"type": "session_meta", "payload": {"id": session_id, "agent_nickname": "Actor",
             "source": {"subagent": {"thread_spawn": spawn}}}},
            {"type": "response_item", "timestamp": runner.iso(started + timedelta(seconds=1)),
             "ordinal": 4, "payload": {"type": "custom_tool_call", "call_id": "c1",
              "name": "exec", "input": {"cmd": "cat public/request.md"}}},
            {"type": "response_item", "timestamp": runner.iso(started + timedelta(seconds=2)),
             "ordinal": 5, "payload": {"type": "custom_tool_call_output", "call_id": "c1",
              "output": "done"}},
        ]
        session.write_text("".join(json.dumps(row) + "\n" for row in events))
        stopped = datetime.now(timezone.utc)
        args = type("Args", (), {"run_id": self.run_id, "arm": "control",
            "stopped_at": runner.iso(stopped), "status": "complete", "reason": "",
            "parent_thread_id": parent, "agent_path": agent,
            "sessions_root": str(sessions), "runs_root": str(self.runs)})()
        with redirect_stdout(StringIO()):
            runner.freeze(args)
        frozen = json.loads((run / "arms/control/freeze.json").read_text())
        activity_path = run / frozen["activity"]
        blob = activity_path.read_bytes()
        receipt = json.loads(gzip.decompress(blob))
        self.assertTrue(frozen["activity"].endswith("activity.json.gz"))
        self.assertEqual(frozen["activity_sha256"], runner.digest(blob))
        self.assertEqual(receipt["session_id"], session_id)
        self.assertEqual(receipt["trace_sha256"], runner.activity(
            session, session_id, spawn, runner.iso(started), runner.iso(stopped),
            run / "arms/control/workspace")["trace_sha256"])


if __name__ == "__main__":
    unittest.main()
